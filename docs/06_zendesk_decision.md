# 06 — The Zendesk decision (build vs. integrate)

> Written as a case-submission addendum. Standalone, can be read independently.

## TL;DR

We build the copilot in Google ADK against a **mock Zendesk API**, not against the live Zendesk REST API or Zendesk's own AI agent product. Three reasons. One escape hatch.

## What Zendesk already ships

Zendesk's platform includes an out-of-the-box AI agent (the "Agente IA" surfaced in their setup flow) that does intent classification, sentiment, and reply drafting natively. It indexes a knowledge source (website URL or content), picks a tone (informal / profesional / entusiasta), and starts drafting suggestions inside the Zendesk ticket UI ("Asistencia automática"). For most simple CS use cases, this is enough.

A naive read of the case prompt could conclude "just configure Zendesk's AI." That's wrong for Felix. Here's why.

## Why we don't use Zendesk's native AI agent

**1. The case explicitly requires Google ADK.** Disqualifying constraint. Anything that bypasses ADK fails the brief.

**2. Felix's enterprise AI vision is wider than CS.** The role we're scoping for ships **at least 10 high-impact agents across HR, Finance, Legal, and Support in 90 days**, all behind a shared orchestrator. Zendesk's AI lives inside Zendesk. It can't be the substrate for an agent that processes a payroll discrepancy, drafts a benefits Q&A, or coordinates onboarding logistics. Building inside Zendesk for CS now means rebuilding the same capability outside Zendesk for HR next quarter. The TPM lens here is: pick the substrate that scales across functions.

**3. Felix-specific reasoning lives outside Zendesk's knowledge model.** Zendesk's AI agent indexes documents and answers questions about them. It doesn't reason about:
- Live transaction state pulled from the Ledger API
- Cultural / corridor-specific tone matching (tú vs. usted vs. você by sender corridor + age)
- Blast-radius zoning that gates compliance-sensitive replies before an LLM ever sees the content
- A shared sub-agent like ToneAdapter that other functions (HR templates, Legal letters) will reuse

These are the things we built explicitly into our ADK architecture. They're the differentiators that justify building rather than buying.

## Why we don't integrate live with Zendesk's REST API either

**Time cost vs. score delta.** The case is 2-3 hours. Live integration adds:
- OAuth app registration and approval
- Sandbox account quirks (rate limits, eventual consistency on ticket creation)
- Webhook plumbing (vs. our model: agent pulls a ticket ID via CLI for the demo)
- Error handling for the actual Zendesk failure modes

None of this is scored. The case explicitly says "dummy data is fine, capabilities won't be evaluated in themselves." The architecture deck communicates the production design; the working agent demonstrates the orchestration pattern. Live Zendesk plumbing communicates nothing additional and risks a non-running demo.

## What our mock does instead

`tools/zendesk_mock.py` returns Pydantic objects that match Zendesk's actual ticket payload structure (subject, status, channel, messages, language_detected, intent_zendesk_classified). The shape is faithful — only the transport is in-process. If we wanted to swap to the real API tomorrow, we'd replace the mock's function bodies and the agent code wouldn't change.

To make the mock realistic, we pulled 5 sample tickets from a Zendesk trial account and used their JSON structure as a template. (Note: the trial uses anonymized data; no Felix-related content.)

## The escape hatch — optional polish

If time permits, we'll record a 30-second screen capture showing the ADK agent's output draft pasted into a real Zendesk trial ticket. This is **visual evidence** that the system is drop-in compatible with Zendesk's agent workspace, without committing engineering hours to a live integration. The recording supplements the deliverable; it isn't part of the build.

## How this scales

When Felix is ready to wire the copilot into production Zendesk:

1. Replace `tools/zendesk_mock.py` with a thin REST client. The Pydantic schemas stay identical.
2. Add an inbound webhook handler that POSTs new tickets to the orchestrator's endpoint.
3. Add an outbound write that places the draft into Zendesk's "Internal Note" field (visible to the agent, not the customer) — or, in v2, directly into the "Reply" composer with a `[DRAFT]` prefix until trust is established.
4. Migrate guardrails' PII redaction from regex sweep to Zendesk's native PII tooling if available, or layer Google DLP in front.

The architecture is unchanged. Only the Zendesk-facing tool implementation changes. This is the value of keeping the contract crisp and the orchestrator agnostic.

## What Felix should ask in the production-readiness review

When the actual integration happens, the questions to ask are:
- What's the latency SLA from "ticket arrives in Zendesk" to "draft appears in the reply composer"?
- Does the draft show up as an internal note (safe) or as a pre-filled reply (faster but riskier in v1)?
- How does the kill switch work — Zendesk app config, environment variable, feature flag?
- What's the agent edit rate dashboard look like, and where does it live?

None of these need to be answered to ship the case. They're the production conversations downstream of this work.
