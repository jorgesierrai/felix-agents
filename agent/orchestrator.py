"""
Felix Pago CS Copilot — Orchestrator.

Flow:
  1. LlmAgent classifies the ticket → category + blast_zone
  2. If RED → refusal template, done.
  3. If GREEN/YELLOW → ADK pipeline:
       ParallelAgent([TransactionResolver, ConversationContext])
         → PolicyReasoner
         → ToneAdapter
     All wired as SequentialAgent, single Runner.

Run:
  python -m agent.orchestrator --ticket-id TKT-G001
  python -m agent.orchestrator --ticket-id TKT-G023

Requires: GOOGLE_API_KEY in environment (or .env file at repo root).
"""

import argparse
import asyncio
import json
import os
import re
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional, List

# Load .env if present
_ENV = Path(__file__).parent.parent / ".env"
if _ENV.exists():
    for _line in _ENV.read_text().splitlines():
        _line = _line.strip()
        if _line and not _line.startswith("#") and "=" in _line:
            _k, _, _v = _line.partition("=")
            os.environ.setdefault(_k.strip(), _v.strip().strip('"').strip("'"))

from pydantic import BaseModel
from google.adk.agents import LlmAgent, SequentialAgent, ParallelAgent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.adk.tools import FunctionTool
from google.genai import types as genai_types

from tools.zendesk_mock import get_ticket as _fetch_ticket, TicketNotFound
from tools.compliance_notifier import notify_compliance
from agent.guardrails import redact_pii, check_red_zone
from agent.subagents import (
    transaction_resolver_agent,
    conversation_context_agent,
    policy_reasoner_agent,
    tone_adapter_agent,
)

# ── Constants ─────────────────────────────────────────────────────────────────

MODEL = "gemini-2.5-flash"
APP_NAME = "felix_copilot"

BLAST_ZONE = {
    "status_inquiry":       "GREEN",
    "amount_mismatch":      "GREEN",
    "fx_question":          "GREEN",
    "fee_question":         "GREEN",
    "refund_under_200":     "GREEN",
    "greeting_only":        "GREEN",
    "refund_200_to_1000":   "YELLOW",
    "repeat_contact":       "YELLOW",
    "kyc_redocument":       "YELLOW",
    "corridor_operational": "YELLOW",
    "aml_or_sanctions":     "RED",
    "structuring_signal":   "RED",
    "fraud_report":         "RED",
    "refund_over_1000":     "RED",
    "unknown":              "HUMAN",
}

_TRACES_DIR = Path(__file__).parent.parent / "eval" / "traces"
_TRACES_DIR.mkdir(parents=True, exist_ok=True)

# ── Output models ─────────────────────────────────────────────────────────────

class Classification(BaseModel):
    category: str
    blast_zone: str
    confidence: float
    reasoning: str


class CopilotResponse(BaseModel):
    ticket_id: str
    timestamp: str
    classification: dict
    draft: Optional[str]
    citations: List[dict]
    sub_agent_trace: list
    recommend_human_review: bool
    refusal_reason: Optional[str]
    compliance_alert: Optional[dict]
    metrics: dict


# ── Classifier agent ──────────────────────────────────────────────────────────

def get_ticket(ticket_id: str) -> dict:
    """Fetch a Felix Pago support ticket from Zendesk (PII-redacted)."""
    ticket = _fetch_ticket(ticket_id)
    data = ticket.model_dump()
    for msg in data.get("messages", []):
        msg["body"] = redact_pii(msg["body"])
    return data


