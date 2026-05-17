# Felix Pago — Recruiter Interview Feedback & Next Stages Prep

> Post-mortem of the first-stage interview with the recruiter, and what to prepare for the remaining stages.

---

## Verdict on Stage 1

Passed. Recruiter closed with *"I'm going to keep my fingers crossed. I hope I can say hi to you on Slack some days."* That's an advance signal — she's moving the candidate forward.

---

## What landed well

**Technical storytelling worked.** The on-call orchestrator story did the job. Recruiter explicitly said: *"That's a great example. Actually, also answered one of my other questions about, what was one of the latest things that you learned about AI."* One story answered two of her planned questions — exactly the efficiency we were aiming for.

**The CLI installer detail differentiated.** Mentioning that engineer onboarding into the on-call rotation is a single command from the GitHub repo positions as "not a normal TPM" — exactly what the internal contact recommended emphasizing.

**Prioritization framework landed.** When asked how to prioritize Head of People vs. Head of Finance requests, the answer hit RICE, impact / cost / reversibility, and the bi-weekly committee with stakeholders. Mature and demonstrated experience.

**The "why move" was credible.** Positioned the change as wanting to go deeper into AI vs. staying in growth — connects directly to the role and doesn't sound like running away from anything.

**AI evangelist / AI-native narrative was strong.** Mentioning being "the right arm of the technical founder" with repo access and running experiments positions at the level they need.

---

## Where value was left on the table

**English broke down in key moments.** Sentence structure got lost in some answers ("It depends. Rice is one of them. But I think the the main, let's say, rationale..."). Not a dealbreaker for a first stage with People, but in the technical interviews with JM and Senior AI Engineers, long sentences with verbal fillers ("let's say", "I mean", "right?") will subtract. Practice in shorter, declarative sentences.

**Metrics for the other two agents weren't mentioned.** Only the 60 → 10 tickets data point from the on-call orchestrator made it in. The chargeback agent and WhatsApp template monitor weren't mentioned at all. Loaded ammunition that wasn't fired. For the next round, get all three in.

**The Claude Code orchestration / subagents / skills vision wasn't named explicitly.** The internal contact specifically said this is the vocabulary that signals being on the bleeding edge. It didn't make it into the conversation. Must land it in the technical interview.

**"I don't care about money"** — risky phrasing in a negotiation context with an American recruiter. Reframe as: *"Compensation matters, but it's not my primary decision factor — I optimize for mission, scope, and growth."*

**September vacation flag.** Told her about a full month off (Miami + Japan). She responded *"I would have to go through this with the head of AI, just because this is such a new role."* That's a yellow flag. If onboarding in August and disappearing all of September in a role requiring 10 agents shipped in 90 days, that's a real problem. Prep for this conversation with JM — it will come up. Options: shorten to 2-3 weeks instead of the full month, or be explicit that it's a pre-existing commitment and offer to start earlier/later to compensate.

**Salary expectation likely undersold.** Shared current salary ($10K USD/month gross = ~$120K USD/year) with no clear upward ask. For a TPM with a strong technical profile at a Series B with $100M+ in funding, typical LATAM remote ranges for US-based companies are closer to $130K–$170K USD base + bonus + equity. The *"like 10, 11 nets, let's say"* may have anchored her thinking near current salary. Not fatal because it was framed as "net" not "gross target," but in the next compensation conversation, anchor higher.

---

## Remaining stages

1. **NDA + case study (2–3 hours)** — critical. This is where to demonstrate "not a normal TPM."
2. **Technical interview with Senior AI Engineer + PM** — bring the full vocabulary: subagents, skills, Claude Code orchestration, RAG, fine-tuning, evals, task success rate. All three agent metrics. Be ready for architecture questions.
3. **Another PM in Colombia** — structure, prioritization, organization. Reinforce the RICE + impact/cost/reversibility + bi-weekly committee framework.
4. **Values alignment with JM (Head of AI)** — the most important stage. He's the direct manager. Must demonstrate understanding of "AI permeating the whole company, not just engineering." The September vacation topic will surface here.
5. **Manuel (CEO/co-founder)** — more cultural / vision-oriented.

---

## What to prepare specifically for the technical interview

### Architecture-level questions to expect

- *"How would you design an orchestrator that routes work across DevOps, Finance, and Support subagents?"*
- *"What metrics would you track for agent performance?"* — answer: task success rate, latency p50/p95, cost per task, hallucination rate (measured via evals), human-in-the-loop intervention rate.
- *"How do you evaluate whether an agent is production-ready?"* — answer: offline evals against a golden dataset, shadow mode against the current human process, then progressive rollout with kill switch.
- *"When would you fine-tune vs. RAG vs. prompt engineering?"* — answer: prompt engineering first, RAG when the task needs current/proprietary knowledge, fine-tuning only when latency/cost demands it after volume is proven and the task is stable.

### Build vs. buy framework to deepen

- Buy for commoditized capabilities (transcription, OCR, calendar integration).
- Build when the workflow is specific to the business model.
- Build when integration surface with external tools is heavier than the core build.
- Hybrid: buy the LLM, build the orchestration and the evals.

### Metrics to memorize for the three agents

- **On-call orchestrator:** 60 → <10 tickets/month in 2 months. ~85% reduction in on-call load.
- **Chargeback agent:** Eliminated human dispatch on chargebacks. Protected payment continuity on accounts that would have otherwise churned momentum.
- **WhatsApp template monitor:** Half-day build. Prevents hundreds-to-thousands USD per incident depending on detection lag. ROI in under a week.

---

## What to prepare for the JM (Head of AI) values interview

- Understand the vision: AI permeating the entire company, not just engineering and product. He's been working on ML for 15 years, Stanford MBA, based in Palo Alto.
- Bring an example of teaching/knowledge-sharing with non-technical teams (he flagged that as part of the role).
- Have a clear answer for the September vacation — propose a concrete compromise, not "we'll figure it out."
- Show genuine curiosity about the applied AI research team and how internal tools and applied research feed each other.

---

## Quick-reference: things to fix verbally

| Verbal habit | Replace with |
|---|---|
| "let's say" | (drop entirely or replace with "specifically") |
| "I mean" | (drop entirely) |
| "right?" | (drop, or use sparingly) |
| Long compound sentences | Short, declarative sentences. One idea per sentence. |
| "I don't care about money" | "Compensation matters, but it's not my primary decision factor." |
