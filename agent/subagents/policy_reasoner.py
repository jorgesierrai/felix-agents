"""
PolicyReasoner — LlmAgent que recupera secciones del SOP relevantes para el ticket.
Corre secuencialmente después del ParallelAgent, lee sus outputs del historial.
"""
from google.adk.agents import LlmAgent
from google.adk.tools import FunctionTool

MODEL = "gemini-2.5-flash"

# Secciones primarias garantizadas por categoría — siempre se incluyen primero,
# independiente del resultado semántico.
_CATEGORY_PRIMARY_SOP: dict = {
    "status_inquiry":       ["SOP-2.1", "SOP-2.2"],
    "corridor_operational": ["SOP-2.2"],
    "amount_mismatch":      ["SOP-3.1"],
    "fx_question":          ["SOP-3.1"],
    "fee_question":         ["SOP-3.2"],
    "refund_under_200":     ["SOP-4.1"],
    "refund_200_to_1000":   ["SOP-4.2"],
    "refund_over_1000":     ["SOP-4.3"],
    "kyc_redocument":       ["SOP-5.1"],
    "repeat_contact":       ["SOP-7.1"],
    "greeting_only":        ["SOP-1.1"],
    "aml_or_sanctions":     ["SOP-6.1"],
    "structuring_signal":   ["SOP-6.1"],
    "fraud_report":         ["SOP-6.2"],
}


def retrieve_sop(query: str, top_k: int = 3, category: str = "") -> list:
    """Search the Felix Pago SOP for relevant policy sections.

    Always pins the primary SOP section(s) for the given category first,
    then fills remaining slots with semantic search results.
    """
    from tools.sop_retriever import retrieve_sop as _retrieve, get_sections

    pinned_ids = _CATEGORY_PRIMARY_SOP.get(category, [])
    pinned = get_sections(pinned_ids) if pinned_ids else []
    pinned_section_ids = {c.section_id for c in pinned}

    # Fetch extra from semantic search to cover deduplication loss
    sem = _retrieve(query, top_k=top_k + len(pinned))
    sem_unique = [c for c in sem if c.section_id not in pinned_section_ids]

    combined = (pinned + sem_unique)[:top_k]

    return [
        {
            "section_id": c.section_id,
            "title": c.title,
            "subsection_title": c.subsection_title,
            "body": c.body[:600],
            "policy_zone": c.policy_zone,
        }
        for c in combined
    ]


INSTRUCTION = """\
You are the PolicyReasoner for Felix Pago's CS Copilot.

The conversation history contains:
- A context block with "category", "blast_zone", and "ticket_id"
- The TransactionResolver output (transaction state)
- The ConversationContext output (customer message and persona)

STEP 1 — Read the "category" value and the customer's current_message from the history.
STEP 2 — Formulate a search query from the customer's issue and category.
          For greeting_only: use query "greeting acknowledgment customer appreciation".
STEP 3 — Call retrieve_sop(query=<your query>, top_k=3, category=<category from context>).
          ALWAYS call retrieve_sop even for simple greetings — it returns the mandatory SOP.
STEP 4 — Respond with ONLY raw JSON. No markdown fences.

{
  "policy": {
    "citations": [
      {
        "section_id": "...",
        "title": "...",
        "excerpt": "<most relevant 1-2 sentences from body>",
        "policy_zone": "GREEN|YELLOW|RED"
      }
    ],
    "any_red_zone_hit": false,
    "recommended_action": "<one concrete sentence for the CS agent>"
  }
}
"""

agent = LlmAgent(
    name="policy_reasoner",
    model=MODEL,
    description="Retrieves relevant Felix Pago SOP sections for a ticket",
    instruction=INSTRUCTION,
    tools=[FunctionTool(func=retrieve_sop)],
)