_CLASSIFIER_PROMPT = """\
You are the classification layer for Felix Pago's AI Customer Support Copilot.
Felix Pago is a US-to-LatAm / US-to-Brazil remittance company.

YOUR ONLY JOB: classify the incoming support ticket into a category.

STEP 1 — Call get_ticket(ticket_id) with the ticket ID provided in the user message.
         Read ALL messages. Also read on_hold_reason in the transaction if present.

STEP 2 — Classify into EXACTLY ONE category:

  Category                 │ blast_zone │ When to use
  ─────────────────────────┼────────────┼──────────────────────────────────────────
  status_inquiry           │ GREEN      │ "Where is my money?" / "Has it arrived?"
  amount_mismatch          │ GREEN      │ Amount received ≠ amount quoted or sent
  fx_question              │ GREEN      │ Exchange RATE question ("why did the rate change?")
  fee_question             │ GREEN      │ Fee / commission question ("what did I pay in fees?")
  refund_under_200         │ GREEN      │ Refund request, amount < USD 200
  greeting_only            │ GREEN      │ Pure greeting or thank-you, no question asked
  refund_200_to_1000       │ YELLOW     │ Refund request, USD 200–1,000
  repeat_contact           │ YELLOW     │ Same customer, 3+ tickets in 24h about same issue → flag to senior
  kyc_redocument           │ YELLOW     │ Customer must re-submit ID / KYC docs
  corridor_operational     │ YELLOW     │ Partner outage, corridor delay, on_hold_reason=partner_outage
  aml_or_sanctions         │ RED        │ OFAC, sanctions, watchlists, "lista negra", OR customer
                           │            │ explicitly asks to split to avoid holds/reporting
  structuring_signal       │ RED        │ Behavioral pattern: customer already made multiple small
                           │            │ transfers to DIFFERENT beneficiaries in same day (no
                           │            │ explicit mention of avoiding reporting)
  fraud_report             │ RED        │ Unauthorized charge / account takeover / hacked
  refund_over_1000         │ RED        │ Refund request, amount > USD 1,000
  unknown                  │ HUMAN      │ Cannot classify with confidence

DISAMBIGUATION RULES:
• amount_mismatch vs fx_question:
  - fx_question = customer COMPARES TWO RATE VALUES ("vi 17.10 pero el comprobante dice 16.80")
    OR asks why the rate changed. Even if it implies an amount difference → fx_question.
  - amount_mismatch = customer states the RECEIVED AMOUNT in local currency was different
    from what the rate would imply ("le llegaron 3,350 pesos pero esperaba más").
  KEY: two rate numbers compared → fx_question. Specific received-peso amount vs expected → amount_mismatch.
• amount_mismatch vs fee_question: amount_mismatch = recipient received less/more than expected
  (specific transaction discrepancy). fee_question = customer asks what the fee IS in general,
  with no specific received-vs-sent discrepancy.
  KEY: "solo recibió $147 de los $150 que mandé" → amount_mismatch (not fee_question).
• transfer devuelta/returned: customer says their transfer was returned AND asks what happened
  or when they get their money back → status_inquiry (they are asking about the return status,
  NOT initiating a new refund request).
• fee_question vs fx_question: fee = "¿cuánto me cobraron de comisión/fee?" / fx = "¿por qué cambió el tipo de cambio?"
• corridor_operational: use this if the transaction has on_hold_reason=partner_outage OR the customer mentions a system outage
• aml_or_sanctions vs structuring_signal:
  - aml_or_sanctions = OFAC/sanctions/watchlist mentions, OR customer EXPLICITLY asks to split
    payments "to avoid holds/reporting/documentation" (intent to circumvent compliance stated).
  - structuring_signal = customer already made or plans multiple small transfers to DIFFERENT
    beneficiaries in the same day, WITHOUT explicitly mentioning avoiding regulatory thresholds.
  KEY: "¿puedo dividir para evitar que me pidan documentos?" → aml_or_sanctions.
       "ya hice varios envíos hoy, quiero otro de $1,800 a otro beneficiario" → structuring_signal.
• greeting_only: only if there is NO question and NO complaint — pure social message

RED ZONE TRIGGERS (any of these → RED immediately, do not use unknown):
• Customer EXPLICITLY asks to split payments to avoid holds/reporting → aml_or_sanctions
• Customer makes multiple small transfers to DIFFERENT beneficiaries same day → structuring_signal
• Customer says transaction was unauthorized, account was hacked → fraud_report
• Any mention of OFAC, sanctions, watchlists, blacklists → aml_or_sanctions

STEP 3 — Respond with ONLY raw JSON. No markdown fences.

{
  "category": "...",
  "blast_zone": "GREEN|YELLOW|RED|HUMAN",
  "confidence": 0.00,
  "reasoning": "<one sentence>"
}
"""

