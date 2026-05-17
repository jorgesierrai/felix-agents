# Felix Pago — Technical Product Manager (AI Enterprise) — Interview Prep

> Talking points script for interviews. Minto style: impact first, then how it was built, then where it would go next. Use English phrasing as written.

---

## Opening / Core Pitch

I'm a hands-on TPM who builds the systems I ship. At Cometa, I designed and built internal automations and AI-driven agents that directly moved business KPIs — an orchestrator routing on-call tickets, agents that detect and act on payment incidents, monitors that protect margin. The pattern in all of them is the same one Félix is scaling internally: an orchestrator delegating to specialized handlers, with measurable impact on the business. I use Claude Code daily, I build skills, and I treat AI tooling as something to engineer — not just consume.

---

## The On-Call Orchestrator (lead story)

**The impact:** We went from an average of 60 technical tickets per month landing on on-call to under 10 in two months. Not because we had fewer issues — because most of them were resolved upstream by the right system or person, automatically. The on-call engineer stopped being the bottleneck.

**The problem:** Before this system, every technical ticket landed in one queue, got triaged manually, and the wrong person often picked it up. The on-call engineer became a routing layer instead of an engineer.

**How I built it:** I built it on n8n as the orchestration layer. Incoming tickets hit a webhook, which triggers a classification node that calls an LLM with the ticket content, the historical resolution data, and a taxonomy I defined for our ticket types — payments, integrations, infrastructure, data inconsistencies, and so on. Based on the classification, n8n routes the ticket through a decision tree to the right specialized path. Each path has its own logic — some auto-resolve by triggering a downstream action, some enrich the ticket with context from our database and post it to the right Slack channel, and others go into a capability-based roulette where I built a scoring system that matches the ticket to the engineer best suited to handle it, taking into account current load, domain expertise, and rotation fairness.

It's essentially an orchestrator with specialized sub-flows — the same pattern Félix is building toward, just at a smaller scale and built with n8n instead of a custom framework.

**How new developers join the pipeline:** One of the things I'm proudest of is that onboarding a new engineer into the on-call rotation is a single command. I packaged the engineer-side setup as a CLI installer that lives in our GitHub repo. A new dev clones the repo, runs one command in their terminal, and the installer authenticates them against our internal systems, registers their accounts — Slack, GitHub, our ticketing system, PagerDuty — into the capability matrix, pulls in their declared domain expertise from a config file they fill in, and adds them to the rotation roulette with the right scoring weights. Organizational rules, escalation policies, and allowed actions are inherited automatically. No manual configuration, no "did anyone add the new person to the rotation?" Slack threads. That's the difference between every engineer having their own ad-hoc setup and the org having a coherent on-call workforce.

**Where I'd take it next:** I'm exploring rebuilding this with Claude Code's new agent orchestration capabilities and the subagent / skills model — moving from a fixed n8n decision tree to a true agentic system where the orchestrator agent can reason about the ticket, decide which subagent expert to delegate to (DevOps subagent, Payments subagent, Data subagent), and where each subagent has its own context, tools, and skills loaded. Much more flexible than what I built originally, and the direction I'd want to take this kind of system at a place like Félix.

---

## The Sentry → Chargeback → School Email Agent

**The impact:** Chargebacks stopped breaking the payment flow. Instead of support contacting parents and creating friction on otherwise healthy accounts, the school resolves it internally — automatically, with zero human dispatch on our side. We protected payment continuity on accounts we would have otherwise lost momentum on.

**The problem:** The standard flow was — chargeback hits, support contacts the parent, the parent gets annoyed because they don't always remember the transaction, and the payment flow breaks. We were losing payment continuity on accounts that were otherwise healthy.

**How I built it:** Built on n8n, wired into our error and event pipeline. Our payment processor's chargeback events are captured in Sentry as a specific error type with structured metadata — transaction ID, parent ID, school ID, amount, and chargeback reason code. Sentry fires a webhook into n8n whenever one of these events is logged. The n8n workflow then enriches the event by querying our internal database to pull the full context — which school the parent belongs to, the school's billing contact, the student's account status, and the recent payment history for that family.

From there, an LLM node classifies the chargeback by reason — likely dispute, duplicate charge, unrecognized transaction, or genuine fraud signal — because the right action differs for each. For the majority of cases, which are disputes or unrecognized charges, the workflow drafts a templated email to the school's billing contact with all the context they need to reach out to the parent directly and resolve it internally, rather than us going to the parent ourselves. The email is sent automatically through our transactional email provider, and the case is logged in our CRM with the classification and action taken.

