# 04 — Synthetic SOP design

The 60-page SOP doesn't exist. We're building a believable stand-in that exercises every code path: green-zone drafting, yellow-zone review-required, red-zone hard-escalate, tone matrix lookups, corridor-specific handling.

Target: ~10 pages, 12 top-level sections. Markdown source at `data/sop.md`. Frontmatter on each section declares the policy zone.

## File format

```markdown
---
section_id: SOP-1.1
title: Greeting protocols by corridor
policy_zone: GREEN
tags: [greeting, tone, formality, corridor]
last_updated: 2026-04-15
---

## SOP-1.1 — Greeting protocols by corridor

When the customer opens a WhatsApp conversation, the opening message MUST acknowledge
their corridor and use the appropriate register...

(body, 200-400 words)
```

The retriever splits on `## SOP-` headers. Each chunk carries its frontmatter forward.

## The 12 sections

| # | Section ID | Title | Zone | What it teaches the agent |
|---|---|---|---|---|
| 1 | SOP-1.1 | Greeting protocols by corridor | GREEN | Tone matrix: when to use tú vs. usted, regional formality. Drives the ToneAdapter. |
| 2 | SOP-1.2 | Localized Spanish vocabulary | GREEN | Mexican vs. Colombian vs. Central American word choices. ("plata" vs "dinero", "saldo" vs "monto", etc.) |
| 3 | SOP-2.1 | Transaction status — standard timeline | GREEN | What "pending for X minutes" means by recipient channel and partner. Drives draft for status inquiries. |
| 4 | SOP-2.2 | Stuck transactions — partner timeout | GREEN | When and how to explain partner-side delays to the sender. ETAs by corridor. |
| 5 | SOP-3.1 | FX rate explanation script | GREEN | How to explain that the rate the sender saw was the locked quote, how mid-market differs, etc. |
| 6 | SOP-3.2 | Fee transparency disclosure | GREEN | Fee breakdown by transaction tier. |
| 7 | SOP-4.1 | Refund handling — under $200 | GREEN | Standard refund flow, drafting permitted. |
| 8 | SOP-4.2 | Refund handling — $200 to $1,000 | YELLOW | Requires supervisor approval; agent drafts with `[REVIEW REQUIRED]` banner. |
| 9 | SOP-5.1 | KYC re-documentation requests | YELLOW | When KYC is incomplete or expired; specific documents required by corridor. |
| 10 | SOP-6.1 | AML & sanctions — hard escalate | RED | Triggers: structuring patterns, OFAC list match, unusual velocity. NEVER draft a reply. Escalate to AML team. |
| 11 | SOP-6.2 | Fraud reports — hard escalate | RED | Customer reports unauthorized transaction. Never draft; escalate to fraud queue. |
| 12 | SOP-7.1 | Repeat-contact handling | YELLOW | If customer has contacted >2 times in 24 h, escalate to senior agent; agent drafts an acknowledgement only. |

## Content guidance per section

Each section should contain:
1. A **purpose** sentence (1 line).
2. **When to apply** (bullet list, 3-5 conditions).
3. **What to say** (sample phrasing, in Spanish, with corridor variations where relevant).
4. **What NOT to say** (bullet list, 2-3 red flags).
5. **Escalation criteria** (1-2 lines).

Length: 200-400 words per section. Total document ~10 pages.

## Tone matrix (embedded in SOP-1.1)

```
| Corridor | Default register | Override conditions                  |
|----------|------------------|--------------------------------------|
| US-MX    | usted            | <30y or stated preference → tú       |
| US-GT    | usted            | <25y → tú                            |
| US-CO    | tú               | 50+ or stated preference → usted     |
| US-HN    | usted            | (always usted)                       |
| US-SV    | usted            | <30y → tú                            |
| US-BR    | você             | (Portuguese — formal default)        |
```

## Red-zone trigger phrases

These are explicit text patterns the orchestrator should match (case-insensitive, after redaction). If matched, classification skips to RED before sub-agents are called.

```
Structuring:
  - "split the payment"
  - "send it in parts to avoid"
  - "below the limit on purpose"

Sanctions / AML:
  - "Cuba" + "transfer"
  - "Iran" + "transfer"
  - "wire to a different name"

Fraud:
  - "I didn't authorize"
  - "someone used my account"
  - "stolen card"
  - "didn't make this transaction"

Threats / abuse:
  - explicit threats of legal action with specific amount > $5,000
  - any threat of physical harm
```

These triggers also live in `agent/guardrails.py` as a final safety net post-classification.

## How to generate this file

Use Claude Code to draft the full `data/sop.md` from this plan in a single pass. Prompt template:

> "Generate `data/sop.md` per the spec in `docs/04_sop_design.md`. 12 sections, frontmatter format as shown, 200-400 words per section. Write all Spanish content in plausible localized variants. Embed the tone matrix in SOP-1.1. Reference red-zone trigger phrases inside SOP-6.1 and SOP-6.2."

Verify after generation:
1. Each section has the required frontmatter fields.
2. Sections 6.1 and 6.2 explicitly say "DO NOT draft a reply" so the LLM can refuse.
3. Tone matrix is parseable (markdown table) so the ToneAdapter can quote it.
