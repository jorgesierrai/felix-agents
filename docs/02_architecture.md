# 02 — Architecture (ADK code topology)

This translates the deck's architecture into Google ADK primitives. The deck is the "what." This is the "how it maps to code."

## ADK primitives we use

| ADK primitive | Used for |
|---|---|
| `LlmAgent` | Orchestrator + each of the 4 sub-agents |
| `FunctionTool` | Each tool the sub-agents call (ledger, zendesk, SOP retriever) |
| `AgentTool` | Allows the orchestrator to invoke a sub-agent as if it were a tool |
| Session state | Pass parsed ticket context between sub-agents without re-fetching |

Reference: [Google ADK docs](https://google.github.io/adk-docs/). Pin to `google-adk>=0.1.0`.

## Top-level topology

```
Orchestrator (LlmAgent, model=gemini-2.0-flash)
  │
  ├── tool: get_ticket(ticket_id) → calls zendesk_mock
  │
  ├── pre-LLM guardrail: PII redaction on incoming text
  │
  ├── classification step (single-shot LLM call inside orchestrator prompt):
  │     output → { category, blast_zone, confidence }
  │
  ├── if blast_zone == "RED":
  │     return RefusalResponse (no sub-agent call, no draft)
  │
  ├── else: delegate sequentially to sub-agents as AgentTools:
  │     1. TransactionResolver       (always — every ticket has a transaction ref)
  │     2. ConversationContext       (always — informs tone & follow-up shortcuts)
  │     3. PolicyReasoner            (always — every draft must have a citation)
  │     4. ToneAdapter               (always — last step, rewrites the draft)
  │
  ├── compose final draft from sub-agent outputs
  │
  └── post-LLM guardrail: citation must resolve; if not, escalate to human
```

## Sub-agent contracts

Each sub-agent is an `LlmAgent` with:
- A single, narrow system prompt
- A whitelisted set of tools (no others accessible)
- An output schema (Pydantic) so the orchestrator can compose deterministically

### 1. TransactionResolver

**Job:** Look up the transaction, decode its state into human-readable Spanish, surface any anomalies (FX delta, fee delta, recipient channel issues).

**Tools whitelisted:** `get_transaction(transaction_id)`

**Output schema:**
```json
{
  "transaction_id": "TX-12345",
  "state": "PENDING | SETTLED | RETURNED | ON_HOLD",
  "amount_sent_usd": 250.00,
  "amount_received_local": 4250.00,
  "currency_local": "MXN",
  "fx_rate": 17.00,
  "recipient_channel": "cash_pickup | bank_deposit | wallet",
  "elapsed_minutes": 47,
  "anomalies": ["fx_below_expected", "stuck_in_pending"],
  "plain_language_status": "El envío sigue en proceso. Lleva 47 minutos en estado pendiente con el partner."
}
```

### 2. ConversationContext

**Job:** Pull the current Zendesk ticket + customer's last-90-days history. Identify (a) sender persona (age proxy from KYC, corridor, transaction volume), (b) prior similar tickets that informed how we resolved them, (c) follow-up shortcuts (e.g., this is the third "where's my money" ticket this week — different posture needed).

**Tools whitelisted:** `get_ticket(ticket_id)`, `get_customer_history(customer_id, days=90)`

**Output schema:**
```json
{
  "ticket_id": "TKT-00042",
  "customer_id": "CUST-7891",
  "sender_persona": {
    "corridor": "US→MX",
    "age_bucket": "35-50",
    "tenure_days": 412,
    "transaction_count_90d": 18,
    "formality_preference": "usted"
  },
  "current_message": "...",
  "prior_similar_tickets": [
    {"ticket_id": "TKT-00038", "resolution": "transaction completed naturally after 90 min"}
  ],
  "is_repeat_contact": false
}
```

### 3. PolicyReasoner

**Job:** Run hybrid retrieval over the SOP index. Return the top 2-3 cited sections relevant to this ticket. Flag if any returned section is a hard-escalate trigger (AML, sanctions, fraud, structuring).

**Tools whitelisted:** `retrieve_sop(query: str, top_k: int = 3)`

**Output schema:**
```json
{
  "citations": [
    {
      "section_id": "SOP-4.2.1",
      "title": "Stuck transactions — partner timeout",
      "excerpt": "...",
      "policy_zone": "GREEN"
    }
  ],
  "any_red_zone_hit": false,
  "recommended_action": "explain_pending_status_and_eta"
}
```

### 4. ToneAdapter

**Job:** Take the draft assembled from the other 3 sub-agents and rewrite it to match the sender's tone profile (formality, corridor-specific phrasing, register). Does NOT change facts or citations — only language.

**Tools whitelisted:** none (pure LLM transformation). Has the tone matrix loaded as part of its system prompt.

**Output schema:**
```json
{
  "draft_final": "Don Eduardo, buenas tardes. Su envío de USD $250 a México sigue en proceso...",
  "applied_register": "usted/formal",
  "applied_locale": "es-MX",
  "changes_summary": "Switched from neutral 'tú' to 'usted'; replaced 'tu envío' with 'su envío'; added regional courtesy opener."
}
```

## Orchestrator prompt skeleton

```
You are the routing layer for Felix Pago's CS copilot. You will receive a Zendesk ticket.

Step 1 — Classify into ONE of:
  - status_inquiry          [GREEN]
  - amount_mismatch         [GREEN]
  - fx_question             [GREEN]
  - refund_under_200        [GREEN]
  - refund_200_to_1000      [YELLOW]
  - kyc_redocument          [YELLOW]
  - corridor_operational    [YELLOW]
  - aml_or_sanctions        [RED]
  - structuring_signal      [RED]
  - fraud_report            [RED]
  - refund_over_1000        [RED]
  - unknown                 [route to human, no draft]

Step 2 — If blast_zone is RED, emit an escalation prompt with the SOP section the
human should consult. Do NOT call sub-agents. Do NOT draft a reply.

Step 3 — Otherwise, call sub-agents in order:
  TransactionResolver → ConversationContext → PolicyReasoner → ToneAdapter

Step 4 — Compose the final response object:
  {
    "ticket_id": ...,
    "classification": {category, blast_zone, confidence},
    "draft": <ToneAdapter output>,
    "citations": <PolicyReasoner output>,
    "sub_agent_trace": [...],
    "recommend_human_review": <true if YELLOW or confidence < 0.85>
  }
```

## Guardrails (`agent/guardrails.py`)

| Guardrail | Implementation |
|---|---|
| PII redaction | Regex sweep on incoming ticket text: SSNs, full DOBs, card numbers. Replace with `[REDACTED:PII]` before any LLM call |
| Tool whitelist | Each sub-agent's `LlmAgent` is constructed with only its declared tools; ADK enforces |
| Blast-radius gate | Pre-sub-agent check on classification.blast_zone; RED short-circuits to refusal |
| Citation validator | Post-PolicyReasoner: every returned section_id must exist in the SOP index; if not, escalate |
| Refusal templates | One template per RED category, loaded from `agent/refusal_templates.json` |

## Logging / observability (v0)

Every orchestrator run emits one JSON record to `eval/traces/{ticket_id}.json`:

```json
{
  "ticket_id": "TKT-00042",
  "timestamp": "2026-05-13T22:15:00Z",
  "classification": {...},
  "sub_agent_calls": [
    {"agent": "TransactionResolver", "latency_ms": 412, "tokens_in": 230, "tokens_out": 180},
    ...
  ],
  "total_latency_ms": 2840,
  "total_tokens": 1240,
  "total_cost_usd": 0.0021,
  "final_draft": "...",
  "blast_zone": "GREEN",
  "guardrail_events": []
}
```

The eval harness aggregates these into the final metrics table.

## What to build first (when Claude Code picks this up)

1. `agent/orchestrator.py` — stub the LlmAgent + classification prompt; tests with a hard-coded ticket.
2. `tools/ledger_mock.py` + `tools/zendesk_mock.py` — pure-Python returning dict from a JSON file.
3. `tools/sop_retriever.py` — load `data/sop.md`, chunk, embed, store in FAISS.
4. `agent/subagents/transaction_resolver.py` — simplest sub-agent first; validates the pattern.
5. The other 3 sub-agents.
6. Guardrails module.
7. Eval harness.

Get a single ticket flowing end-to-end before adding sub-agents. Don't build all 4 before testing the orchestrator wiring.
