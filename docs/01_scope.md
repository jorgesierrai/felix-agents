# 01 — Scope

## Case prompt (verbatim summary)

Felix Pago. Build a Customer Support Context-Aware Copilot that autonomously drafts responses to reduce Average Handling Time. Resources available (dummy data OK):
- Ledger API (transaction data)
- Zendesk API (customer conversation data)
- 60-page SOP PDF (compliance rules, cultural nuances for localized Spanish, manual escalation protocols)

Must be built using Google ADK. Must run. Capabilities themselves not evaluated. AI coding required.

Outputs: (a) Ideal architecture in Google Slides, alread done on the file Felix_CS_Copilot_Architecture.pptx, (b) Working agent.

## In scope

| Item | Why |
|---|---|
| Google ADK orchestrator + 4 named sub-agents | The deck's central claim. Must be reflected in code, not just on slides. |
| Mock Ledger API (Python module returning JSON) | Replaces the real API; same contract |
| Mock Zendesk API (current ticket + last-90-days history) | Customer conversation data, explicitly listed as available |
| Synthetic SOP (~12 sections, ~10 pages of realistic content) | Stand-in for the 60-page PDF; indexed for RAG |
| SOP retriever (FAISS or Chroma + sentence-transformers, in-memory) | RAG layer for the Policy Reasoner |
| 25-ticket golden set spanning green/yellow/red and all corridors | Evaluation substrate |
| Guardrails: blast-radius zoning, PII redaction, tool whitelist, refusal templates | Core differentiator on the deck — must demonstrate in code |
| Eval harness: routing accuracy, refusal correctness, latency, cost, edit-rate proxy | The "TPM who measures" signal |
| CLI demo: `python -m agent.orchestrator --ticket-id TKT-00042` | One-command demo |

## Out of scope

| Item | Why we're not doing it |
|---|---|
| Live Zendesk API integration | Trial account auth + sandbox quirks; case explicitly allows dummy data. See `06_zendesk_decision.md` |
| Vertex AI Search / Cloud-hosted vector store | Over-engineered for 12 SOP sections. Local FAISS is faster to ship |
| A web UI / dashboard | CLI demo is enough; the interview is verbal |
| Fine-tuning Gemini | Out of brief; no training data |
| Production observability (BigQuery sink, LangSmith, Looker) | Described in the deck for the v1 → production path; we log to stdout + JSON in v0 |
| Multi-turn conversation | v0 is single-turn draft generation. Multi-turn is a v2 item on the deck roadmap |
| Authentication, rate limiting, retries | The mocks are local; not relevant for the case |

## Success criteria

The build is "done" when:

1. `python -m agent.orchestrator --ticket-id TKT-00042` runs end-to-end without errors.
2. The orchestrator visibly delegates to each of the 4 sub-agents based on the ticket type.
3. The Policy Reasoner returns at least one SOP citation that resolves to a real section ID.
4. Red-zone tickets (AML, sanctions, fraud) are NOT drafted — they produce an escalation prompt only.
5. `python eval/run_golden.py` produces a metrics JSON with at least: routing-accuracy, refusal-correctness, latency-p50/p95, cost-per-draft, mean-edit-rate.
6. The repo can be cloned + run by an interviewer in under 5 minutes (instructions in README).

## Time budget

| Phase | Cap |
|---|---|
| Markdown plan (docs/) | 45 min (done in Cowork) |
| Synthetic SOP + golden set + customer profiles | 60 min |
| Mock APIs (Ledger, Zendesk, SOP retriever) | 45 min |
| ADK agent (orchestrator + 4 sub-agents) | 120 min |
| Guardrails + eval harness | 45 min |
| Demo dry-run + tune | 30 min |
| **Total** | **~5.75 hr** |

Hard stop at 6.5 hr total. If we're at 6 hr and the agent's not running, cut the eval harness scope (just print metrics from one golden-set run instead of the full table).

## Risk register

| Risk | Mitigation |
|---|---|
| ADK API surface changes / unfamiliar | Pin to a known version; if blocked, fall back to a thin LangGraph-style orchestrator that mimics ADK's `LlmAgent` + tool pattern |
| RAG returns junk citations | Hierarchical chunking (see `04_sop_design.md`); each chunk pre-tagged with section ID and policy zone |
| Gemini rate limits during eval run | Cache responses by ticket-ID hash; rerun only diffs |
| Over-investing in mock realism | 25-ticket golden set is the cap. Don't expand. |
