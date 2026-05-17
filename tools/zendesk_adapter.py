"""
ZendeskAdapter — traduce entre la API real de Zendesk y el modelo interno de Felix Pago.

Zendesk real usa:
  GET  /api/v2/tickets/{id}.json          → ticket metadata
  GET  /api/v2/tickets/{id}/comments.json → conversación
  POST /api/v2/tickets/{id}/comments.json → enviar respuesta del agente
  POST /api/v2/webhooks                   → payload de webhook entrante

Este módulo expone:
  from_webhook(payload)              → Ticket (modelo interno)
  from_api(ticket_json, comments_json, users_json) → Ticket
  to_reply_payload(draft, ticket_id, author_id)    → dict listo para POST
  to_tag_payload(tags)              → dict para añadir tags (e.g. "felix-ai-drafted")

Custom fields de Felix Pago en Zendesk:
  360001 → felix_customer_id
  360002 → felix_transaction_id
  360003 → felix_corridor
  360004 → felix_detected_language
"""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Optional

from tools.zendesk_mock import Ticket, TicketMessage

# IDs de custom fields en la instancia Zendesk de Felix Pago
_CF_CUSTOMER_ID    = 360001
_CF_TRANSACTION_ID = 360002
_CF_CORRIDOR       = 360003
_CF_LANGUAGE       = 360004

# requester_id → author_type (los agentes tienen IDs >= 9000000)
_AGENT_ID_THRESHOLD = 9_000_000


# ── Helpers ───────────────────────────────────────────────────────────────────

def _get_custom_field(custom_fields: list, field_id: int) -> Optional[str]:
    for cf in custom_fields:
        if cf.get("id") == field_id:
            return cf.get("value")
    return None


def _detect_author_type(author_id: int, users_index: dict) -> str:
    """Devuelve 'agent' si el autor es un agente, 'customer' si no."""
    user = users_index.get(author_id, {})
    role = user.get("role", "end-user")
    if role in ("agent", "admin"):
        return "agent"
    if author_id >= _AGENT_ID_THRESHOLD:
        return "agent"
    return "customer"


def _detect_language(ticket_json: dict) -> str:
    """Intenta detectar el idioma del ticket desde tags o custom field."""
    cf_lang = _get_custom_field(ticket_json.get("custom_fields", []), _CF_LANGUAGE)
    if cf_lang:
        return cf_lang
    tags = ticket_json.get("tags", [])
    if "pt-br" in tags or "portuguese" in tags:
        return "pt-BR"
    if "english" in tags or "en" in tags:
        return "en"
    return "es-MX"  # default para Felix Pago


# ── Inbound: Zendesk → Modelo interno ────────────────────────────────────────

def from_webhook(payload: dict) -> Ticket:
    """
    Parsea el payload de un webhook de Zendesk (ticket.created / ticket.updated).
    Zendesk envía el ticket y los comentarios en el mismo payload de webhook.

    Estructura esperada:
    {
      "ticket": { ...ticket fields... },
      "comment": { ...latest comment... }   ← solo el último comentario
    }
    """
    ticket_data = payload.get("ticket", payload)
    comment_data = payload.get("comment")

    messages = []
    if comment_data:
        messages.append(TicketMessage(
            timestamp=comment_data.get("created_at", datetime.now(timezone.utc).isoformat()),
            author_type="customer" if not comment_data.get("via", {}).get("channel") == "web" else "agent",
            body=comment_data.get("plain_body") or comment_data.get("body", ""),
        ))

    return _build_ticket(ticket_data, messages)


