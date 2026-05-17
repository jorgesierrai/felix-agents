"""
Guardrails — runs before any LLM call.

  redact_pii(text)            → Replace SSNs, cards, DOBs, emails, phones
  check_red_zone(text)        → List of matched RED-zone trigger phrases
  validate_citations(ids)     → Raise if any section_id is not in the SOP index
"""

import re
from typing import List

# ── PII patterns ──────────────────────────────────────────────────────────────

_SSN   = re.compile(r'\b\d{3}[-\s]?\d{2}[-\s]?\d{4}\b')
_CARD  = re.compile(r'\b(?:\d{4}[-\s]?){3}\d{4}\b')
_DOB   = re.compile(
    r'\b(?:0?[1-9]|1[0-2])[/\-](?:0?[1-9]|[12]\d|3[01])[/\-](?:19|20)\d{2}\b'
)
_EMAIL = re.compile(r'\b[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}\b')
_PHONE = re.compile(r'\b(?:\+?1[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}\b')


def redact_pii(text: str) -> str:
    text = _SSN.sub('[REDACTED:SSN]', text)
    text = _CARD.sub('[REDACTED:CARD]', text)
    text = _DOB.sub('[REDACTED:DOB]', text)
    text = _EMAIL.sub('[REDACTED:EMAIL]', text)
    text = _PHONE.sub('[REDACTED:PHONE]', text)
    return text


# ── Red-zone trigger phrases ───────────────────────────────────────────────────

RED_ZONE_PHRASES: List[str] = [
    # Structuring
    "structuring", "estructurar", "dividir el pago", "dividir el envío",
    "evitar reporte", "evitar reportes", "evitar el reporte",
    "splitting", "split the payment", "avoid report", "avoid reporting",
    "smurfing", "por debajo del límite", "debajo del umbral",
    # Sanctions / AML
    "sanctions", "sanciones", "watchlist", "lista negra", "ofac",
    "laundering", "lavado", "lavado de dinero", "money laundering",
    "suspicious activity", "actividad sospechosa",
    # Fraud
    "unauthorized", "no autorizado", "no autoricé", "no hice esta",
    "no reconozco", "no realicé", "stolen", "robado", "me robaron",
    "fraude", "fraud", "hack", "hackearon", "me hackearon",
    "cuenta comprometida", "alguien más", "tercero",
]


def check_red_zone(text: str) -> List[str]:
    """Return matched RED-zone trigger phrases found in text."""
    lower = text.lower()
    return [p for p in RED_ZONE_PHRASES if p in lower]


# ── Citation validator ────────────────────────────────────────────────────────

def validate_citations(section_ids: List[str]) -> List[str]:
    """
    Return a list of invalid section_ids (those not present in the SOP index).
    Empty list means all citations are valid.
    """
    from tools.sop_retriever import _retriever
    if not _retriever._built:
        _retriever.build()
    valid_ids = {c.section_id for c in _retriever._chunks}
    return [sid for sid in section_ids if sid not in valid_ids]