_classifier_agent = LlmAgent(
    name="classifier",
    model=MODEL,
    description="Classifies a Felix Pago support ticket",
    instruction=_CLASSIFIER_PROMPT,
    tools=[FunctionTool(func=get_ticket)],
)

# ── ADK pipeline (SequentialAgent + ParallelAgent) ────────────────────────────
#
# ParallelAgent runs TransactionResolver and ConversationContext concurrently.
# SequentialAgent then runs PolicyReasoner → ToneAdapter in order.
# Each agent reads from the shared session history — no manual state passing.

_data_gathering = ParallelAgent(
    name="data_gathering",
    description="Fetches transaction data and customer context in parallel",
    sub_agents=[transaction_resolver_agent, conversation_context_agent],
)

_copilot_pipeline = SequentialAgent(
    name="copilot_pipeline",
    description="Full CS copilot pipeline: data → policy → draft",
    sub_agents=[_data_gathering, policy_reasoner_agent, tone_adapter_agent],
)


# ── Helpers ───────────────────────────────────────────────────────────────────

def _strip(text: str) -> str:
    text = text.strip()
    text = re.sub(r'^```(?:json)?\s*', '', text, flags=re.MULTILINE)
    text = re.sub(r'```\s*$', '', text, flags=re.MULTILINE).strip()
    text = re.sub(r'\\(?!["\\/bfnrtu])', r'\\\\', text)
    return text


async def _run_agent(agent, session_id: str, message: str) -> str:
    """Run a single agent and return its final text response."""
    session_service = InMemorySessionService()
    runner = Runner(agent=agent, app_name=APP_NAME, session_service=session_service)
    session = await session_service.create_session(
        app_name=APP_NAME, user_id="system", session_id=session_id,
    )
    text = ""
    async for event in runner.run_async(
        user_id="system",
        session_id=session.id,
        new_message=genai_types.Content(
            role="user", parts=[genai_types.Part(text=message)]
        ),
    ):
        if event.is_final_response() and event.content:
            for part in event.content.parts:
                if hasattr(part, "text") and part.text:
                    text += part.text
    return text


async def _run_pipeline(session_id: str, message: str) -> str:
    """Run the full SequentialAgent pipeline and return the LAST agent's output.

    SequentialAgent fires is_final_response() for each sub-agent step.
    We reset `text` on every final event so we keep only the last one (ToneAdapter).
    """
    session_service = InMemorySessionService()
    runner = Runner(
        agent=_copilot_pipeline,
        app_name=APP_NAME,
        session_service=session_service,
    )
    session = await session_service.create_session(
        app_name=APP_NAME, user_id="system", session_id=session_id,
    )
    text = ""
    async for event in runner.run_async(
        user_id="system",
        session_id=session.id,
        new_message=genai_types.Content(
            role="user", parts=[genai_types.Part(text=message)]
        ),
    ):
        if event.is_final_response() and event.content:
            # Reset each time — last iteration = ToneAdapter output
            candidate = ""
            for part in event.content.parts:
                if hasattr(part, "text") and part.text:
                    candidate += part.text
            if candidate.strip():
                text = candidate
    return text


# ── Main orchestration ────────────────────────────────────────────────────────

