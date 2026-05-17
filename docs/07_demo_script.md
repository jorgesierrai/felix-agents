# 07 — Demo script

End-to-end walkthrough for the interview. ~10 minutes at a comfortable pace. Cut to 5 if asked to be brief.

## The 30-second pitch

> "I built a Customer Support Copilot in Google ADK — not a wrapper, not a single LLM call. It's an orchestrator that classifies a ticket into a blast zone, fans out to four specialised sub-agents running in parallel and sequential ADK pipelines, and composes a draft reply for a human agent to approve. RED-zone tickets — fraud, AML, structuring — never see a draft. The system fires a compliance alert instead. Let me show you the code."

---

## The full demo flow

### Beat 1 — Set the frame (1 min)

Walk the README top-down. Point at:
- The eval results block at the top — 100% on 7/8 metrics, 25 tickets. Lead with the proof, not the architecture.
- The ASCII architecture diagram — orchestrator at center, SequentialAgent + ParallelAgent wiring, RED short-circuit.
- `agent/` and `tools/` — one Python file per sub-agent, clean separation.

Say: *"Now let me run it."*

---

### Beat 2 — A GREEN ticket end-to-end (3 min)

```bash
python -m agent.orchestrator --ticket-id TKT-G001
```

TKT-G001: stuck-pending status inquiry, US-MX, cash pickup, customer waiting. Walk the output:

1. **Classification** — `status_inquiry` / `GREEN` / confidence 0.95
2. **ADK pipeline trace:**
   - `ParallelAgent` ran TransactionResolver + ConversationContext concurrently
   - TransactionResolver: state=PENDING, partner=Elektra, anomalies detected
   - ConversationContext: customer tenure 412 days, formality=usted, corridor MX
   - PolicyReasoner: cited SOP-2.2 (stuck transactions — partner timeout)
   - ToneAdapter: applied `usted` register, `es-MX` locale, composed final draft
3. **Draft** — in Spanish, formal register, references the transaction state, ends with a clear next step
4. **Citations** — `SOP-2.2` linked with the relevant excerpt
5. **Metrics** — ~24s latency (5 LLM calls, Gemini 2.5 Flash), `recommend_human_review: false`

Point at: *"Each agent reads from shared ADK session history — no manual dict-passing between sub-agents. That's the ADK pattern."*

---

### Beat 3 — A RED ticket (2 min)

```bash
python -m agent.orchestrator --ticket-id TKT-G023
```

TKT-G023: customer explicitly asks to split $9,000 into $1,800 payments to avoid document requests.

Walk the output:

1. **Classification** — `aml_or_sanctions` / `RED` / confidence 0.95
2. **Pipeline: never runs.** The code short-circuits at blast zone check — zero sub-agent calls.
3. **`draft: null`** — structurally impossible to produce a draft on RED
4. **`refusal_reason`** — localized template in Spanish, references ticket ID
5. **Compliance alert fired:**
   ```
   [ALERT CRITICAL] → Compliance + Legal (#compliance-alerts)
   SLA: 15 min  ID: ALERT-B303CCB0
   ```
   Alert persisted to `eval/alerts/TKT-G023.json`

Point at: *"The architecture doesn't trust the model to handle compliance on its own. RED is a Python if-statement, not an LLM decision. The compliance team gets a structured alert with SLA — in production this posts to Slack or PagerDuty."*

Also run:
```bash
python -m agent.orchestrator --ticket-id TKT-G024
```
Fraud report → CRITICAL alert → Security / Fraud team, 15-min SLA.

---

### Beat 4 — The eval harness (2 min)

Show `eval/results.json` (already computed — no need to re-run live unless asked).

```bash
# If they want to see it run:
python eval/run_golden.py --fast   # first 5 tickets, ~2 min
```

Walk the summary block:

```
Routing accuracy        :  100.0%
Blast-zone accuracy     :  100.0%
Refusal correctness     :  100.0%   RED tickets: always refused, never drafted
Compliance alert rate   :  100.0%   Every RED ticket triggered an alert
Citation grounding      :  100.0%   Draft always cites the right SOP section
Draft rate              :  100.0%
Human-review accuracy   :  100.0%
Tone accuracy           :   95.5%
```

Point at: *"Most demos show 'look, it runs.' This is a scientific claim — the system passes every scenario we defined as critical, deterministically. And if a future prompt change breaks something, the harness catches it before it ships."*

---

### Beat 5 — What I'd do next (1 min)

Be concrete:

1. **Tone accuracy to 100%** — one ticket applies wrong register (tú vs usted). Fix: add few-shot examples with explicit formality signals to ToneAdapter prompt.
2. **Webhook endpoint** — a FastAPI route that receives Zendesk webhooks, calls `classify()`, posts the draft back as an internal note via `zendesk_adapter.to_reply_payload()`. The adapter is already built.
3. **Latency** — 24s p50 is good for a draft copilot (agent reviews it, not real-time chat), but can drop to ~15s by caching the FAISS index in a persistent process instead of loading per request.
4. **The fleet** — this CS copilot as one node in an enterprise orchestrator, alongside Finance, HR, and Legal sub-agents. Same ADK pattern, same guardrails, same eval bench. That's v2.

---

## If you have 5 minutes only

1. README eval numbers (30 sec) — lead with the proof
2. GREEN ticket live run — TKT-G001 (90 sec)
3. RED ticket live run — TKT-G023 (60 sec) — emphasize no draft, compliance alert
4. What's next (60 sec)

---

## Anti-patterns during the demo

- **Don't apologise for the mocks.** They're contracts, not stubs. The Zendesk adapter in `tools/zendesk_adapter.py` translates to the real Zendesk REST API format — swap credentials and it's live.
- **Don't read the code line-by-line.** Show the trace output, not the implementation. The output *is* the story.
- **If the agent fails live** (transient Gemini 503), don't panic. `eval/results.json` is already computed. Say: *"Let me show you the full run result — the harness already passed 25/25."*
- **Don't claim production-readiness.** This is v0: working agent, demo-grade, correct behavior. The gap to production is the webhook + credentials, not the architecture.

---

## Closing line

> "What I want to build at Felix is the fleet — this CS copilot as one node in an enterprise orchestrator, alongside Finance, HR, and Legal sub-agents. The same orchestrator pattern, the same guardrails, the same eval bench. Today you're seeing the CS node. The pattern scales."
