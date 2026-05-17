"""
TransactionResolver — LlmAgent que decodifica el estado de una transacción.
Corre como sub-agente dentro de un ParallelAgent de ADK.
"""
from google.adk.agents import LlmAgent
from google.adk.tools import FunctionTool

from tools.ledger_mock import get_transaction as _get_transaction

MODEL = "gemini-2.5-flash"


def get_transaction(transaction_id: str) -> dict:
    """Fetch a Felix Pago transaction from the ledger."""
    return _get_transaction(transaction_id).model_dump()


INSTRUCTION = """\
You are the TransactionResolver for Felix Pago's CS Copilot.

The conversation history contains a JSON context block with a "transaction_id" field.

STEP 1 — Extract the transaction_id and call get_transaction(transaction_id).
STEP 2 — If transaction_id is null or missing, output: {"transaction": null}
STEP 3 — Otherwise respond with ONLY raw JSON. No markdown fences.

{
  "transaction": {
    "transaction_id": "...",
    "state": "PENDING|SETTLED|RETURNED|ON_HOLD",
    "amount_sent_usd": 0.00,
    "amount_received_local": 0.00,
    "currency_local": "...",
    "fx_rate": 0.00,
    "recipient_channel": "...",
    "recipient_partner": "...",
    "on_hold_reason": null,
    "anomalies": [],
    "plain_language_status": "<one sentence in Spanish>"
  }
}

ANOMALY RULES:
• fx_rate < fx_rate_expected × 0.98  → add "fx_below_expected"
• state == "PENDING" and settled_at null → add "stuck_in_pending"
• state == "ON_HOLD"                  → add "on_hold: <reason>"
• state == "RETURNED"                 → add "returned"
"""

agent = LlmAgent(
    name="transaction_resolver",
    model=MODEL,
    description="Looks up a Felix Pago transaction and decodes its state",
    instruction=INSTRUCTION,
    tools=[FunctionTool(func=get_transaction)],
)