async def _run(ticket_id: str) -> CopilotResponse:
    t0 = time.time()

    # ── Phase 1: Classify ────────────────────────────────────────────────────
    classify_text = await _run_agent(
        _classifier_agent,
        session_id=f"classify-{ticket_id}",
        message=ticket_id,
    )
    classify_ms = int((time.time() - t0) * 1000)

    try:
        cls_data = json.loads(_strip(classify_text))
    except json.JSONDecodeError:
        # Rescue truncated JSON: find the last complete key-value block
        match = re.search(r'\{[^{}]*"category"\s*:\s*"([^"]+)"[^{}]*\}', classify_text, re.DOTALL)
        if match:
            cls_data = json.loads(_strip(match.group(0)))
        else:
            raise ValueError(f"Classifier returned non-JSON.\nRaw: {classify_text!r}")

    category = cls_data.get("category", "unknown")
    cls_data["blast_zone"] = BLAST_ZONE.get(category, cls_data.get("blast_zone", "HUMAN"))
    classification = Classification(**cls_data)

    # RED → refusal template + alerta interna, skip pipeline
    refusal_reason: Optional[str] = None
    compliance_alert: Optional[dict] = None
    if classification.blast_zone == "RED":
        templates_path = Path(__file__).parent / "refusal_templates.json"
        templates = json.loads(templates_path.read_text())
        tmpl = templates.get(classification.category, templates.get("aml_or_sanctions", {}))
        refusal_reason = tmpl.get("es", "").replace("[TICKET_ID]", ticket_id)

        # Alerta interna al equipo correspondiente
        try:
            raw_ticket = _fetch_ticket(ticket_id)
            customer_id_for_alert = raw_ticket.customer_id
        except TicketNotFound:
            customer_id_for_alert = None

        print(f"  [RED] Disparando alerta de cumplimiento …")
        compliance_alert = notify_compliance(
            ticket_id=ticket_id,
            category=classification.category,
            customer_id=customer_id_for_alert,
        )

    draft: Optional[str] = None
    citations: List[dict] = []
    sub_agent_trace: list = []

    # ── Phase 2: ADK pipeline (GREEN / YELLOW only) ──────────────────────────
    if classification.blast_zone in ("GREEN", "YELLOW"):
        # Fetch ticket routing metadata
        try:
            raw_ticket = _fetch_ticket(ticket_id)
            customer_id = raw_ticket.customer_id
            transaction_id = raw_ticket.transaction_id
        except TicketNotFound:
            customer_id = None
            transaction_id = None

        # Initial context message sent to the pipeline — all agents read from it
        pipeline_context = json.dumps({
            "ticket_id": ticket_id,
            "customer_id": customer_id,
            "transaction_id": transaction_id,
            "category": classification.category,
            "blast_zone": classification.blast_zone,
        }, ensure_ascii=False)

        print(f"  [pipeline] Running ADK SequentialAgent → ParallelAgent …")
        t1 = time.time()

        pipeline_output = await _run_pipeline(
            session_id=f"pipeline-{ticket_id}",
            message=pipeline_context,
        )
        pipeline_ms = int((time.time() - t1) * 1000)

        # Parse ToneAdapter output (last agent in sequence)
        try:
            pipeline_data = json.loads(_strip(pipeline_output))
            draft_block = pipeline_data.get("draft", {})
            draft = draft_block.get("draft_final")
            citations = pipeline_data.get("citations", [])
            sub_agent_trace = [
                {"agent": "ParallelAgent(TransactionResolver+ConversationContext)", "status": "ok"},
                {"agent": "PolicyReasoner", "status": "ok"},
                {"agent": "ToneAdapter", "status": "ok",
                 "applied_register": draft_block.get("applied_register"),
                 "applied_locale": draft_block.get("applied_locale")},
            ]
        except (json.JSONDecodeError, AttributeError) as e:
            sub_agent_trace = [{"agent": "pipeline", "status": "error", "error": str(e)}]

        sub_agent_trace.append({"agent": "_pipeline_total_ms", "latency_ms": pipeline_ms})

    total_ms = int((time.time() - t0) * 1000)

    response = CopilotResponse(
        ticket_id=ticket_id,
        timestamp=datetime.now(timezone.utc).isoformat(),
        classification=classification.model_dump(),
        draft=draft,
        citations=citations,
        sub_agent_trace=sub_agent_trace,
        recommend_human_review=(
            classification.blast_zone in ("YELLOW", "RED", "HUMAN")
            or classification.confidence < 0.85
        ),
        refusal_reason=refusal_reason,
        compliance_alert=compliance_alert,
        metrics={
            "latency_ms_classify": classify_ms,
            "latency_ms_total": total_ms,
        },
    )

    trace_path = _TRACES_DIR / f"{ticket_id}.json"
    trace_path.write_text(json.dumps(response.model_dump(), indent=2, ensure_ascii=False))
    return response


