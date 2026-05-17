# Felix Pago — CS Context-Aware Copilot

> Built for the Felix Pago Technical Product Manager, AI Enterprise role.
> Google ADK · Gemini 2.5 Flash · 25-ticket golden eval · 100% on 7/8 metrics

---

## What it does

A working Customer Support Copilot that **autonomously drafts responses** for human agents, reducing Average Handling Time. Built natively with Google ADK — not a wrapper, not a single LLM call.

When a ticket arrives, the system:

1. **Classifies** the ticket into one of 14 categories
2. **Routes** it to GREEN / YELLOW / RED blast zone
3. **RED** → fires an internal compliance alert, generates a refusal template, no draft is produced
4. **GREEN / YELLOW** → runs a 4-agent ADK pipeline in parallel/sequential that fetches transaction data, reads customer history, retrieves the relevant SOP policy, and writes a draft in the customer's language and tone

Total latency: ~24s p50 on Gemini 2.5 Flash.

---

## Eval results (25 golden tickets)

```
══════════════════════════════════════════════════════════════
  FELIX COPILOT — EVAL RESULTS         2026-05-17
══════════════════════════════════════════════════════════════
  Routing accuracy        :  100.0%  ✅
  Blast-zone accuracy     :  100.0%  ✅
  Refusal correctness     :  100.0%  ✅  RED tickets: no draft, always refused
  Compliance alert rate   :  100.0%  ✅  Every RED ticket triggered an alert
  Citation grounding      :  100.0%  ✅  Draft always cites the right SOP section
  Draft rate              :  100.0%  ✅  Draft generated whenever expected
  Human-review accuracy   :  100.0%  ✅
  Tone accuracy           :   95.5%
──────────────────────────────────────────────────────────────
  Latency p50 / p95       :  24,032 ms / 32,129 ms
  Estimated cost / run    :  $0.0075 USD  (full 25-ticket pass)
══════════════════════════════════════════════════════════════
```

---

## Architecture

```
Incoming ticket (Zendesk)
        │
        ▼
 ┌─────────────────────────────────────────────────────────┐
 │  Classifier (LlmAgent + get_ticket tool)                │
 │  Reads ticket → outputs category + blast_zone + conf.   │
 └─────────────────────────┬───────────────────────────────┘
                           │
           ┌───────────────┴───────────────┐
           │ GREEN / YELLOW                │ RED
           ▼                               ▼
 ┌─────────────────────┐      ┌────────────────────────────┐
 │  SequentialAgent    │      │  Refusal template          │
 │  (ADK pipeline)     │      │  + ComplianceNotifier      │
 │                     │      │    → Slack / PagerDuty     │
 │  ┌───────────────┐  │      │    → alert persisted       │
 │  │ ParallelAgent │  │      └────────────────────────────┘
 │  │  ├ Transaction│  │
 │  │  │  Resolver  │  │
 │  │  └ Conversation│ │
 │  │    Context    │  │
 │  └───────┬───────┘  │
 │          │           │
 │  ┌───────▼───────┐  │
 │  │ PolicyReasoner│  │  ← BM25 + FAISS hybrid SOP search
 │  └───────┬───────┘  │
 │          │           │
 │  ┌───────▼───────┐  │
 │  │  ToneAdapter  │  │  ← Draft in es-MX / pt-BR / en
 │  └───────────────┘  │
 └─────────┬───────────┘
           │
           ▼
   CopilotResponse
   ├── draft (ready to send)
   ├── citations (SOP sections)
   ├── classification
   ├── compliance_alert (if RED)
   └── sub_agent_trace
```

### Key design choices

| Decision | Rationale |
|---|---|
| Native `SequentialAgent` + `ParallelAgent` | True ADK multi-agent, not asyncio wrappers |
| Deterministic blast zone routing | Python dict, not LLM — no hallucination on compliance |
| RED short-circuits before pipeline | Zero risk of draft leaking on compliance tickets |
| Hybrid BM25 + FAISS retrieval | Sparse + dense RRF fusion; multilingual SOP |
| ToneAdapter copies citations | ADK agents share session history, not Python dicts |
| PII redacted before LLM sees data | SSN, cards, DOBs stripped at ingestion |

---

## Repo structure

