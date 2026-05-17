"""
ConversationContext — LlmAgent que construye el perfil del cliente desde Zendesk.
Corre como sub-agente dentro de un ParallelAgent de ADK.
"""
from google.adk.agents import LlmAgent
from google.adk.tools import FunctionTool

from tools.zendesk_mock import (
    get_ticket as _get_ticket,
    get_customer_history as _get_customer_history,
    get_customer_profile as _get_customer_profile,
)
from agent.guardrails import redact_pii

MODEL = "gemini-2.5-flash"


def get_ticket(ticket_id: str) -> dict:
    """Fetch a Zendesk ticket (PII-redacted)."""
    ticket = _get_ticket(ticket_id)
    data = ticket.model_dump()
    for msg in data.get("messages", []):
        msg["body"] = redact_pii(msg["body"])
    return data


def get_customer_profile(customer_id: str) -> dict:
    """Fetch a customer profile."""
    return _get_customer_profile(customer_id).model_dump()


def get_customer_history(customer_id: str, days: int = 90) -> list:
    """Fetch a customer's ticket history for the last N days."""
    return [r.model_dump() for r in _get_customer_history(customer_id, days=days)]


INSTRUCTION = """\
You are the ConversationContext sub-agent for Felix Pago's CS Copilot.

The conversation history contains a JSON context block with "ticket_id" and "customer_id".

STEP 1 — Call get_ticket(ticket_id).
STEP 2 — Call get_customer_profile(customer_id).
STEP 3 — Call get_customer_history(customer_id, days=90).
STEP 4 — Respond with ONLY raw JSON. No markdown fences.

{
  "context": {
    "ticket_id": "...",
    "customer_id": "...",
    "language": "es|pt-BR|en",
    "current_message": "<latest customer message body, verbatim>",
    "sender_persona": {
      "corridor": "...",
      "age_bucket": "...",
      "tenure_days": 0,
      "transaction_count_90d": 0,
      "formality_preference": "usted|tú"
    },
    "prior_similar_tickets": [
      {"ticket_id": "...", "subject": "...", "resolution_note": "..."}
    ],
    "is_repeat_contact": false
  }
}

RULES:
• current_message: body of the most recent message where author_type == "customer".
• formality_preference: from get_customer_profile; default "usted" if null.
• prior_similar_tickets: up to 3 most recent from get_customer_history.
• is_repeat_contact: true if get_customer_history returns any records.
"""

agent = LlmAgent(
    name="conversation_context",
    model=MODEL,
    description="Builds customer context and persona from Zendesk data",
    instruction=INSTRUCTION,
    tools=[
        FunctionTool(func=get_ticket),
        FunctionTool(func=get_customer_profile),
        FunctionTool(func=get_customer_history),
    ],
)