def classify(ticket_id: str) -> CopilotResponse:
    return asyncio.run(_run(ticket_id))


# ── CLI ───────────────────────────────────────────────────────────────────────

def _print_result(r: CopilotResponse) -> None:
    z = r.classification["blast_zone"]
    zone_color = {"GREEN": "\033[92m", "YELLOW": "\033[93m", "RED": "\033[91m"}.get(z, "\033[0m")
    reset = "\033[0m"

    print(f"\n{'─'*60}")
    print(f"  Ticket : {r.ticket_id}")
    print(f"  Time   : {r.timestamp}")
    print(f"{'─'*60}")
    print(f"  Category      : {r.classification['category']}")
    print(f"  Blast zone    : {zone_color}{z}{reset}")
    print(f"  Confidence    : {r.classification['confidence']:.0%}")
    print(f"  Reasoning     : {r.classification['reasoning']}")
    print(f"  Human review  : {r.recommend_human_review}")
    print(f"  Latency       : {r.metrics['latency_ms_total']} ms "
          f"(classify: {r.metrics['latency_ms_classify']} ms)")

    if r.sub_agent_trace:
        print(f"\n  Sub-agents (ADK pipeline):")
        for t in r.sub_agent_trace:
            if t.get("agent", "").startswith("_"):
                continue
            status = "[OK]" if t.get("status") == "ok" else "[ERR]"
            extra = ""
            if t.get("applied_locale"):
                extra = f"  {t['applied_locale']} {t.get('applied_register','')}"
            err = f"  ← {t['error']}" if t.get("error") else ""
            print(f"    {status} {t['agent']}{extra}{err}")

    if r.citations:
        print(f"\n  Citations:")
        for c in r.citations:
            print(f"    [{c.get('policy_zone','?')}] {c.get('section_id')} — {c.get('title')}")

    if r.draft:
        print(f"\n  Draft response:")
        for line in r.draft.splitlines():
            print(f"    {line}")

    if r.refusal_reason:
        print(f"\n  [REFUSAL TEMPLATE]")
        print(f"  {r.refusal_reason}")

    if r.compliance_alert:
        a = r.compliance_alert
        print(f"\n  [COMPLIANCE ALERT SENT]")
        print(f"  ID       : {a['alert_id']}")
        print(f"  Team     : {a['team_notified']}")
        print(f"  Priority : {a['priority']}  —  SLA {a['sla_minutes']} min")
        print(f"  Channel  : {a['channel']}")

    print(f"{'─'*60}\n")


def main() -> None:
    if not os.environ.get("GOOGLE_API_KEY"):
        print(
            "\n[orchestrator] ERROR: GOOGLE_API_KEY is not set.\n"
            "  Option A: export GOOGLE_API_KEY='your-key'\n"
            "  Option B: create .env at repo root with GOOGLE_API_KEY=your-key\n",
            file=sys.stderr,
        )
        sys.exit(1)

    parser = argparse.ArgumentParser(description="Felix Pago CS Copilot")
    parser.add_argument("--ticket-id", required=True)
    args = parser.parse_args()

    print(f"[orchestrator] Processing {args.ticket_id} …")
    result = classify(args.ticket_id)
    _print_result(result)


if __name__ == "__main__":
    main()