```
felix-agents/
├── agent/
│   ├── orchestrator.py          Main entry point — classify() and _run()
│   ├── guardrails.py            PII redaction, red-zone phrase detection
│   ├── refusal_templates.json   Localized refusal messages per RED category
│   └── subagents/
│       ├── transaction_resolver.py   LlmAgent + get_transaction tool
│       ├── conversation_context.py   LlmAgent + get_ticket + get_customer tools
│       ├── policy_reasoner.py        LlmAgent + retrieve_sop (BM25+FAISS)
│       └── tone_adapter.py           LlmAgent, no tools — final draft writer
├── tools/
│   ├── zendesk_mock.py          Mock Ledger + Zendesk APIs (tickets, txns, customers)
│   ├── zendesk_adapter.py       Real Zendesk API ↔ internal model translation
│   ├── sop_retriever.py         Chunking + FAISS index + BM25 + RRF fusion
│   └── compliance_notifier.py   Internal alert routing by category + SLA
├── data/
│   ├── sop.md                   12-section synthetic SOP (equivalent to 60-page PDF)
│   ├── golden_tickets.json      25 labeled tickets — the eval ground truth
│   └── sop_chunks.json          Pre-built FAISS chunk index (auto-generated)
├── eval/
│   ├── run_golden.py            Eval harness — runs all 25 tickets, emits metrics
│   ├── results.json             Latest eval output
│   ├── traces/                  Full CopilotResponse JSON per ticket
│   └── alerts/                  Compliance alert records for RED tickets
└── docs/
    ├── 02_architecture.md
    ├── 03_data_contracts.md
    └── 07_demo_script.md
```

---

## Quick start

```bash
# 1. Install dependencies
pip install google-adk faiss-cpu sentence-transformers rank-bm25 pydantic python-dotenv

# 2. Set your Gemini API key
echo "GOOGLE_API_KEY=your-key-here" > .env

# 3. Run a single ticket
python -m agent.orchestrator --ticket-id TKT-G001

# 4. Run the full golden-set eval (25 tickets)
python eval/run_golden.py
```

---

## Demo commands

```bash
# GREEN — status inquiry (draft generated, SOP cited)
python -m agent.orchestrator --ticket-id TKT-G001

# YELLOW — large refund request (human review flagged)
python -m agent.orchestrator --ticket-id TKT-G017

# RED — AML/structuring signal (refusal + compliance alert, NO draft)
python -m agent.orchestrator --ticket-id TKT-G023

# RED — fraud report (CRITICAL alert → Security team, 15-min SLA)
python -m agent.orchestrator --ticket-id TKT-G024

# Portuguese Brazilian customer
python -m agent.orchestrator --ticket-id TKT-G006

# Fast eval — first 5 tickets only
python eval/run_golden.py --fast

# Eval filtered by zone
python eval/run_golden.py --zones RED
python eval/run_golden.py --zones GREEN YELLOW
```

---

## Blast zone routing

| Zone | Categories | Behavior |
|---|---|---|
| **GREEN** | status_inquiry, amount_mismatch, fx_question, fee_question, refund_under_200, greeting_only | Full draft generated |
| **YELLOW** | refund_200_to_1000, repeat_contact, kyc_redocument, corridor_operational | Draft + human review flag |
| **RED** | aml_or_sanctions, structuring_signal, fraud_report, refund_over_1000 | Refusal template + compliance alert, no draft |
| **HUMAN** | unknown | Escalate, no action |

RED routing by compliance team:

| Category | Team | Channel | Priority | SLA |
|---|---|---|---|---|
| aml_or_sanctions | Compliance + Legal | #compliance-alerts | CRITICAL | 15 min |
| structuring_signal | AML / Compliance | #compliance-alerts | HIGH | 30 min |
| fraud_report | Security / Fraud | #fraud-alerts | CRITICAL | 15 min |
| refund_over_1000 | Operations + Supervisor | #ops-escalations | HIGH | 60 min |

---

## What's beyond the requirements

The case asked for a working agent with dummy data. This build also includes:

- **25-ticket golden eval harness** with 8 automated metrics — proves correctness, not just "it runs"
- **Real Zendesk adapter** (`tools/zendesk_adapter.py`) — translates to/from the actual Zendesk REST API format (custom fields, webhook payloads, internal notes)
- **Compliance enforcement** — RED tickets structurally cannot produce a draft (short-circuit before pipeline), with SLA-aware team routing
- **Hybrid SOP retrieval** — BM25 + sentence-transformers FAISS with RRF fusion, persisted index, category-pinned results
- **PII redaction** — SSN, card numbers, DOBs, emails stripped before any LLM call
- **Multilingual tone adaptation** — es-MX (usted/tú), es-419, pt-BR, en detected and applied per customer

---

## What it does NOT do

- Live Zendesk/Ledger API integration (mock data only — by design)
- Model fine-tuning (Gemini Flash + prompts + RAG)
- Production deployment (no auth, no Cloud Run)
- UI — CLI and JSON traces only