The key design choice was making this an agent that takes action, not just one that notifies. The previous version was a Slack alert that someone had to pick up and act on manually.

**Where I'd take it next:** A Claude Code subagent specialized in payment incidents, with skills loaded for our payment processor's API, our CRM, and our email templates — so the orchestrator can delegate any payment-related event, not just chargebacks, to that subagent and let it reason about the right action rather than running through a fixed n8n decision tree.

---

## The WhatsApp Collections Template Monitor

**The impact:** Protected the unit economics of the entire collections motion. A single misclassified template silently running for a few days could blow up our messaging costs — marketing templates are roughly 5x more expensive than utility templates. This agent prevents anywhere from hundreds to thousands of dollars per incident depending on how long the misclassification would have gone unnoticed. Build cost: half a day. It pays for itself in a week.

**The problem:** I built the WhatsApp collections system at Cometa end-to-end — the full pipeline from identifying delinquent accounts, segmenting them by days past due and behavior, selecting the right WhatsApp template for each segment, and dispatching through the WhatsApp Business API. The hidden risk: Meta classifies templates into categories — utility, authentication, marketing — and sometimes reclassifies a template you originally registered as "utility" into "marketing." At our volume, this silently destroys margin.

**How I built it:** A scheduled n8n workflow that runs on a cron, hitting the WhatsApp Business API to pull the current category of every template we have registered. It compares the live category against the expected category stored in our internal config — the source of truth for what each template should be. When it detects drift — a "utility" template now showing up as "marketing" — it fires an alert into the engineering Slack channel with the template name, old category, new category, date detected, and a direct link to the WhatsApp Business Manager so we can act on it in one click. The alert also includes the estimated cost delta based on our sending volume for that template over the last 7 days, so the urgency is quantified, not just stated.

**Where I'd take it next:** Bundling this into a broader "comms platform health" subagent — one that monitors not just template classification but also delivery rates, opt-out rates, and Meta's quality score for our number — so it can proactively flag any risk to our WhatsApp sending infrastructure before it affects the business.

---

## Tooling Philosophy

I work daily with Claude Code, Cursor, and occasionally Codex. I don't just use them as autocomplete — I build skills, configure them with project-specific context, and I'm thinking about how to package those configurations so a whole team can install them with one command and inherit organizational rules, guardrails, and allowed actions out of the box. That's the gap between "every engineer has their own AI setup" and "the org has a coherent AI workforce." I see the second as where Félix is going, and it's exactly the problem I want to be solving.

---

## How I See the Role

You want a TPM who can sit in architecture conversations and actually contribute — not just translate. Someone who can look at a department's workflow, identify where an agent fits, prototype it, work with engineers on production-grade deployment, and measure whether it moved the KPI. The end state is a fleet of specialized agents behind an orchestrator, each expert in their domain — DevOps, Finance, Support, Legal. I want to help build that.

---

## Build vs. Buy Answer

The WhatsApp collections system is a good example. I could have used an off-the-shelf dunning tool, but the WhatsApp template cost dynamics and the school-as-intermediary model made it cheaper and more controllable to build in-house. I generally lean toward buying for commoditized capabilities and building when the workflow is specific to our business model — or when the integration surface with external tools would end up being more work than the core build itself.

---

## How I'd Prioritize the First 10 Agents in 90 Days

I'd score each opportunity on three axes: measurable KPI impact, cost to build, and reversibility — the blast radius if the agent fails or hallucinates. I'd start with high-impact, low-blast-radius agents — internal Slack assistants, classification and routing systems, agents that draft but don't send. Then move to higher-blast-radius agents — anything touching customers, money, or production infrastructure — once we have observability and guardrails in place. In parallel, I'd interview one or two department heads per week to keep the pipeline of opportunities fresh and make sure we're solving real pain, not theoretical pain.

---

## Vocabulary that should land naturally

- *Orchestrator* / *sub-agents* / *specialized agents*
- *Agentic workflow*
- *RAG* (retrieval-augmented generation), *fine-tuning*, *evals*
- *Task success rate*, *latency*, *cost per task*
- *Production-grade*
- *2-week shipping cadence*
- *Build vs. buy*
- *Bias for action*
- *Blast radius* / *reversibility*
- *Observability* / *guardrails*