def from_api(ticket_json: dict, comments_json: dict, users_json: dict = None) -> Ticket:
    """
    Parsea la respuesta completa de la REST API de Zendesk.

    ticket_json   = GET /api/v2/tickets/{id}.json        → response["ticket"]
    comments_json = GET /api/v2/tickets/{id}/comments.json → response["comments"]
    users_json    = GET /api/v2/tickets/{id}/users.json   → response["users"] (opcional)
    """
    users_index: dict = {}
    if users_json:
        for u in users_json:
            users_index[u["id"]] = u

    raw_comments = comments_json if isinstance(comments_json, list) else []
    messages = [
        TicketMessage(
            timestamp=c.get("created_at", ""),
            author_type=_detect_author_type(c.get("author_id", 0), users_index),
            body=c.get("plain_body") or c.get("body", ""),
        )
        for c in raw_comments
        if not c.get("deleted", False)
    ]

    return _build_ticket(ticket_json, messages)


def _build_ticket(ticket_json: dict, messages: list) -> Ticket:
    custom_fields = ticket_json.get("custom_fields", [])

    # Derivar channel desde via.channel
    via_channel = ticket_json.get("via", {}).get("channel", "api")
    channel_map = {
        "web":        "web",
        "email":      "email",
        "api":        "api",
        "whatsapp":   "whatsapp",
        "chat":       "chat",
        "voice":      "phone",
    }
    channel = channel_map.get(via_channel, via_channel)

    # ticket_id: Zendesk usa enteros, convertimos a string con prefijo
    raw_id = ticket_json.get("id") or ticket_json.get("ticket_id", "")
    ticket_id = f"ZD-{raw_id}" if isinstance(raw_id, int) else str(raw_id)

    return Ticket(
        ticket_id=ticket_id,
        customer_id=_get_custom_field(custom_fields, _CF_CUSTOMER_ID) or f"ZD-USER-{ticket_json.get('requester_id', '')}",
        transaction_id=_get_custom_field(custom_fields, _CF_TRANSACTION_ID),
        subject=ticket_json.get("subject", ""),
        status=ticket_json.get("status", "open"),
        channel=channel,
        created_at=ticket_json.get("created_at", ""),
        messages=messages,
        intent_zendesk_classified=ticket_json.get("tags", [None])[0] if ticket_json.get("tags") else None,
        language_detected=_detect_language(ticket_json),
    )


# ── Outbound: Modelo interno → Zendesk ───────────────────────────────────────

def to_reply_payload(draft: str, ticket_id: str, author_id: int = None) -> dict:
    """
    Genera el payload para POST /api/v2/tickets/{id}.json
    que añade el borrador como comentario interno (no público todavía —
    el agente lo revisa antes de publicar).

    Zendesk requiere:
    {
      "ticket": {
        "comment": {
          "body": "...",
          "public": false,   ← internal note hasta que el agente apruebe
          "author_id": ...
        }
      }
    }
    """
    comment: dict = {
        "body": draft,
        "public": False,  # internal note — el agente revisa antes de publicar
        "metadata": {
            "generated_by": "felix-copilot",
            "model": "gemini-2.5-flash",
            "timestamp": datetime.now(timezone.utc).isoformat(),
        },
    }
    if author_id:
        comment["author_id"] = author_id

    return {"ticket": {"comment": comment}}


def to_tag_payload(tags: list[str]) -> dict:
    """
    Genera payload para añadir tags al ticket.
    Ejemplo: ["felix-ai-drafted", "blast-zone-green"]

    PATCH /api/v2/tickets/{id}.json
    """
    return {"ticket": {"additional_tags": tags}}


def to_compliance_payload(ticket_id: str, category: str, alert_id: str) -> dict:
    """
    Genera payload para marcar un ticket RED en Zendesk:
    - Tag de escalamiento
    - Internal note con el motivo
    - Priority → urgent
    """
    return {
        "ticket": {
            "priority": "urgent",
            "status": "pending",
            "additional_tags": ["felix-red-zone", f"felix-{category.replace('_', '-')}"],
            "comment": {
                "body": (
                    f"[FELIX COPILOT — AUTO-ESCALATION]\n"
                    f"Category: {category}\n"
                    f"Alert ID: {alert_id}\n"
                    f"This ticket has been flagged for compliance review. "
                    f"Do not respond to the customer until the compliance team clears it."
                ),
                "public": False,
            },
        }
    }
