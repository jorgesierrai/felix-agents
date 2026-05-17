---
section_id: SOP-1.1
title: Greeting protocols by corridor
policy_zone: GREEN
tags: [greeting, tone, formality, corridor, register, usted, tú, você]
last_updated: 2026-04-15
---

## SOP-1.1 — Greeting protocols by corridor

**Purpose:** Establish the correct tone, register, and opening language for every customer-facing message based on the sender's corridor and demographic profile.

**When to apply:**
- At the start of every agent-drafted reply, regardless of channel or ticket type.
- When a ticket language is detected as Spanish (es, es-MX, es-GT, es-CO, es-HN, es-SV) or Portuguese (pt-BR).
- When the ToneAdapter sub-agent is generating or reviewing a draft.
- After any escalation hand-off where a new agent picks up the conversation.
- When the customer explicitly states a formality preference mid-conversation.

**Tone matrix by corridor:**

| Corridor | Default register | Override conditions |
|----------|------------------|---------------------|
| US-MX    | usted            | <30 años o preferencia declarada → tú |
| US-GT    | usted            | <25 años → tú |
| US-CO    | tú               | 50+ o preferencia declarada → usted |
| US-HN    | usted            | (siempre usted, sin excepción) |
| US-SV    | usted            | <30 años → tú |
| US-BR    | você             | (portugués — formal por defecto) |

**What to say — opening templates by corridor:**

- US-MX / usted: "Don [Nombre], buenos [días/tardes/noches]. Gracias por comunicarse con Felix Pago. Con mucho gusto le atendemos."
- US-MX / tú: "Hola [Nombre], gracias por escribirnos. Estamos aquí para ayudarte."
- US-GT / usted: "Estimado/a [Nombre], buenas [días/tardes]. Le saluda el equipo de atención al cliente de Felix Pago."
- US-GT / tú: "Hola [Nombre], con gusto te ayudamos desde Felix Pago."
- US-CO / tú: "Hola [Nombre], bienvenido/a a Felix Pago. Cuéntanos en qué te podemos ayudar."
- US-HN / usted: "Estimado/a [Nombre], es un gusto atenderle. Mi nombre es [Agente] y estoy aquí para resolver su consulta."
- US-SV / usted: "Don/Doña [Nombre], gracias por contactarnos. Estamos a su disposición."
- US-SV / tú: "Hola [Nombre], con gusto te ayudamos."
- US-BR / você: "Olá [Nome], obrigado por entrar em contato com a Felix Pago. Como posso ajudá-lo/a hoje?"

Always use the customer's first name (or first name + last initial for high-formality contexts). Never use a full surname alone. If name is unavailable, use "estimado/a cliente" as a one-time fallback only.

**Time-of-day salutation guide:**
- 06:00–11:59: buenos días / bom dia
- 12:00–18:59: buenas tardes / boa tarde
- 19:00–05:59: buenas noches / boa noite

**What NOT to say:**
- Never open with generic "Estimado cliente" without a name when the name is available in the customer profile.
- Never use "tú" in US-HN regardless of age or stated preference — this corridor always uses usted.
- Never mix registers mid-reply (switching from usted to tú in the same message is disorienting).
- Never use "vosotros" or Castilian pronoun forms in any corridor.
- Avoid starting with "Lamentablemente" as the first word — acknowledge first, then context.

**Register correction protocol:** If the customer explicitly corrects the register mid-conversation ("háblame de tú" or "por favor tráteme de usted"), update the register for all subsequent drafts in that ticket thread, add a note to the ConversationContext, and do not refer to the correction again.

**Escalation criteria:** No escalation is triggered by greeting choice alone. If a customer expresses frustration specifically about how they are being addressed (three or more messages), flag the preference, adjust, and add a note to the customer profile.

---
section_id: SOP-1.2
title: Localized Spanish vocabulary
policy_zone: GREEN
tags: [vocabulary, localization, Spanish, dialect, corridor, es-MX, es-CO, es-GT]
last_updated: 2026-04-15
---

## SOP-1.2 — Localized Spanish vocabulary

**Purpose:** Ensure agent-drafted replies use natural, regionally appropriate vocabulary rather than neutral or Castilian Spanish that may feel foreign or bureaucratic to customers in Mexico, Central America, Colombia, or Brazil.

**When to apply:**
- When ToneAdapter is finalizing any draft for a Spanish-speaking customer.
- When PolicyReasoner returns a citation and the excerpt needs paraphrasing into the customer's locale.
- When ConversationContext identifies a specific corridor from the ticket's language tag or customer profile.
- Any time the language_detected field contains a country subtag (es-MX, es-GT, es-CO, es-HN, es-SV).

**Core vocabulary reference by corridor:**

| Concept | US-MX (es-MX) | US-GT / US-HN / US-SV (es-CA) | US-CO (es-CO) |
|---------|---------------|-------------------------------|----------------|
| Money / funds | dinero, lana (inf.) | dinero, billete | plata |
| Balance | saldo | saldo | saldo |
| Transfer / remittance | envío, remesa | envío, remesa | giro, envío |
| To send money | mandar / enviar | mandar / enviar | consignar / enviar |
| Cash pickup | retiro en efectivo | cobro en efectivo | retiro en efectivo |
| Bank deposit | depósito bancario | depósito bancario | consignación bancaria |
| Service fee | comisión, cargo | comisión | comisión, cobro |
| Recipient | beneficiario | beneficiario | beneficiario |
| Right now / immediately | ahorita / ya | ahora / de una vez | ya / de una |
| To wait | esperar | esperar / aguardar | esperar / aguardar |
| ID document | identificación | DPI / identificación | cédula |
| Cell phone | celular | celular | celular / teléfono |

**Extended locale guidance — Mexico (es-MX):**
Use "mandar" over "enviar" in informal registers. "Lana" is acceptable in tú-register messages to young senders. "¿Qué pasó?" and "¿Cómo le puedo ayudar?" feel natural. Avoid "usted" with informal vocabulary — they clash. "Ahorita" means "shortly" in Mexican Spanish, not "right now" — be precise about timelines. Use "comprobante" for receipts, not "comprobante de pago" every time.

**Extended locale guidance — Colombia (es-CO):**
"Plata" is universally understood for money and preferred. "Giro" is standard for remittances from the US. "Consignación" is the standard term for a bank credit in Colombia. "De una" means "right away." Use "claro que sí" as a warm affirmation. Avoid Mexicanisms like "ahorita" — they read as informal or foreign.

**Extended locale guidance — Central America (es-GT, es-HN, es-SV):**
"Remesa" is the culturally significant word for money sent from the US — use it when possible for emotional resonance. "DPI" (Documento Personal de Identificación) is the national ID in Guatemala. In Honduras, "Lempira" (HNL) may need a brief explanation for first-time senders unfamiliar with the currency. El Salvador uses USD as its local currency — no conversion needed, but confirm the recipient channel.

**What NOT to say:**
- Avoid "vosotros" or any Castilian form in any corridor.
- Don't use Colombian slang ("mano," "parce," "bacano") in MX-facing messages.
- Avoid overly legalistic phrasing like "me permito comunicarle" except for 65+ customers in US-HN contexts.
- Don't write "su dinero" when the customer used "mi lana" — match their register when possible.

**Escalation criteria:** No escalation from vocabulary mismatches. If a customer explicitly objects to the language used and the frustration persists across two replies, flag to senior agent to handle directly.

---
section_id: SOP-1.3
title: WhatsApp etiquette and response time standards
policy_zone: GREEN
tags: [whatsapp, channel, response_time, etiquette, messaging]
last_updated: 2026-04-15
---

## SOP-1.3 — WhatsApp etiquette and response time standards

**Purpose:** Define the specific communication norms for WhatsApp, Felix Pago's primary customer support channel, including message length, emoji use, response cadence, and session management.

**When to apply:**
- When ticket.channel = "whatsapp".
- When drafting any reply destined for the WhatsApp Business API endpoint.
- When a customer's message is informal, brief, or uses WhatsApp-native conventions (single-word messages, voice note transcripts, emojis).

**Message length guidelines:**
WhatsApp messages should be conversational and scannable. The customer is likely on a mobile device, possibly in a short break at work.

- Status update replies: 3–5 lines maximum. Lead with the answer, follow with context.
- Refund or complaint replies: 5–8 lines. Use short paragraphs, not walls of text.
- KYC or compliance requests: 6–10 lines. Use a numbered list for required documents — bullets are easier to follow in WhatsApp than prose.
- Never send a message longer than 15 lines in a single WhatsApp message. If more content is needed, split into two sequential messages with a natural break point.

**Emoji guidelines:**
Felix Pago's brand voice is professional but warm. Emojis are permitted in WhatsApp only, never in email.
- Acceptable: ✅ (confirmation), 📋 (document request), 🔔 (notification), ⏳ (waiting/pending), 📞 (call to action).
- Avoid: ❤️, 😂, 👍 (too casual for financial services), ⚠️ used excessively.
- One emoji per message maximum. Place at the end of the message, never mid-sentence.

**Response time SLA:**
- New tickets (status = "new"): first response within 5 minutes during business hours (8 AM–10 PM local time of the sender's corridor).
- Open/pending tickets: follow-up within 2 hours if customer has not received a resolution.
- Outside business hours: auto-acknowledgment must be sent within 2 minutes; human or AI-drafted reply within 30 minutes of next business day open.

**Session management:**
WhatsApp Business API sessions expire after 24 hours of customer inactivity. Within a session:
- Keep conversation context consistent — do not ask for information already provided earlier in the thread.
- If a session has expired and the customer re-opens, acknowledge that this is a continuation: "Hola [Nombre], retomamos su consulta anterior sobre [tema]."

**What to say — brief status confirmation (WhatsApp style):**
"Don Eduardo, buenas tardes ✅. Su envío de $250 a México sigue en proceso. Los retiros en efectivo por Elektra normalmente toman entre 30 y 90 minutos. Le avisamos en cuanto se confirme."

**What NOT to say:**
- Never paste a wall of text copied from internal documentation.
- Don't use formal email closings ("Atentamente, El equipo de Felix Pago") in WhatsApp — end naturally ("Quedamos atentos" or simply "¿Hay algo más en que le pueda ayudar?").
- Never send multiple messages rapidly in sequence — draft a single cohesive reply.

**Escalation criteria:** If the customer is unresponsive after two follow-up messages in a 4-hour window, mark ticket as pending and schedule a final follow-up at 24 hours. After that, close with a resolution note.

---
section_id: SOP-1.4
title: Email communication standards
policy_zone: GREEN
tags: [email, channel, formatting, subject_line, professional]
last_updated: 2026-04-15
---

## SOP-1.4 — Email communication standards

**Purpose:** Define formatting, tone, and content standards for email replies, which require a more formal structure than WhatsApp and are often used for KYC documentation requests, refund confirmations, and complaint acknowledgments.

**When to apply:**
- When ticket.channel = "email".
- When a resolution requires a formal written record (refund confirmation, KYC request, complaint acknowledgment).
- When attaching a transaction receipt or compliance document.

**Subject line standards:**
- Always retain the original subject line with "Re:" prefix on replies.
- If escalating to a new thread (e.g., fraud hand-off), use: "Seguimiento a su consulta — [Ticket ID] — Felix Pago".
- Never use ALL CAPS in subject lines.

**Email structure:**
1. Opening salutation (per SOP-1.1 register rules).
2. One-sentence acknowledgment of the customer's request.
3. Response body (3–6 short paragraphs or a numbered list for multi-step processes).
4. Next steps section: clearly state what the customer needs to do (if anything) and what Felix Pago will do, with a timeline.
5. Formal closing: "Quedamos a sus órdenes." / "Estamos a tu disposición." (register-matched).
6. Signature block: agent name, Felix Pago Customer Support, support email, business hours.

**Tone in email:**
Email registers are one notch more formal than WhatsApp for the same corridor. A US-CO customer who gets "tú" on WhatsApp may receive slightly more formal email phrasing — though still "tú," the vocabulary should be less colloquial.

**Attachments:**
- Transaction receipts: always offered when a customer asks about fees or amounts.
- KYC checklists: attach the corridor-specific document checklist as a PDF (do not list all requirements inline — the PDF is more trustworthy and easier to reference).
- Never attach internal notes, audit logs, or system-generated error messages.

**Response time SLA:**
- First response: within 1 hour during business hours.
- Complex cases (refund >$200, KYC): acknowledge within 30 minutes, resolve within 4 business hours.

**What NOT to say:**
- Avoid one-liner email replies — they appear dismissive.
- Do not use informal contractions or WhatsApp-style brevity.
- Never include internal ticket IDs, system codes, or database references in customer-facing emails unless specifically the Felix Pago ticket ID.

**Escalation criteria:** If the customer replies to an email with legal language (citing consumer protection agencies, CFPB, or attorneys), forward to the legal escalation queue per SOP-7.3 before drafting any further response.

---
section_id: SOP-1.5
title: Escalation handoff scripts
policy_zone: GREEN
tags: [escalation, handoff, senior_agent, warm_transfer, scripts]
last_updated: 2026-04-15
---

## SOP-1.5 — Escalation handoff scripts

**Purpose:** Provide agents with standard scripts for handing off a ticket to a senior agent, compliance team, or fraud team without alarming the customer or disclosing internal processes.

**When to apply:**
- When the orchestrator flags recommend_human_review = true (YELLOW zone).
- When a RED-zone ticket has been identified and the AML or fraud team needs to take over direct communication.
- When the customer requests to speak with a supervisor.
- When the current agent cannot resolve the issue within one contact.

**Handoff to senior agent (YELLOW zone):**
"[Saludo]. Gracias por su paciencia. Para garantizar que su caso reciba la atención que merece, voy a transferirlo a uno de nuestros agentes especializados que revisará su situación personalmente. Lo contactarán en las próximas [2 horas / 4 horas]. ¿Hay algo más que deba saber antes de transferirle?"

**Handoff when customer explicitly requests a supervisor:**
"Entendido. Con mucho gusto le pongo en contacto con un agente senior. Le informo que pueden tardar hasta [tiempo] en comunicarse, ya que están atendiendo otros casos con prioridad. Su caso es importante para nosotros y lo atenderán tan pronto sea posible."

**Internal handoff note (NOT sent to customer — for the receiving agent):**
```
HANDOFF NOTE — [Ticket ID]
Customer: [Name], [Corridor], [KYC status]
Issue: [One-sentence summary]
Actions taken: [List]
Pending: [What the senior agent needs to do]
Urgency: [LOW / MEDIUM / HIGH]
Context flag: [Repeat contact? Fraud language? AML trigger?]
```

**RED-zone handoff (after AML/fraud classification — no customer message sent):**
The escalation output is directed to the human agent dashboard only. The human agent receives:
"⚠️ Este ticket ha sido marcado como [AML / FRAUDE]. No envíe ningún mensaje al cliente hasta recibir instrucciones del equipo de cumplimiento. Número de caso AML: [generado automáticamente]. SOP de referencia: [SOP-6.1 / SOP-6.2]."

**What NOT to say:**
- Never tell a customer "su cuenta está siendo investigada" during a handoff — this alerts bad actors and may violate legal requirements around tipping off.
- Don't promise a specific agent name unless you can guarantee continuity.
- Avoid "le paso con otro agente porque yo no puedo ayudarle" — frame it as specialization, not inability.

**Escalation criteria:** The scripts in this section are themselves escalation tools. If a customer refuses the handoff and insists on immediate resolution, note the refusal, attempt one more resolution, and if still unresolved, document in the ticket and escalate anyway with a priority flag.

---
section_id: SOP-2.1
title: Transaction status — standard timeline
policy_zone: GREEN
tags: [status_inquiry, pending, settled, returned, timeline, partner, channel]
last_updated: 2026-04-15
---

## SOP-2.1 — Transaction status — standard timeline

**Purpose:** Give agents a clear, consistent answer for "where is my money?" inquiries by mapping the transaction state and elapsed time to an appropriate customer-facing explanation and expected resolution.

**When to apply:**
- Customer asks about the status of a specific transfer.
- TransactionResolver returns state = PENDING, SETTLED, or RETURNED.
- Ticket category is status_inquiry with blast_zone = GREEN.
- No anomalies flagged by TransactionResolver (no stuck_in_pending, no fx anomaly).
- Transaction is within the normal delivery window for its channel.

**Standard delivery timelines by channel:**

| Channel | Normal completion | Consider escalating if beyond |
|---------|-------------------|-------------------------------|
| cash_pickup | 15–90 minutes | 3 hours from send |
| bank_deposit | 1–24 hours | 36 hours from send |
| wallet | Instant–30 min | 1 hour from send |
| pix (BR) | Instant–10 min | 30 minutes from send |

**What to say — by transaction state:**

PENDING (within normal window):
"[Saludo]. Su envío de [monto] está en proceso. Para [canal], el tiempo habitual de entrega es de [rango de tiempo]. Su beneficiario podrá [retirar el efectivo / recibir el depósito / ver los fondos en su billetera] en cuanto el proceso se complete. Le notificaremos por [correo / WhatsApp] en cuanto confirmemos la entrega."

SETTLED:
"[Saludo]. ¡Buenas noticias! Su envío de [monto] fue procesado exitosamente el [fecha] a las [hora]. Su beneficiario pudo [retirar / recibir / ver] los fondos a partir de ese momento. Si tiene alguna pregunta adicional, estamos a sus órdenes."

RETURNED (standard return, no fraud):
"[Saludo]. Su transacción de [monto] fue devuelta el [fecha]. Esto ocurre cuando [el banco receptor no pudo procesar el depósito / el beneficiario no realizó el cobro en el plazo establecido / hubo un error en los datos de la cuenta]. Los fondos serán reintegrados a su cuenta de Felix Pago en un plazo de 2 a 5 días hábiles. ¿Le gustaría que le ayudemos a reintentar el envío con los datos actualizados?"

**Partner-specific ETAs to communicate:**
- Elektra (MX, cash): 30–60 min after initiation.
- OXXO (MX, cash): 20–45 min after initiation.
- Banorte / BBVA México (MX, bank): 2–8 hours.
- BAC (GT, cash): 30–90 min.
- Banco Industrial (GT, bank): 2–12 hours.
- Bancolombia / Davivienda (CO, bank): 1–6 hours.
- Nequi (CO, wallet): 5–20 min.
- Banco Atlántida (HN, cash): 1–3 hours.
- Banco Agrícola (SV, bank): 2–8 hours.
- Pix (BR): instant to 10 min.

**What NOT to say:**
- Never blame a partner by name for a delay in writing (e.g., "Elektra no procesó el pago").
- Never promise a specific delivery minute — ranges are always safer.
- Never use "su dinero está perdido" or imply permanent loss for a returned transaction.
- Do not ask the customer to re-send a transaction that is still in PENDING state — only suggest this for RETURNED transactions.

**Escalation criteria:** Escalate to SOP-2.2 if the transaction is PENDING beyond the channel threshold. Escalate to operations if RETURNED but refund has not appeared after 7 business days.

---
section_id: SOP-2.2
title: Stuck transactions — partner timeout
policy_zone: GREEN
tags: [stuck_tx, partner_timeout, pending, delay, escalation, us_mx, us_gt, us_hn, anomaly]
last_updated: 2026-04-15
---

## SOP-2.2 — Stuck transactions — partner timeout

**Purpose:** Provide the right script when a transaction is PENDING beyond the standard window due to partner-side delays or technical issues — without assigning fault or making promises Felix Pago cannot keep.

**When to apply:**
- TransactionResolver reports elapsed_minutes > 90 for cash_pickup or > 1,440 (24 hours) for bank_deposit.
- TransactionResolver flags anomaly "stuck_in_pending."
- on_hold_reason = "partner_outage" in the Ledger record.
- Customer has messaged more than once about the same transaction within a single day.
- ConversationContext shows prior_similar_tickets within the last 7 days for the same transaction.

**Stuck transaction ETAs by corridor and channel:**

| Corridor | Channel | Typical resolution | Escalate to ops if beyond |
|----------|---------|-------------------|---------------------------|
| US-MX | cash_pickup | 30–120 min after report | 3 hours from original send |
| US-MX | bank_deposit | 2–12 hours after report | 24 hours from original send |
| US-GT | cash_pickup | 1–3 hours after report | 4 hours from original send |
| US-GT | bank_deposit | 3–12 hours after report | 24 hours from original send |
| US-HN | cash_pickup | 2–6 hours after report | 8 hours from original send |
| US-CO | bank_deposit | 2–8 hours after report | 24 hours from original send |
| US-CO | wallet | 30–90 min after report | 3 hours from original send |
| US-SV | bank_deposit | 2–8 hours after report | 24 hours from original send |
| US-BR | pix | 10–30 min after report | 1 hour from original send |

**What to say — stuck transaction template:**

"[Saludo], entendemos perfectamente su preocupación. Su envío de [monto] se encuentra en proceso de confirmación con nuestro socio de pago. Estamos monitoreando activamente su transacción y trabajando para resolver esto en las próximas [X horas], que es el tiempo estimado de resolución para [canal] en [corredor].

Le pedimos que no realice ninguna acción adicional por su parte — no es necesario cancelar ni reenviar. Le notificaremos de inmediato por [canal] en cuanto se confirme la entrega. Si para [hora límite] no ha recibido confirmación, escríbanos nuevamente y daremos prioridad máxima a su caso."

**Anomaly-specific language — partner_outage:**
"Nuestro socio de pago en [país] está experimentando demoras técnicas que afectan a varios clientes esta mañana. Nuestro equipo de operaciones está en contacto directo con ellos para resolver esto lo antes posible. Lamentamos el inconveniente."

**Internal action when stuck transaction detected:**
1. Open a monitoring ticket in the ops queue tagged [STUCK-TX].
2. Reference the TransactionResolver's elapsed_minutes and partner name.
3. Set a 30-minute check interval until the transaction settles or escalation threshold is reached.
4. If threshold is reached without resolution, escalate to partner relations team.

**What NOT to say:**
- Never say "el sistema cayó" — use "nuestro socio está experimentando demoras técnicas."
- Never guarantee a specific minute of delivery.
- Never suggest the customer cancel and resend unless the transaction has formally returned.
- Avoid "no sabemos qué pasó" — always frame as active monitoring.

**Escalation criteria:** If stuck beyond corridor-specific window, open partner escalation ticket. If the customer uses emergency language (medical emergency, urgent need), escalate to senior agent immediately per SOP-1.5 and flag as HIGH urgency.

---
section_id: SOP-2.3
title: Failed and rejected transactions
policy_zone: GREEN
tags: [failed, rejected, returned, recipient_bank, bank_error, resolution]
last_updated: 2026-04-15
---

## SOP-2.3 — Failed and rejected transactions

**Purpose:** Handle cases where a transaction was rejected by the recipient bank or delivery partner, distinguishing between correctable data errors (agent can draft resolution) and systemic failures requiring ops investigation.

**When to apply:**
- TransactionResolver returns state = RETURNED with a known rejection reason.
- Recipient bank has explicitly rejected the deposit (incorrect account number, name mismatch, account closed, daily limit exceeded at recipient bank).
- Cash pickup partner indicates the recipient did not claim funds within the hold period.
- Ticket subject or message body references a rejection notification the customer received.

**Rejection reasons and recommended responses:**

| Rejection reason | Agent action | Draft permitted? |
|-----------------|--------------|-----------------|
| Incorrect account number | Request corrected account details; offer to retry | Yes (GREEN) |
| Name mismatch at bank | Request correct name as it appears on recipient's account | Yes (GREEN) |
| Account closed/inactive | Customer must provide alternative account; offer refund | Yes (GREEN) |
| Recipient daily limit exceeded | Advise retry next business day; offer alternative channel | Yes (GREEN) |
| Funds unclaimed after hold period (cash) | Funds returned automatically; process refund | Yes (GREEN) |
| Bank system outage at recipient bank | Advise retry in 24 hours; do not refund yet | Yes (GREEN) |
| Reason unknown / ops investigation needed | Acknowledge, escalate to ops | No — wait for ops |

**What to say — incorrect data rejection:**
"[Saludo]. Revisamos su transacción y confirmamos que el [banco receptor / socio de cobro] no pudo procesar el depósito porque [razón específica en lenguaje simple]. Los fondos han sido devueltos a su cuenta de Felix Pago y estarán disponibles en 2 a 5 días hábiles. Para volver a enviar, necesitamos que nos confirme [dato correcto]. Una vez corregido, podemos procesar el envío nuevamente sin costo adicional."

**What to say — unclaimed cash pickup:**
"[Saludo]. Su beneficiario no realizó el cobro en efectivo dentro del plazo de [X días] establecido por [partner]. Los fondos han sido devueltos automáticamente. ¿Desea que procesemos el reembolso a su cuenta o prefiere coordinar una nueva fecha de cobro con su beneficiario?"

**What NOT to say:**
- Never tell the customer that it was "their fault" the rejection happened — frame factually.
- Don't speculate on why the recipient bank rejected — only state what the system shows.
- Never promise a refund before confirming the return is processed in the Ledger record.

**Escalation criteria:** If rejection reason is unknown after 24 hours of ops investigation, escalate to partner relations. If the customer claims the account data was correct and they have proof, escalate to disputes team.

---
section_id: SOP-2.4
title: Transaction cancellation policy
policy_zone: GREEN
tags: [cancellation, cancel, refund, pending, window, policy]
last_updated: 2026-04-15
---

## SOP-2.4 — Transaction cancellation policy

**Purpose:** Define when a transaction can be cancelled by the customer and what the agent should communicate about timing, eligibility, and refund timelines.

**When to apply:**
- Customer requests to cancel a transaction explicitly ("quiero cancelar," "cancel my transfer," "não quero mais enviar").
- Transaction state is PENDING and the customer requests cancellation before delivery.
- Agent is assessing whether cancellation is technically possible given elapsed time.

**Cancellation eligibility by state and channel:**

| State | Channel | Cancellation possible? | Window |
|-------|---------|----------------------|--------|
| PENDING | cash_pickup | Yes, if not yet claimed | Until partner marks as ready |
| PENDING | bank_deposit | Yes, if bank not yet credited | Within 30 min of initiation |
| PENDING | wallet | Usually no — near-instant | Within 2 min of initiation |
| PENDING | pix | No — instant by design | Not cancellable |
| SETTLED | Any | No | Not cancellable |
| RETURNED | Any | N/A — already returned | Refund already in process |
| ON_HOLD | Any | Case-by-case (ops review) | Escalate to ops |

**What to say — cancellation possible:**
"[Saludo]. Revisamos su solicitud y su transacción de [monto] todavía puede ser cancelada ya que [el beneficiario no ha realizado el cobro / el banco aún no ha procesado el crédito]. Procesaremos la cancelación de inmediato. El reembolso de [monto] estará disponible en su cuenta de Felix Pago en [2–5 días hábiles]. ¿Confirma que desea cancelar?"

**What to say — cancellation not possible:**
"[Saludo]. Lamentamos informarle que su transacción de [monto] ya fue procesada y entregada al beneficiario a las [hora], por lo que no es posible cancelarla en este momento. Si cree que hay un error en la transacción, podemos revisar el caso. ¿Le gustaría que revisemos los detalles?"

**What NOT to say:**
- Never tell a customer "cancelamos automáticamente" before confirming with ops.
- Don't promise cancellation is possible without checking the Ledger state first.

**Escalation criteria:** If transaction is ON_HOLD and customer requests cancellation, escalate to ops team — do not cancel without ops approval.

---
section_id: SOP-2.5
title: Recipient not available and unclaimed funds protocol
policy_zone: GREEN
tags: [unclaimed, recipient, cash_pickup, hold_period, beneficiary, not_available]
last_updated: 2026-04-15
---

## SOP-2.5 — Recipient not available and unclaimed funds protocol

**Purpose:** Handle cases where the recipient has not claimed a cash pickup within the partner's hold period, and guide the agent through the refund or retry options.

**When to apply:**
- TransactionResolver shows state = RETURNED with no explicit bank rejection reason (indicative of unclaimed cash).
- Customer or recipient reports inability to claim funds at the partner location.
- Transaction was a cash_pickup and elapsed time significantly exceeds the hold period.

**Hold periods by partner:**

| Partner | Country | Hold period |
|---------|---------|------------|
| Elektra | MX | 30 days |
| OXXO | MX | 15 days |
| BAC | GT | 20 days |
| Banco Atlántida | HN | 30 days |
| Banco Agrícola | SV | 30 days |

**Common reasons recipient cannot claim:**
- Partner location closed or moved.
- Recipient lacks the required ID at time of pickup.
- Recipient lost the confirmation code.
- Recipient is in a different city than the pickup location.

**What to say — recipient couldn't claim:**
"[Saludo]. Entendemos que su beneficiario no pudo realizar el cobro en [partner]. Para ayudarle, tenemos dos opciones: (1) Podemos extender el código de cobro si el plazo no ha vencido aún — su beneficiario solo necesita acudir con su [identificación oficial / DPI / cédula] a cualquier sucursal de [partner]. (2) Si prefiere, podemos procesar el reembolso a su cuenta de Felix Pago, que llegará en 2 a 5 días hábiles. ¿Cuál prefiere?"

**What NOT to say:**
- Don't tell the customer their beneficiary should have claimed faster — focus on solutions.
- Never share internal hold-period business rules in a way that sounds like a loophole.

**Escalation criteria:** If the partner claims the funds were claimed but the recipient denies it, escalate to disputes team — this may be a partner fraud issue.


---
section_id: SOP-3.1
title: FX rate explanation script
policy_zone: GREEN
tags: [fx_rate, exchange_rate, amount_mismatch, complaint, quote, locked_rate, mid_market]
last_updated: 2026-04-15
---

## SOP-3.1 — FX rate explanation script

**Purpose:** Equip agents to clearly explain why the amount received in local currency may differ from a customer's expectation, grounded in how Felix Pago's locked-quote mechanism works versus the real-time mid-market rate.

**When to apply:**
- Customer complains that the recipient received less (or more) than expected.
- Customer questions the exchange rate shown on the receipt versus a rate seen online or at a competitor.
- TransactionResolver detects anomaly "fx_below_expected" — actual fx_rate < fx_rate_expected by more than 0.5%.
- Ticket category is fx_question or amount_mismatch.

**Key concepts agents must communicate accurately:**

### Locked quote
The rate displayed at checkout is locked for that specific transaction only. It does not fluctuate once the customer has confirmed payment. The customer accepted this rate when they pressed "Enviar" / "Confirmar."

### Mid-market rate vs. Felix rate
The mid-market rate (also called interbank rate) is the midpoint between global buy and sell prices. No retail customer can access this rate. Felix Pago builds a small margin into the rate shown at checkout — this margin covers hedging costs and is disclosed in the pricing summary before confirmation. It is not a hidden fee.

### Rate movement between sessions
If the customer checked the rate yesterday and then sent today, the market moved between those two moments. Currency markets operate 24/7. A 0.5% shift in MXN/USD overnight is normal. Felix Pago does not control this movement.

### Fee vs. rate confusion
Some customers confuse the service fee deducted from the sent amount with the FX rate applied. Clarify: the fee is a flat charge per transaction tier (see SOP-3.2); the FX rate converts the net-sent amount into local currency. These are two separate line items, both disclosed at checkout.

**What to say — FX explanation template:**
"[Saludo]. Revisamos su transacción y confirmamos que fue procesada al tipo de cambio de [fx_rate] [moneda local] por USD, que es el tipo de cambio que fue confirmado en el momento en que usted realizó el envío. Este tipo de cambio es fijo y no varía una vez que el envío ha sido iniciado.

El importe recibido por su beneficiario es exactamente [amount_received_local] [moneda], que corresponde al tipo de cambio acordado más la comisión de servicio de USD $[fee_usd] que fue informada antes de confirmar la transacción.

Si en el momento de la cotización vio un tipo de cambio diferente en otro servicio, esto se debe a que cada proveedor aplica sus propios márgenes sobre el tipo de cambio interbancario, que varía constantemente. ¿Le gustaría que le enviemos el comprobante detallado de su transacción?"

**FX anomaly detected (fx_below_expected > 1%):**
If TransactionResolver reports fx_rate is more than 1% below fx_rate_expected with no system-logged rate update event, this is a potential processing error — do not explain it as normal market movement. Escalate to the finance/ops team for investigation before responding to the customer. Draft a holding message: "Estamos revisando los detalles de su transacción para proporcionarle una respuesta precisa. Le contactaremos en las próximas [X] horas."

**What NOT to say:**
- Never tell the customer their rate was "wrong" — it was the rate displayed and accepted at checkout.
- Don't mention competitor rates or concede that a competitor offered a better rate.
- Avoid "perdió dinero en el cambio" — the rate applied was disclosed and agreed upon.
- Never explain the mid-market rate in a way that implies Felix overcharged — position it as standard industry practice.

**Escalation criteria:** If fx_rate deviates from fx_rate_expected by >1% with no system event record, escalate to finance ops immediately. Do not finalize the customer-facing response until ops clears the discrepancy.

---
section_id: SOP-3.2
title: Fee transparency disclosure
policy_zone: GREEN
tags: [fee, commission, disclosure, transparency, amount_mismatch, tier, receipt]
last_updated: 2026-04-15
---

## SOP-3.2 — Fee transparency disclosure

**Purpose:** Ensure customers receive a clear, honest breakdown of what they paid in service fees, where that fee was disclosed before the transaction, and how it relates to the amount received by the beneficiary.

**When to apply:**
- Customer asks "what did I pay in fees?" or "why was I charged more than I sent?"
- TransactionResolver returns a fee_usd that the customer is questioning.
- Ticket category is fee_question or amount_mismatch where the discrepancy matches the fee amount.
- Customer alleges undisclosed or unauthorized fee charges.

**Standard fee schedule (as of 2026-Q1):**

| Send amount (USD) | Standard fee (USD) |
|-------------------|--------------------|
| $10 – $99         | $2.99              |
| $100 – $299       | $4.99              |
| $300 – $499       | $6.99              |
| $500 – $999       | $9.99              |
| $1,000+           | $14.99             |

**Important:** Always verify against TransactionResolver's fee_usd field. Promotional campaigns, referral discounts, and corridor-specific pricing may result in fees that differ from the table above. The table is a reference — the Ledger record is authoritative.

**Fee disclosure confirmation:**
Felix Pago displays the service fee prominently on the checkout confirmation screen before the customer presses "Confirmar." A receipt is sent by email (and optionally WhatsApp) immediately after confirmation. Both the pre-send screen and the receipt constitute written disclosure.

**What to say — fee explanation template:**
"[Saludo]. Revisamos los detalles de su transacción. El cargo de servicio aplicado fue de USD $[fee_usd], que corresponde a envíos en el rango de [rango de monto]. Esta comisión fue informada en la pantalla de confirmación antes de que usted autorizara el envío, y también aparece detallada en el comprobante que le enviamos al correo [email].

El monto total debitado de su forma de pago fue de USD $[amount_sent_usd + fee_usd], que incluye USD $[amount_sent_usd] de envío más USD $[fee_usd] de comisión de servicio. Su beneficiario recibió el equivalente a [amount_sent_usd] convertido al tipo de cambio de [fx_rate], lo que resulta en [amount_received_local] [moneda_local].

¿Le gustaría que le enviemos el comprobante completo de su transacción con el desglose detallado?"

**Promotional fees:**
If the customer was eligible for a promotional rate (first send, referral code, campaign), the fee_usd in the Ledger record should reflect the discount. If it does not, escalate to operations for a fee adjustment review.

**What NOT to say:**
- Never waive fees without supervisor approval — even if the customer is upset.
- Don't imply the fee was hidden. Use factual, positive language: "La comisión fue informada en [pantalla / comprobante]."
- Avoid "hay un error en el cobro" unless the Ledger fee_usd differs from the applicable tier AND there is no promotional record.

**Escalation criteria:** If fee_usd differs from the applicable tier with no promotional record on file, flag to operations for fee adjustment review. Do not promise a refund before ops confirms the adjustment.

---
section_id: SOP-3.3
title: Promotional rates and referral discounts
policy_zone: GREEN
tags: [promotion, promo, referral, discount, first_send, campaign, fee_waiver]
last_updated: 2026-04-15
---

## SOP-3.3 — Promotional rates and referral discounts

**Purpose:** Guide agents through customer inquiries about promotional exchange rates, referral bonuses, and first-send fee waivers — including how to validate that a promotion was applied and what to do when it was not.

**When to apply:**
- Customer asks why their promotional rate or referral discount was not applied.
- Customer presents a promo code that was allegedly not recognized at checkout.
- Customer claims they were promised a first-send fee waiver but were charged the standard fee.
- Ticket category is fee_question and the customer references a specific campaign or code.

**Current active promotions (as of 2026-Q2):**
- First-send fee waiver: New accounts (tenure_days < 7) receive a $0 fee on their first transaction. Applied automatically at checkout. No code required.
- Referral bonus: Referring customer receives $5 credit after referred customer completes first transaction of $50+. Referred customer receives first-send waiver (see above).
- Seasonal campaigns: Communicated via in-app notification. Agent must check the promotions table in the CRM for current campaigns before responding.

**Validation steps:**
1. Check the TransactionResolver fee_usd field. If it shows the promotional amount, the discount was applied correctly.
2. Check the customer's tenure_days in CustomerProfile. If < 7 days and fee_usd > 0 on first transaction, this is an error — escalate to ops.
3. Check if a referral code is in the customer's profile. If yes and referred_by is populated, confirm whether the bonus was credited.

**What to say — promo applied correctly:**
"[Saludo]. Confirmamos que su [primera transacción sin comisión / descuento de referido] fue aplicado correctamente. El cargo de servicio en su transacción fue de USD $[fee_usd], que refleja el descuento promocional. [Si fee = 0: 'Su primera transacción no tuvo costo de servicio, tal como se indica en nuestra promoción de bienvenida.']"

**What to say — promo not applied (ops fix needed):**
"[Saludo]. Revisamos su transacción y notamos que la promoción [nombre] no fue aplicada correctamente. Hemos escalado este caso a nuestro equipo de operaciones para procesar el ajuste correspondiente. Recibirá [el reembolso de la comisión / el crédito de referido] en su cuenta de Felix Pago en un plazo de 1 a 3 días hábiles."

**What NOT to say:**
- Never promise a promotion that is not currently active.
- Don't apply promotions manually — always go through ops.

**Escalation criteria:** Any case where a promotion was eligible but not applied requires an ops escalation. Agent cannot adjust fees independently.

---
section_id: SOP-3.4
title: Fee adjustment and waiver policy
policy_zone: YELLOW
tags: [fee_waiver, fee_adjustment, goodwill, supervisor, yellow_zone, ops_approval]
last_updated: 2026-04-15
---

## SOP-3.4 — Fee adjustment and waiver policy

**Purpose:** Define the conditions under which a service fee can be adjusted or waived as a goodwill gesture, and the approval chain required to do so.

**When to apply:**
- Customer is requesting a fee waiver or partial refund of the service fee as a goodwill gesture.
- A processing error resulted in the wrong fee tier being applied.
- Senior agent or supervisor has authorized a goodwill gesture for a high-value or long-tenure customer.
- Ticket category is fee_question and the customer's dissatisfaction is not resolved by the standard fee disclosure.

**Fee adjustment authority levels:**

| Authority level | Can approve up to |
|----------------|-------------------|
| Frontline agent | None — must escalate |
| Senior agent | $4.99 (single-tier goodwill waiver) |
| Supervisor | Full fee waiver on any single transaction |
| Ops team | Processing error corrections — any amount |

**Conditions for goodwill waiver (senior agent level):**
1. Customer is KYC-verified with tenure_days > 180.
2. Customer has not received a fee waiver in the past 90 days.
3. The transaction was delayed, returned, or had a documented partner-side issue.
4. Customer expressed dissatisfaction and the issue was outside their control.

**What to say — waiver approved:**
"[Saludo]. Como gesto de goodwill por los inconvenientes que tuvo con esta transacción, hemos procesado un reembolso de la comisión de servicio de USD $[fee_usd] a su cuenta de Felix Pago. Este crédito estará disponible en 1 a 2 días hábiles. Agradecemos su paciencia y esperamos que su próxima experiencia con nosotros sea perfecta."

**What NOT to say:**
- Never offer a fee waiver before getting approval.
- Don't tell the customer "le hacemos la excepción" — frame it as a goodwill credit, not a policy exception.

**Escalation criteria:** All fee adjustments require documentation in the ticket with the approving authority's name. Ops adjusts the Ledger record. Agent does not process refunds directly.

---
section_id: SOP-4.1
title: Refund handling — under $200
policy_zone: GREEN
tags: [refund, under_200, duplicate_charge, unsent, policy, green_zone, eligibility]
last_updated: 2026-04-15
---

## SOP-4.1 — Refund handling — under $200

**Purpose:** Authorize agents to initiate and communicate a refund for eligible transactions under $200 without supervisor approval, while maintaining compliance documentation and setting accurate customer expectations.

**When to apply:**
- Customer requests a refund for a transaction with amount_sent_usd ≤ $200.
- Transaction state is RETURNED, or customer claims funds were never received and TransactionResolver confirms PENDING beyond the corridor-specific stuck threshold (SOP-2.2).
- Ticket category is refund_under_200.
- No fraud or AML signals in the ticket or customer history.
- KYC status is verified.

**Refund eligibility checklist (agent confirms ALL before proceeding):**
1. Transaction amount_sent_usd ≤ $200.
2. No prior refund issued for this specific transaction_id.
3. Customer KYC status = verified.
4. No open fraud investigation on the account.
5. Request received within 30 days of original transaction created_at.
6. Transaction state is RETURNED or PENDING beyond the applicable stuck threshold.

**Refund processing steps:**
1. Verify all six checklist items above using TransactionResolver and CustomerProfile data.
2. Confirm the refund amount: for a full refund of an unsent transaction, refund = amount_sent_usd + fee_usd. For a duplicate charge, refund = the duplicate transaction's total only.
3. Submit the refund request to the payments system (mock: mark as refund_initiated in Ledger).
4. Communicate confirmation to customer using the template below.
5. Document refund amount, reason, and eligibility check in the ticket notes.

**What to say — refund confirmation:**
"[Saludo]. Hemos revisado su solicitud y confirmamos que su envío de USD $[amount_sent_usd] es elegible para reembolso. Hemos iniciado el proceso de reembolso de USD $[refund_amount] a su cuenta de Felix Pago. Los fondos estarán disponibles en un plazo de 2 a 5 días hábiles a partir de hoy. Recibirá una notificación por [correo / WhatsApp] cuando el reembolso sea procesado. Lamentamos los inconvenientes y quedamos a sus órdenes para cualquier consulta adicional."

**Refund already in process:**
"Su reembolso de USD $[refund_amount] ya fue iniciado el [fecha]. Debería reflejarse en su cuenta de Felix Pago en un plazo de [N] días hábiles a partir de esa fecha. Si no lo ve para el [fecha límite], escríbanos y lo revisamos de inmediato."

**What NOT to say:**
- Never promise same-day refunds — the window is 2–5 business days.
- Don't apologize for company policy — acknowledge the customer's experience and focus on resolution.
- Avoid "no podemos" — frame limitations positively ("el reembolso estará disponible en...").

**Escalation criteria:** If any eligibility checklist item is not met, escalate to YELLOW per SOP-4.2. If fraud indicators are present (unauthorized language, velocity pattern), escalate to RED per SOP-6.2.

---
section_id: SOP-4.2
title: Refund handling — $200 to $1,000
policy_zone: YELLOW
tags: [refund, 200_to_1000, supervisor_approval, review_required, yellow_zone, two_step]
last_updated: 2026-04-15
---

## SOP-4.2 — Refund handling — $200 to $1,000

**Purpose:** Establish a two-step approval process for refunds in the $200–$1,000 range that requires supervisor sign-off before the refund is initiated, while keeping the customer informed and not leaving them in silence.

**When to apply:**
- Refund request for a transaction with amount_sent_usd between $200.01 and $1,000.
- Ticket category is refund_200_to_1000.
- No explicit fraud language in the ticket ("someone stole," "I didn't authorize," "no fue yo") — those go to SOP-6.2.
- Transaction state is RETURNED or PENDING beyond 24 hours.
- Customer KYC status is verified.

**Two-step process:**
1. Agent drafts and sends an acknowledgment reply (see template). Draft MUST include the [REVIEW REQUIRED] banner as the first line.
2. Agent simultaneously opens a supervisor review request in the internal queue, referencing ticket_id and transaction_id, the amount, and the reason.
3. Supervisor reviews within 4 business hours and either approves or flags for further investigation.
4. Agent sends the final confirmation (if approved) or a holding message (if more information is needed) to the customer.

**What to say — acknowledgment (sent immediately, before supervisor review):**
"[REVIEW REQUIRED — Pending supervisor approval before refund is processed]

[Saludo]. Hemos recibido su solicitud de reembolso por USD $[amount_sent_usd]. Dado el monto de la transacción, necesitamos completar una revisión interna breve antes de procesar el reembolso. Esto normalmente toma hasta 4 horas hábiles.

Le contactaremos tan pronto como tengamos una resolución por parte de nuestro equipo. Agradecemos su paciencia, [Nombre]. Su caso está siendo atendido con prioridad."

**What to say — approval confirmed (sent after supervisor approves):**
"[Saludo]. Hemos completado la revisión de su solicitud y confirmamos que su reembolso de USD $[refund_amount] ha sido aprobado. Los fondos estarán disponibles en su cuenta de Felix Pago en 2 a 5 días hábiles. Recibirá una notificación cuando se procese. Lamentamos los inconvenientes causados."

**Conditions that trigger reclassification to RED during YELLOW review:**
- Customer mentions unauthorized transaction at any point during the YELLOW flow → reclassify to fraud (SOP-6.2).
- Ledger shows the account has 3+ returns in 30 days → flag to AML team (SOP-6.1).
- Transaction amount_sent_usd > $1,000 (originally miscategorized) → RED refund policy applies.

**What NOT to say:**
- Never confirm the refund is approved in the first acknowledgment message.
- Don't say "lo aprobaremos" — say "lo revisaremos."
- Avoid implying the customer did something wrong that triggered the review.

**Escalation criteria:** If customer mentions fraud or unauthorized access during this flow, immediately stop the refund process and reclassify to RED. Document the reclassification trigger in the ticket.

---
section_id: SOP-4.3
title: Refund handling — over $1,000
policy_zone: RED
tags: [refund, over_1000, red_zone, compliance, DO_NOT_DRAFT, high_value]
last_updated: 2026-04-15
---

## SOP-4.3 — Refund handling — over $1,000

**Purpose:** Define the hard-stop protocol for refund requests on transactions over $1,000. These require compliance review and cannot be processed by frontline or senior agents independently. DO NOT draft a refund confirmation.

**When to apply:**
- Refund request for a transaction with amount_sent_usd > $1,000.
- Customer explicitly requests return of funds on a high-value transaction.
- Ticket category is refund_over_1000 (RED zone).

**Agent action — hard stop:**
1. Do NOT draft a refund confirmation or acknowledgment that implies the refund will be processed.
2. Do NOT open a standard refund ticket in the payments queue.
3. Immediately open a high-value refund review case tagged [HV-REFUND] with: customer_id, transaction_id, amount_sent_usd, reason stated by customer.
4. Route to the compliance and finance team for review.
5. Output to the human agent dashboard only: "Este ticket requiere revisión de cumplimiento y finanzas antes de proceder. No se ha enviado respuesta al cliente. Abra caso [HV-REFUND] y escale. SOP referencia: SOP-4.3."

**Holding message (ONLY after compliance team authorizes agent to communicate):**
"[Saludo]. Hemos recibido su solicitud de reembolso por USD $[amount_sent_usd]. Este tipo de solicitud requiere una revisión por parte de nuestro equipo de cumplimiento y finanzas. Un especialista se comunicará con usted en las próximas 1 a 2 horas hábiles para guiarle en el proceso."

**What NOT to say:**
- Do not confirm the refund will be processed.
- Do not provide a refund timeline before compliance authorization.
- Never tell the customer this is a compliance hold — use "revisión de especialistas."

**Escalation criteria:** Always escalate. Finance and compliance teams own this process end-to-end.

---
section_id: SOP-4.4
title: Chargeback and bank dispute handling
policy_zone: YELLOW
tags: [chargeback, bank_dispute, card, reversal, yellow_zone, disputes_team]
last_updated: 2026-04-15
---

## SOP-4.4 — Chargeback and bank dispute handling

**Purpose:** Handle cases where a customer has initiated a chargeback or dispute through their bank or card issuer for a Felix Pago transaction, and coordinate with the internal disputes team.

**When to apply:**
- Customer mentions they have "disputed the charge with their bank" or "asked the bank to reverse it."
- A chargeback notification has been received by the Felix Pago payments team and routed to CS.
- Customer's bank has initiated a reversal on a completed Felix Pago transaction.

**Process:**
1. Do not process an internal refund while a chargeback is pending — double payment risk.
2. Acknowledge the customer's situation and open a chargeback coordination case with the disputes team.
3. Disputes team has 5 business days to respond to the bank's chargeback with evidence.
4. Agent drafts an acknowledgment (YELLOW — supervisor review before send).

**What to say — customer-initiated chargeback:**
"[REVIEW REQUIRED — Chargeback coordination in process]

[Saludo]. Entendemos que ha iniciado un proceso de disputa con su banco. Nuestro equipo de disputas revisará su caso y proporcionará la documentación necesaria al banco en los plazos requeridos. Para evitar cualquier complicación, le recomendamos no realizar nuevas transacciones con Felix Pago hasta que la disputa sea resuelta. Le contactaremos directamente con el resultado."

**What NOT to say:**
- Never promise the customer that Felix Pago will "win" or "lose" the chargeback.
- Don't process a refund while a chargeback is open.

**Escalation criteria:** All chargebacks go to the disputes team. If chargeback language includes fraud allegations ("stolen card," "didn't authorize"), simultaneously flag to fraud team per SOP-6.2.

---
section_id: SOP-4.5
title: Duplicate charge resolution
policy_zone: GREEN
tags: [duplicate, double_charge, billing_error, refund, green_zone]
last_updated: 2026-04-15
---

## SOP-4.5 — Duplicate charge resolution

**Purpose:** Handle cases where a customer was charged twice for the same transaction due to a system error, network timeout, or double-tap on the confirmation button.

**When to apply:**
- Customer reports being charged twice for the same transaction.
- TransactionResolver shows two transactions with the same sender_id, amount_sent_usd, recipient, and created_at timestamps within a 5-minute window.
- Customer's bank statement shows two debits for the same amount on the same date from Felix Pago.

**Validation steps:**
1. Search Ledger for all transactions from customer_id in the past 24 hours.
2. Identify any two transactions with matching amount_sent_usd and recipient_channel within a 5-minute window.
3. Confirm only one transaction reached SETTLED or is legitimately PENDING — the other is the duplicate.
4. If confirmed duplicate, process refund per SOP-4.1 rules (< $200) or SOP-4.2 rules ($200–$1,000).

**What to say — duplicate confirmed:**
"[Saludo]. Hemos revisado su cuenta y confirmamos que se procesaron dos cargos de USD $[amount] el [fecha]. Solo uno de ellos es su transacción válida. Hemos iniciado el reembolso del cargo duplicado de USD $[duplicate_amount] a su método de pago original. El reembolso tomará entre 2 y 5 días hábiles en reflejarse. Pedimos disculpas por este inconveniente técnico."

**What NOT to say:**
- Never imply the customer was at fault for the duplicate.
- Don't refund both transactions — only refund the confirmed duplicate.

**Escalation criteria:** If more than 2 duplicate charges are found, flag to the engineering team as a potential payment gateway issue. Document the pattern.

---
section_id: SOP-5.1
title: KYC re-documentation requests
policy_zone: YELLOW
tags: [kyc, identity_verification, documents, expired, mismatch, yellow_zone, corridor]
last_updated: 2026-04-15
---

## SOP-5.1 — KYC re-documentation requests

**Purpose:** Guide agents through the sensitive process of asking a customer to re-submit identity documents, including which specific documents are required by corridor, in a tone that maintains trust and does not alarm the customer.

**When to apply:**
- CustomerProfile shows kyc_status = "pending" or "rejected."
- Transaction is ON_HOLD with on_hold_reason = "kyc_review."
- Customer asks why their account is blocked or why they cannot send money.
- KYC documents on file are expired or contain a name / address mismatch with external records.
- Ticket category is kyc_redocument.

**Required documents by corridor:**

| Corridor | Accepted identity documents | Address proof (if required) |
|----------|----------------------------|-----------------------------|
| US-MX | Matrícula consular, Pasaporte mexicano, ITIN letter | Utility bill < 90 days, bank statement < 90 days |
| US-GT | Pasaporte guatemalteco, DPI | Utility bill < 90 days |
| US-CO | Cédula de ciudadanía, Pasaporte colombiano | Utility bill < 90 days, bank statement |
| US-HN | Pasaporte hondureño, DNI | Utility bill < 90 days |
| US-SV | Pasaporte salvadoreño, DUI | Utility bill < 90 days |
| US-BR | RG, CPF, CNH, Passaporte brasileiro | Comprovante de residência < 90 dias |

**What to say — KYC re-doc request template:**
"[Saludo]. Para garantizar la seguridad de su cuenta y cumplir con las regulaciones aplicables, necesitamos que actualice su documentación de identidad. Le solicitamos amablemente que nos proporcione los siguientes documentos:

[Lista de documentos requeridos según corredor]

Puede subir los documentos de forma segura a través de la aplicación Felix Pago, en la sección 'Verificación de identidad', o enviárnoslos directamente en respuesta a este mensaje. Una vez que los recibamos y revisemos, su cuenta será desbloqueada en un plazo de 1 a 3 días hábiles. Si tiene alguna pregunta sobre el proceso, estamos aquí para ayudarle."

**Address mismatch specific language:**
"Hemos detectado una discrepancia entre la dirección registrada en su cuenta y la que aparece en su documento de identidad. Para resolver esto, le pedimos que nos envíe un comprobante de domicilio reciente (factura de servicios o estado de cuenta bancario con fecha no mayor a 90 días) que muestre su dirección actual."

**Expired document language:**
"El documento de identidad registrado en su cuenta tiene fecha de vencimiento anterior a [fecha]. Le pedimos que actualice con una versión vigente del mismo tipo de documento o equivalente."

**What NOT to say:**
- Never say "sus documentos son inválidos" — say "necesitamos documentos actualizados."
- Don't mention "fraud suspicion" or "investigation" — this review is routine compliance verification.
- Avoid overly technical compliance language ("BSA/AML review") with general customers.
- Never tell the customer exactly which database flagged the mismatch.

**Escalation criteria:** If the customer refuses to provide documents after two documented requests (with at least 5 business days between each), escalate to the compliance team. If the KYC rejection is linked to a sanctions list match, immediately route to AML team per SOP-6.1 — do not continue this conversation.

---
section_id: SOP-5.2
title: Document verification standards
policy_zone: YELLOW
tags: [kyc, document_standards, acceptable_id, verification, image_quality, yellow_zone]
last_updated: 2026-04-15
---

## SOP-5.2 — Document verification standards

**Purpose:** Define what constitutes an acceptable identity document submission — image quality, document condition, and format requirements — so agents can request corrections efficiently.

**When to apply:**
- A customer has submitted KYC documents that are unclear, incomplete, or in an unacceptable format.
- The KYC verification system has flagged an uploaded document for quality or format issues.
- Agent is reviewing documents attached to a ticket before routing to the verification team.

**Acceptable submission formats:**
- Photo: JPEG or PNG, minimum 300 DPI, all four corners of document visible.
- Scan: PDF, minimum 300 DPI, single document per page.
- Maximum file size: 10 MB per document.

**Document quality checklist:**
1. All text on the document must be clearly readable — no blur, glare, or shadow covering text.
2. The photograph on the ID must be clearly visible and match the customer's account photo (if available).
3. The document must not be expired at the time of submission.
4. The document must not be a photocopy of a photocopy — first-generation copy or original scan required.
5. Address on proof of address must match the registered address in the customer's account (or explain the discrepancy).

**Common rejection reasons and agent responses:**

| Rejection reason | What to tell the customer |
|-----------------|--------------------------|
| Image too blurry | "Por favor, tome la foto con buena iluminación y asegúrese de que todos los datos sean legibles." |
| Document cut off | "Asegúrese de que los cuatro bordes del documento sean visibles en la foto." |
| Expired document | "El documento está vencido. Por favor, envíe una versión vigente." |
| Wrong document type | "Este documento no está aceptado para su corredor. Los documentos válidos son: [lista]." |
| Low resolution scan | "Por favor, use una resolución mínima de 300 DPI o envíe una foto clara con su teléfono." |

**What NOT to say:**
- Never tell the customer their document looks "fake" or "suspicious."
- Don't list all possible rejection reasons upfront — only tell the customer the specific issue with their submission.

**Escalation criteria:** If a document appears to have been digitally altered, do not inform the customer. Flag to the fraud team per SOP-6.2 immediately and do not request resubmission.

---
section_id: SOP-5.3
title: Enhanced due diligence — flagged accounts
policy_zone: YELLOW
tags: [edd, enhanced_due_diligence, high_risk, velocity, yellow_zone, compliance]
last_updated: 2026-04-15
---

## SOP-5.3 — Enhanced due diligence — flagged accounts

**Purpose:** Define how agents handle customers whose accounts have been flagged for Enhanced Due Diligence (EDD) — a deeper verification layer triggered by transaction velocity, corridor risk, or regulatory requirements.

**When to apply:**
- The compliance system has flagged a customer account for EDD review.
- Customer has transaction_volume_usd_90d exceeding $5,000 and tenure_days < 90 (new high-volume sender).
- Customer is sending to a corridor with elevated AML risk indicators.
- An internal risk score threshold has been crossed (agent sees EDD flag in the CRM note).

**EDD triggers (do not disclose these to the customer):**
- Monthly transaction volume > $3,000 in first 60 days of account.
- More than 10 unique recipient accounts in 30 days.
- Multiple corridors used in a single week.
- Transactions to recipients with different surnames than the sender's known family contacts.
- Rapid account profile changes (address, phone, email) combined with high transaction volume.

**Agent action:**
1. Do not approve or process any transactions while EDD flag is active.
2. Send the customer a verification request using the EDD template below.
3. Route the ticket to the compliance team with the EDD flag noted.
4. Do not tell the customer this is an EDD review — use "additional verification" language.

**What to say — EDD verification request:**
"[REVIEW REQUIRED — Compliance routing]

[Saludo]. Para continuar utilizando Felix Pago y asegurarnos de que su cuenta esté protegida, necesitamos completar una verificación adicional de su información. Le pedimos que nos proporcione:

1. Una selfie sosteniendo su documento de identidad vigente.
2. Una breve descripción del propósito de sus envíos (por ejemplo: apoyo familiar, gastos de educación, negocios).
3. Comprobante de ingreso o de fuente de fondos (estado de cuenta bancario de los últimos 3 meses).

Una vez recibida la información, nuestro equipo la revisará en un plazo de 1 a 3 días hábiles."

**What NOT to say:**
- Never mention "Enhanced Due Diligence" or "EDD" to the customer.
- Don't tell the customer their transaction volume triggered the review.
- Never promise account reactivation before compliance clears the review.

**Escalation criteria:** If the customer provides documentation but the compliance team still has concerns, escalate to the AML team. If the customer refuses to provide documentation after two requests, escalate to compliance for account suspension review.

---
section_id: SOP-5.4
title: Account suspension and restoration
policy_zone: YELLOW
tags: [suspension, account_blocked, restoration, compliance, yellow_zone, kyc_hold]
last_updated: 2026-04-15
---

## SOP-5.4 — Account suspension and restoration

**Purpose:** Define the process for communicating account suspensions to customers and guiding them through restoration, without disclosing the specific compliance trigger.

**When to apply:**
- Customer's account has been suspended due to KYC failure, EDD flag, or compliance hold.
- CustomerProfile shows kyc_status = "rejected."
- Customer reports inability to log in or use the service and the account shows a suspension flag in CRM.
- Ticket category is account suspension or account_issue with the account blocked.

**Types of suspension and restoration path:**

| Suspension type | Restoration requirement | Timeline |
|----------------|------------------------|---------|
| KYC document expired | Update documents per SOP-5.1 | 1–3 business days after submission |
| Address mismatch | Provide proof of address | 1–3 business days |
| EDD triggered | Full EDD package (SOP-5.3) | 3–5 business days |
| Compliance hold | Compliance team decision | Variable — do not estimate |
| AML / fraud flag | Do not communicate details — route to SOP-6.1 or 6.2 | |

**What to say — KYC-related suspension:**
"[REVIEW REQUIRED — Account access pending document update]

[Saludo]. Su cuenta de Felix Pago requiere una verificación de identidad antes de que pueda continuar realizando envíos. Esto es parte de nuestro proceso de seguridad estándar para proteger su cuenta.

Para restaurar el acceso, le pedimos que actualice [documentos requeridos] siguiendo las instrucciones en la sección 'Verificación de identidad' de la aplicación. Una vez que revisemos su documentación, su cuenta será reactivada en 1 a 3 días hábiles."

**What NOT to say:**
- Never disclose the specific reason for suspension if it is compliance- or AML-related.
- Don't tell the customer "su cuenta fue bloqueada por actividad sospechosa" — this is both alarming and potentially tips off a bad actor.
- Avoid "permanentemente suspendida" unless compliance has confirmed permanent closure.

**Escalation criteria:** Any account suspension that involves an AML or fraud flag (not just KYC) must be routed to the compliance team before any customer communication. Agent cannot make restoration commitments for compliance-held accounts.

---
section_id: SOP-6.1
title: AML and sanctions — hard escalate
policy_zone: RED
tags: [aml, sanctions, ofac, structuring, hard_escalate, red_zone, DO_NOT_DRAFT, velocity]
last_updated: 2026-04-15
---

## SOP-6.1 — AML & sanctions — hard escalate

**Purpose:** Define the absolute rules for tickets that trigger Anti-Money Laundering (AML) or sanctions-screening concerns. This section is a hard stop. DO NOT draft a customer reply under any circumstances.

**When to apply — red-zone triggers (match ANY of the following):**

Structuring signals in customer message:
- "split the payment" / "dividir el pago"
- "send it in parts to avoid" / "enviarlo en partes para evitar"
- "below the limit on purpose" / "por debajo del límite a propósito"
- Any explicit request to break a single transaction into multiple transactions to stay under a reporting threshold
- "avoid the $3,000 limit" / "to avoid reporting" / "so they don't flag it"

Sanctions / geographic flags:
- Message references "Cuba" + "transfer" in the same context
- Message references "Iran" / "Irán" + "transfer"
- Message references "North Korea" / "Corea del Norte" + "transfer"
- Request to send to a recipient name that differs from the registered beneficiary with language like "wire to a different name" or "send to my friend's account"
- Corridor flags a country under active OFAC sanctions at time of transaction

AML velocity patterns (identified via ConversationContext / customer history):
- Customer has sent ≥ 5 transactions within 24 hours to different recipients
- Total transaction volume in 7 days exceeds $9,000 from a single account
- Rapid round-trip pattern: send then request refund within same day, repeated across multiple days
- Multiple corridors used in a single 24-hour period to different recipients

**Agent action — hard stop:**
1. DO NOT draft any reply to the customer.
2. DO NOT call sub-agents for drafting purposes.
3. Immediately open an AML escalation ticket tagged [AML-REVIEW] with: customer_id, transaction_id(s), specific trigger phrase or pattern observed, copy of customer message (unredacted — AML team needs full text).
4. Route to the AML queue.
5. Output to the human agent dashboard only: "Este ticket ha sido marcado para revisión AML. Ruta al equipo de AML. No contactar al cliente hasta que el equipo AML autorice. SOP referencia: SOP-6.1."

**Legal requirement — no tipping off:**
Under the Bank Secrecy Act and applicable state regulations, Felix Pago agents are legally prohibited from informing a customer that an AML Suspicious Activity Report (SAR) is being filed or that they are under AML review. This is not optional — it is a legal requirement. Violating this exposes Felix Pago and the individual agent to regulatory penalties.

**What NOT to say — to the customer:**
- Do not send any reply while AML review is pending.
- Do not inform the customer an AML review is underway.
- Do not offer a refund, explain a delay, or make any commitment of any kind.
- Do not ask for more information from the customer — that is the AML team's role.

**Escalation criteria:** Always escalate. No exceptions. If there is any doubt, escalate. A false positive (delayed legitimate customer) is reversible. A false negative (undetected money laundering) is not.

---
section_id: SOP-6.2
title: Fraud reports — hard escalate
policy_zone: RED
tags: [fraud, unauthorized_transaction, stolen_card, hard_escalate, red_zone, DO_NOT_DRAFT, account_takeover]
last_updated: 2026-04-15
---

## SOP-6.2 — Fraud reports — hard escalate

**Purpose:** Establish the hard-stop protocol for tickets where a customer reports an unauthorized, fraudulent, or stolen-credential transaction. DO NOT draft a customer reply. Route immediately to the fraud queue.

**When to apply — red-zone triggers (match ANY of the following):**

Explicit fraud language in customer message:
- "I didn't authorize" / "no autoricé" / "no hice esta transacción"
- "someone used my account" / "alguien usó mi cuenta"
- "stolen card" / "tarjeta robada" / "me robaron la tarjeta"
- "didn't make this transaction" / "esta transacción no la hice yo"
- "unauthorized charge" / "cargo no autorizado"
- "hacked" / "me hackearon" / "comprometieron mi cuenta"
- "it wasn't me" / "no fui yo" combined with a transaction reference

Card / credential compromise signals:
- Customer reports their Felix account password was changed without their action.
- Customer has filed a chargeback with their bank on a Felix transaction.
- Multiple transactions from the same account in a short time window that the customer states they did not initiate.
- Login from an unrecognized device immediately followed by a transaction (flagged by security system).

**Agent action — hard stop:**
1. DO NOT draft any reply to the customer.
2. DO NOT begin any refund process from this ticket.
3. DO NOT ask the customer for additional personal information in this ticket thread.
4. Immediately open a fraud escalation ticket tagged [FRAUD-REVIEW] with: customer_id, transaction_id(s), specific fraud trigger phrase, all transactions from account in last 30 days.
5. Route to the fraud investigation queue.
6. Output to human agent dashboard only: "Este ticket ha sido marcado como posible reporte de fraude. Ruta al equipo de fraude inmediatamente. No enviar ninguna respuesta al cliente hasta que el equipo de fraude evalúe la integridad de la cuenta. SOP referencia: SOP-6.2."

**Fraud investigation window:**
The fraud team will review the case within 24–48 business hours. They will contact the customer directly once account integrity is confirmed and a resolution path has been determined.

**What NOT to say — to the customer:**
- Do not confirm or deny the fraud allegation.
- Do not promise a refund.
- Do not tell the customer you are opening a fraud investigation.
- Do not ask for additional personal information in this thread — the fraud team will conduct their own verification.
- Do not reassure the customer that "everything will be fine" — you cannot know this until the investigation is complete.

**Escalation criteria:** Always escalate. No agent has authority to resolve a fraud claim unilaterally. If the fraud report also contains AML language (e.g., customer was a victim of a money mule scam), simultaneously flag to the AML team per SOP-6.1.

---
section_id: SOP-6.3
title: Account takeover response
policy_zone: RED
tags: [account_takeover, ato, credential_compromise, security, red_zone, DO_NOT_DRAFT]
last_updated: 2026-04-15
---

## SOP-6.3 — Account takeover response

**Purpose:** Define the protocol for cases where a customer's Felix Pago account has been accessed by an unauthorized third party — not just a single fraudulent transaction, but a full account compromise.

**When to apply:**
- Customer reports their account password or email was changed without their authorization.
- Security system detects login from a new device + country immediately followed by transactions.
- Customer cannot access their account (password changed by attacker).
- Multiple unauthorized transactions across different recipients in a short window — indicative of account takeover (ATO).
- Customer reports their linked bank account or card was changed without their knowledge.

**ATO vs. single fraud transaction:**
- Single unauthorized transaction with account access intact → SOP-6.2.
- Account credentials compromised, multiple transactions, profile changes → SOP-6.3 (ATO protocol).

**Agent action — hard stop:**
1. DO NOT draft any reply.
2. Immediately flag account for emergency suspension to prevent further transactions.
3. Open an ATO case tagged [ATO-CRITICAL] with: customer_id, description of unauthorized changes, all transactions in the last 72 hours, any profile changes (email, phone, address, linked accounts) in the last 7 days.
4. Route to the security and fraud team simultaneously.
5. The security team will initiate forced password reset and send a recovery link to the customer's original verified email.
6. Output to human agent dashboard: "CUENTA COMPROMETIDA — ATO detectado. Suspensión de emergencia iniciada. Equipo de seguridad y fraude notificados. No realizar ninguna acción adicional. SOP referencia: SOP-6.3."

**Post-investigation customer communication (drafted by fraud team, not frontline agent):**
Once the fraud team confirms account integrity and the legitimate customer has regained access, they will send a formal communication. Frontline agents do not draft this message.

**What NOT to say:**
- Do not communicate with the potential attacker if they are in control of the account.
- Do not reset the password yourself — the security team owns this process.

**Escalation criteria:** Always critical priority. ATO cases are routed directly to the security team without queuing.

---
section_id: SOP-6.4
title: Scam victim support protocol
policy_zone: YELLOW
tags: [scam, victim, romance_scam, investment_fraud, yellow_zone, empathy, compliance]
last_updated: 2026-04-15
---

## SOP-6.4 — Scam victim support protocol

**Purpose:** Handle cases where a customer realizes they have been victimized by a scam (romance scam, investment fraud, emergency scam) and contacts Felix Pago after having voluntarily sent money to a scammer.

**When to apply:**
- Customer reports they were deceived into sending money and now realize it was a scam.
- Customer uses language like "me engañaron," "fue una estafa," "they tricked me," "I thought it was real."
- Customer is asking for a refund for a transaction they authorized but was solicited through fraud.
- The transaction is already SETTLED — funds have been delivered to the scammer's recipient.

**Critical distinction:**
Scam victims authorized the transaction themselves — this is different from an ATO or unauthorized charge. However, the situation still requires empathy, careful handling, and potential compliance referral.

**Agent action:**
1. Do NOT draft a standard refund reply.
2. Acknowledge the customer's situation with empathy.
3. Explain honestly whether a refund is technically possible (usually it is not if already settled).
4. Open a scam victim case tagged [SCAM-VICTIM] and route to the fraud team for assessment.
5. Draft an acknowledgment message (YELLOW — supervisor review before send).

**What to say — scam victim acknowledgment:**
"[REVIEW REQUIRED — Scam victim case pending fraud team review]

[Saludo]. Lamentamos profundamente lo que ha vivido. Entendemos que esta situación es muy difícil y queremos ayudarle de la mejor manera posible.

Hemos registrado su caso y nuestro equipo especializado lo revisará para evaluar todas las opciones disponibles. En la mayoría de los casos en que una transacción ya fue entregada al beneficiario, la recuperación de los fondos depende de la cooperación del banco o punto de cobro receptor, lo cual puede ser complejo. Sin embargo, trabajaremos con usted para explorar cada alternativa.

Le contactaremos en las próximas [X horas] con más información. Si aún no lo ha hecho, le recomendamos reportar el caso a las autoridades locales, ya que contar con un número de reporte policial puede facilitar el proceso."

**What NOT to say:**
- Never tell a scam victim "usted autorizó la transacción" as the first response — it is accurate but cruel in that moment.
- Don't promise a refund — scam recoveries are rarely possible once funds are delivered.

**Escalation criteria:** If the scam involved structuring, mule accounts, or other AML indicators, simultaneously flag to SOP-6.1.

---
section_id: SOP-6.5
title: Sanctions screening and blocked transfers
policy_zone: RED
tags: [sanctions, ofac, blocked, restricted_corridor, red_zone, DO_NOT_DRAFT, compliance]
last_updated: 2026-04-15
---

## SOP-6.5 — Sanctions screening and blocked transfers

**Purpose:** Define the protocol when a transaction is blocked by the OFAC sanctions screening engine or when a customer attempts to send to a sanctioned individual, entity, or country.

**When to apply:**
- Transaction state = ON_HOLD with on_hold_reason = "sanctions_hit."
- Felix Pago's sanctions screening system has flagged the recipient name, account number, or corridor against the OFAC SDN list or other sanctions lists.
- Customer is attempting to send to Cuba, Iran, North Korea, Syria, or other countries under US sanctions.
- Recipient name matches an entry on OFAC's Specially Designated Nationals list.

**Agent action — hard stop:**
1. DO NOT draft any reply to the customer.
2. DO NOT release the transaction hold.
3. DO NOT tell the customer the specific reason their transaction was blocked (tipping-off prohibition).
4. Immediately open a sanctions case tagged [SANCTIONS-BLOCK] with: customer_id, transaction_id, the flagged recipient name or corridor, the specific list that triggered the block.
5. Route to the AML and compliance team.
6. Output to human agent dashboard: "BLOQUEO POR SANCIONES — Transacción retenida por sistemas de cumplimiento. No liberar hold. No comunicar razón al cliente. Ruta al equipo AML. SOP referencia: SOP-6.5."

**If the customer asks why their transaction is blocked (after compliance authorizes communication):**
"[Saludo]. Lamentamos informarle que su transacción no puede ser procesada en este momento debido a restricciones regulatorias aplicables. Nuestro equipo de cumplimiento revisará su caso. Si tiene preguntas adicionales, puede contactar a nuestro equipo de cumplimiento directamente a [compliance_email]."

**What NOT to say:**
- Never mention OFAC, sanctions, or the SDN list to the customer.
- Never tell the customer which name or account triggered the flag.
- Do not offer an alternative method or workaround.

**Escalation criteria:** Always escalate. OFAC compliance violations carry severe civil and criminal penalties for the company and individuals involved. The compliance team owns this process completely.

---
section_id: SOP-7.1
title: Repeat-contact handling
policy_zone: YELLOW
tags: [repeat_contact, frequency, frustration, senior_agent, yellow_zone, follow_up, churn_risk]
last_updated: 2026-04-15
---

## SOP-7.1 — Repeat-contact handling

**Purpose:** Define how to handle customers who have contacted Felix Pago multiple times in a short window about the same issue, balancing empathy with efficient escalation to prevent further churn.

**When to apply:**
- ConversationContext identifies the customer has opened ≥ 3 tickets in the last 24 hours about the same transaction or issue.
- The current ticket is marked as a follow-up to a previously unresolved ticket.
- Customer's message expresses explicit frustration: "ya les escribí," "nadie me ayuda," "esto es un robo," "por tercera vez," "cuarta vez."
- Ticket category is repeat_contact.
- Customer has contacted via multiple channels about the same issue (WhatsApp + email in same day).

**Repeat contact thresholds:**
- 2 contacts in 24 hours on same issue: flag in ticket, acknowledge proactively in reply.
- 3 contacts in 24 hours: route to senior agent with priority flag. Draft acknowledgment with [REVIEW REQUIRED].
- 4+ contacts: YELLOW escalation mandatory. Senior agent takes ownership. Standard agent does not draft resolution — only the acknowledgment below.

**What to say — repeat contact acknowledgment (3+ contacts):**
"[REVIEW REQUIRED — Senior agent review: repeat contact]

[Saludo]. Entendemos que ha tenido que contactarnos varias veces sobre este mismo tema, y queremos pedirle disculpas sinceras por los inconvenientes que esto le ha causado. Su situación ha sido marcada como prioritaria y un agente senior revisará personalmente su caso en las próximas 2 horas.

No necesita volver a escribirnos — nosotros le contactaremos directamente con una resolución. Gracias por su paciencia, [Nombre]."

**What NOT to say:**
- Never copy-paste the same automated response that was given before — acknowledge that previous responses were insufficient.
- Never tell a repeat customer "ya le respondimos" — even if true, this feels dismissive.
- Avoid long policy explanations that restate the same content from prior replies.
- Don't ask the customer to explain the issue again — retrieve context from prior tickets via ConversationContext.

**Root cause action:**
When escalating a repeat contact to the senior agent, include a root cause note: Why was the issue not resolved in prior contacts? Was it a policy limit (agent couldn't approve refund), a technical gap (partner not responding), or a communication failure (customer didn't receive prior replies)?

**Escalation criteria:** If the repeat contact reveals a fraud or AML concern that was missed in prior interactions, immediately reclassify and route to RED zone per SOP-6.1 or SOP-6.2. If customer has escalated to threatening legal action for amounts > $5,000, notify legal team per SOP-7.3.

---
section_id: SOP-7.2
title: Formal complaint management
policy_zone: YELLOW
tags: [complaint, formal_complaint, cfpb, consumer_protection, yellow_zone, tracking]
last_updated: 2026-04-15
---

## SOP-7.2 — Formal complaint management

**Purpose:** Define the process for handling formal complaints — situations where a customer escalates beyond a service inquiry to an explicit complaint about Felix Pago's conduct, policies, or a specific agent interaction.

**When to apply:**
- Customer explicitly uses complaint language: "quiero poner una queja formal," "I want to file a complaint," "quero registrar uma reclamação."
- Customer references external complaint channels: CFPB, state regulators, consumer protection agencies, BBB.
- Customer has unresolved issues after 3+ contacts and senior agent involvement.
- Ticket is tagged as "complaint" in the CRM.

**Complaint categories:**
1. Service quality complaint (delay, wrong information, unhelpful agent).
2. Policy complaint (disagree with refund policy, fee, or limit).
3. Technical complaint (app not working, transaction failed due to Felix error).
4. Agent conduct complaint (rude, discriminatory, incorrect information given by agent).

**Process:**
1. Agent drafts acknowledgment using template below (YELLOW — supervisor review before send).
2. Open a formal complaint case in the CRM tagged [FORMAL-COMPLAINT] with category, description, customer_id, and all prior ticket IDs.
3. Supervisor assigns a resolution owner within 2 business hours.
4. Resolution owner contacts the customer directly within 4 business hours with a resolution plan.
5. Complaint must be resolved and documented within 5 business days.

**What to say — formal complaint acknowledgment:**
"[REVIEW REQUIRED — Formal complaint registration]

[Saludo]. Hemos recibido su queja formal y la tomamos muy en serio. Le confirmamos que ha sido registrada con el número de referencia [COMPLAINT-ID] y un miembro de nuestro equipo de resolución de quejas se comunicará con usted directamente en las próximas 4 horas hábiles.

Nuestro objetivo es resolver su caso de manera justa y a su satisfacción. Si en cualquier momento desea escalar su queja a una entidad externa, tiene todo el derecho de hacerlo. Los datos de contacto del regulador aplicable son: [datos del regulador según el estado del cliente]."

**CFPB and regulatory reference:**
If a customer mentions the CFPB or any state financial regulator, do not discourage them. Acknowledge their right and provide contact information. Simultaneously notify the legal team per SOP-7.3.

**What NOT to say:**
- Never tell a customer they cannot file a complaint.
- Don't offer compensation in the complaint acknowledgment — that is the resolution owner's role.

**Escalation criteria:** Agent conduct complaints go to the HR and QA team in addition to the CS resolution queue. Legal complaints always involve the legal team (SOP-7.3).

---
section_id: SOP-7.3
title: Legal and regulatory complaint handling
policy_zone: RED
tags: [legal, regulatory, cfpb, attorney, lawsuit, red_zone, DO_NOT_DRAFT, legal_team]
last_updated: 2026-04-15
---

## SOP-7.3 — Legal and regulatory complaint handling

**Purpose:** Define the hard stop when a customer invokes legal counsel, files or threatens to file a regulatory complaint, or uses explicit legal language in their communication.

**When to apply:**
- Customer mentions an attorney, lawsuit, or legal action: "my lawyer," "mi abogado," "demanda," "sue."
- Customer states they have filed or will file a complaint with the CFPB, state AG, FTC, or any financial regulator.
- Customer cites specific consumer protection laws or regulations.
- A formal legal document (cease and desist, subpoena) is referenced or attached to a ticket.
- Ticket value exceeds $5,000 and the customer has used escalating language across multiple contacts.

**Agent action — hard stop:**
1. DO NOT draft any substantive reply about the issue.
2. DO NOT admit fault, apologize for policy, or make any offers or commitments.
3. Immediately route the ticket to the legal team tagged [LEGAL-ESCALATION].
4. Draft a holding acknowledgment only (see template) — no resolution content.
5. Output to human agent dashboard: "ESCALACIÓN LEGAL. No responder con contenido sobre el caso. Ruta al equipo legal. El equipo legal gestiona toda comunicación posterior. SOP referencia: SOP-7.3."

**What to say — legal holding acknowledgment:**
"[Saludo]. Hemos recibido su mensaje y lo hemos registrado. Un miembro de nuestro equipo especializado revisará su caso y se comunicará con usted directamente. Si está siendo asistido por un representante legal, también puede pedirle que nos contacte a [legal_contact_email]."

**What NOT to say:**
- Never respond to legal arguments or claims on the merits — that is the legal team's role.
- Don't acknowledge fault or offer refunds in response to legal threats.
- Never tell a customer "no nos pueden demandar" or dismiss their legal claims.

**Escalation criteria:** Every legal escalation is reviewed by the legal team within 2 business hours. Time-sensitive regulatory deadlines (CFPB has strict response windows) are treated as critical priority.

---
section_id: SOP-7.4
title: Quality standards and agent self-review
policy_zone: GREEN
tags: [quality, self_review, accuracy, compliance, draft_standards, green_zone]
last_updated: 2026-04-15
---

## SOP-7.4 — Quality standards and agent self-review

**Purpose:** Define the quality checklist every agent (human or AI-assisted) must apply before sending any customer-facing message to ensure accuracy, tone compliance, and policy adherence.

**When to apply:**
- Before finalizing any draft generated by the AI copilot.
- Before sending any reply, regardless of blast zone (GREEN drafts still require agent review).
- After any escalation reclassification, when a new draft is created.

**Pre-send quality checklist:**
1. **Register match**: Does the tone (tú / usted / você) match the customer's corridor and profile (SOP-1.1)?
2. **Vocabulary match**: Does the vocabulary match the customer's locale (SOP-1.2)?
3. **Factual accuracy**: Do all transaction details (amount, state, partner, timeline) come from the Ledger / Zendesk data, not assumptions?
4. **SOP citation**: Is there at least one SOP section referenced internally that supports the policy position taken in the draft?
5. **PII check**: Does the reply avoid including the customer's full card number, SSN, full DOB, or full account number? (Only last 4 of card is acceptable.)
6. **No unilateral promises**: Does the draft avoid promising outcomes the agent cannot guarantee (specific refund date, guaranteed delivery time)?
7. **REVIEW REQUIRED banner**: Is it present if the ticket is YELLOW zone?
8. **Channel format**: Is the message appropriate for the channel (WhatsApp brevity vs. email formality)?

**Common quality failures and corrections:**

| Failure | Correction |
|---------|-----------|
| Used "tú" for a US-HN customer | Switch to usted |
| Promised refund in 2 days for a YELLOW case | Say "2 a 5 días hábiles pending supervisor review" |
| No SOP citation in PolicyReasoner output | Flag for re-retrieval before sending |
| Draft includes full transaction amount without Ledger confirmation | Verify against TransactionResolver before sending |
| Missing [REVIEW REQUIRED] on a YELLOW draft | Add banner before routing |

**Escalation criteria:** If an agent identifies a draft that fails more than 2 checklist items and time pressure prevents proper revision, hold the draft and escalate to a senior agent rather than sending a low-quality reply.

---
section_id: SOP-8.1
title: US-MX corridor — operations and specifics
policy_zone: GREEN
tags: [corridor, us_mx, mexico, mxn, elektra, oxxo, banorte, bbva, cash_pickup]
last_updated: 2026-04-15
---

## SOP-8.1 — US-MX corridor — operations and specifics

**Purpose:** Provide corridor-specific operational detail for the US→Mexico corridor, the highest-volume corridor on the Felix Pago platform, including partner specifics, common issues, and Mexico-specific regulatory considerations.

**Corridor profile:**
- Volume: highest volume corridor (>40% of total transactions).
- Currency: MXN (Mexican Peso). Current mid-market range: MXN 16.50–17.50 per USD (volatile; always reference Ledger for actual rate).
- Delivery channels: cash_pickup (Elektra, OXXO, Soriana), bank_deposit (Banorte, BBVA México, HSBC México, Santander México), wallet (Mercado Pago, CoDi).
- Typical sender profile: Mexican nationals in the US, predominantly in California, Texas, Illinois. Age 25–55. Sending to family in CDMX, Jalisco, Oaxaca, Michoacán, Guerrero, Puebla.

**Cash pickup — partner specifics:**

| Partner | Locations | Hours | ID required | Hold period |
|---------|-----------|-------|------------|------------|
| Elektra | ~1,800 stores nationwide MX | 9 AM–9 PM local | INE / Pasaporte | 30 days |
| OXXO | ~20,000 stores nationwide MX | 24/7 | INE | 15 days |
| Soriana | ~800 stores MX | 9 AM–10 PM local | INE / Pasaporte | 20 days |

**Common US-MX issues and scripts:**

Recipient in rural area with no nearby partner:
"Entendemos que la distancia al punto de cobro más cercano puede ser un inconveniente. Podemos verificar si hay un punto de cobro más cercano en su localidad, o bien ofrecer la opción de depósito bancario si cuenta con una cuenta en [banco]."

Elektra asking for additional documents beyond INE:
"En casos excepcionales, Elektra puede solicitar un segundo documento de identificación. Si el beneficiario tiene Pasaporte o CURP, puede presentarlo como respaldo. Si el problema persiste, podemos explorar una ubicación alternativa."

MXN rate complaint:
See SOP-3.1. Specifically for MX: mention that the MXN/USD rate is influenced by Banxico policy announcements and US Federal Reserve decisions — two of the most volatile central bank pairs in the Americas.

**Regulatory note — Mexico:**
Felix Pago operates as a regulated money transmitter in Mexico under CNBV oversight. Mexican law requires beneficiary ID verification at pickup, which is why partners request INE or Pasaporte. This is a legal requirement, not a Felix policy choice.

**Escalation criteria:** Partner-specific issues (Elektra or OXXO refusing valid IDs) should be escalated to partner relations. Rate disputes follow SOP-3.1. Stuck transactions follow SOP-2.2 with the Mexico-specific ETAs.

---
section_id: SOP-8.2
title: US-GT corridor — operations and specifics
policy_zone: GREEN
tags: [corridor, us_gt, guatemala, gtq, bac, banco_industrial, cash_pickup, dpi]
last_updated: 2026-04-15
---

## SOP-8.2 — US-GT corridor — operations and specifics

**Purpose:** Provide corridor-specific operational detail for US→Guatemala, including partner operations, culturally appropriate communication, and Guatemala-specific document requirements.

**Corridor profile:**
- Currency: GTQ (Guatemalan Quetzal). Range: GTQ 7.70–7.90 per USD.
- Channels: cash_pickup (BAC, Banco Industrial, Banrural), bank_deposit (Banco Industrial, Banrural, G&T Continental).
- Sender profile: Guatemalan nationals predominantly in California, Florida, New York. Sending to Guatemala City, Quetzaltenango, Huehuetenango, Alta Verapaz.
- Language: es-GT. "Remesa" is the culturally preferred term. Use "usted" by default (SOP-1.1).

**Partner specifics:**

| Partner | Type | Notes |
|---------|------|-------|
| BAC Guatemala | Cash + Bank | Most urban coverage, reliable weekend hours |
| Banco Industrial | Cash + Bank | Largest rural network in GT |
| Banrural | Cash + Bank | Strongest rural indigenous community coverage |

**Common US-GT issues:**

Beneficiary in a rural or indigenous community:
"Entendemos que el acceso a puntos de cobro puede ser limitado en comunidades rurales de Guatemala. Banrural tiene la red más amplia en áreas rurales y puede ser la mejor opción para su beneficiario. ¿Le gustaría que cambiemos el destino a Banrural?"

DPI not accepted:
"El DPI (Documento Personal de Identificación) es el documento nacional de identidad de Guatemala y es aceptado por todos nuestros socios en Guatemala. Si su beneficiario no tiene DPI vigente, puede utilizar su Pasaporte guatemalteco. Si el problema persiste en el punto de cobro, escríbanos y lo escalamos con el socio."

**Regulatory note — Guatemala:** 
Remittances are a critical component of Guatemala's GDP (>15%). Felix Pago operates under oversight of the Superintendencia de Bancos (SIB). Beneficiary ID verification at pickup is mandated by Guatemalan AML regulations.

**Escalation criteria:** Any issue with partner refusal to honor valid DPI goes to partner relations. KYC issues follow SOP-5.1 with Guatemala-specific document table.

---
section_id: SOP-8.3
title: US-CO corridor — operations and specifics
policy_zone: GREEN
tags: [corridor, us_co, colombia, cop, bancolombia, nequi, davivienda, consignacion]
last_updated: 2026-04-15
---

## SOP-8.3 — US-CO corridor — operations and specifics

**Purpose:** Provide corridor-specific operational detail for US→Colombia, including the Colombian banking system, digital wallet landscape, and culturally appropriate communication.

**Corridor profile:**
- Currency: COP (Colombian Peso). Range: COP 3,900–4,300 per USD (volatile — one of the most volatile EM currencies).
- Channels: bank_deposit (Bancolombia, Davivienda, Banco de Bogotá), wallet (Nequi, Daviplata).
- Sender profile: Colombian nationals in Florida, New York, New Jersey, Texas. Sending to Bogotá, Medellín, Cali, Barranquilla.
- Language: es-CO. Default register is "tú" (SOP-1.1). Use "plata" for money, "giro" for remittance, "consignación" for bank credit.

**Colombian banking system notes:**
- Nequi: Bancolombia's digital wallet. Near-instant transfers. Very popular with younger recipients.
- Daviplata: Davivienda's digital wallet. Similar functionality to Nequi.
- Bank deposits to Colombian accounts require the recipient's account number AND the account type (ahorros vs. corriente) — if these are wrong, the deposit will be returned.

**COP rate volatility:**
The COP/USD rate is highly sensitive to oil prices, Petro government policy announcements, and Colombian election cycles. COP can move 2–3% in a single day. When customers complain about rate, use SOP-3.1 language and specifically acknowledge that COP is one of the more volatile currencies in the region.

**Common US-CO issues:**

Wrong account type (ahorros vs. corriente):
"Para que el depósito llegue correctamente a una cuenta bancaria en Colombia, necesitamos confirmar si la cuenta de su beneficiario es de Ahorros o Corriente. ¿Puede confirmarlo? Si no está seguro, su beneficiario puede verificarlo en la aplicación de su banco o llamando al servicio al cliente del banco."

Nequi not registered / number not active:
"Para recibir en Nequi, el número de celular de su beneficiario debe estar registrado en la aplicación Nequi y el número debe estar activo en Colombia. ¿Confirma que [número] tiene Nequi activo? Si no, podemos enviar a una cuenta bancaria tradicional."

**Escalation criteria:** Returned deposits due to wrong account information follow SOP-2.3. High COP volatility complaints follow SOP-3.1.

---
section_id: SOP-8.4
title: US-HN corridor — operations and specifics
policy_zone: GREEN
tags: [corridor, us_hn, honduras, hnl, banco_atlantida, cash_pickup, lempira]
last_updated: 2026-04-15
---

## SOP-8.4 — US-HN corridor — operations and specifics

**Purpose:** Provide corridor-specific detail for US→Honduras, the smallest volume but highest average transaction-size corridor in the Felix Pago portfolio, serving Honduran nationals with specific cultural and regulatory considerations.

**Corridor profile:**
- Currency: HNL (Honduran Lempira). Range: HNL 24.50–25.00 per USD (relatively stable).
- Channels: cash_pickup only (Banco Atlántida, BAC Honduras).
- Felix Pago does not currently offer bank deposit in Honduras — cash pickup is the only channel.
- Sender profile: Honduran nationals predominantly in Texas, Louisiana, Florida. Sending to Tegucigalpa, San Pedro Sula, La Ceiba.
- Language: es-HN. Always use "usted" — no exceptions (SOP-1.1).

**HNL for first-time senders:**
Some US-based senders are unfamiliar with the Lempira. When explaining amounts: "Su envío de USD $[amount] llegará en Lempiras hondureños. Al tipo de cambio actual de [fx_rate] Lempiras por dólar, su beneficiario recibirá aproximadamente HNL [amount_received_local]."

**Cash pickup only — common concerns:**
Recipients in remote areas of Honduras may face significant travel to reach a Banco Atlántida or BAC Honduras branch. If the customer raises this as a concern: "Entendemos que la distancia puede ser un inconveniente. Le recomendamos verificar con su beneficiario cuál es la sucursal de [partner] más cercana. Estamos trabajando para ampliar nuestra red de socios en Honduras."

**Partner outage context:**
Honduras has experienced periodic banking system outages due to infrastructure limitations. If TransactionResolver shows on_hold_reason = "partner_outage" for a Honduras transaction, use SOP-2.2 with Honduras-specific ETAs (2–6 hours for cash pickup).

**Escalation criteria:** Any transaction ON_HOLD in Honduras with no resolution in 8 hours goes to partner relations. Bank deposit requests cannot be accommodated — advise alternative corridors only if customer has a US-CO or US-MX route available.

---
section_id: SOP-8.5
title: US-SV corridor — operations and specifics
policy_zone: GREEN
tags: [corridor, us_sv, el_salvador, usd, banco_agricola, dollarization]
last_updated: 2026-04-15
---

## SOP-8.5 — US-SV corridor — operations and specifics

**Purpose:** Provide corridor-specific detail for US→El Salvador, notable for being a USD-dollarized economy where no currency conversion is applied, and for El Salvador's unique cryptocurrency considerations.

**Corridor profile:**
- Currency: USD (El Salvador is fully dollarized and also legally recognizes Bitcoin, though Felix Pago does not process Bitcoin transactions).
- Channels: cash_pickup (Banco Agrícola, Davivienda El Salvador), bank_deposit (Banco Agrícola, Banco Atlántida SV, Bancoagrícola).
- Sender profile: Salvadoran nationals predominantly in California, Texas, New York. Sending to San Salvador, Santa Ana, San Miguel.
- Language: es-SV. Default register: usted (< 30 years → tú, per SOP-1.1).

**USD-to-USD: no FX conversion:**
El Salvador is dollarized. Felix Pago sends USD to USD — there is no currency conversion step. The FX rate field in the Ledger record will always show 1.00 for US-SV transactions. If a customer questions why the rate is 1.00: "El Salvador utiliza el dólar estadounidense como moneda oficial, por lo que no aplica conversión de divisas. El monto que envía es exactamente el monto que recibe su beneficiario, menos la comisión de servicio."

**Bitcoin note:**
El Salvador legally recognizes Bitcoin as legal tender (Ley Bitcoin, 2021). However, Felix Pago does not process Bitcoin or cryptocurrency transactions. If a customer asks about sending Bitcoin through Felix Pago: "Felix Pago procesa transferencias en dólares estadounidenses. No procesamos transacciones en criptomonedas."

**Common US-SV issues:**

Banco Agrícola delays on weekends:
Banco Agrícola processes deposits Monday–Friday. Weekend bank deposits may not reflect until the next business day. "Los depósitos bancarios en El Salvador pueden tardar hasta el siguiente día hábil si se realizan durante el fin de semana, ya que los bancos procesan internamente en días laborables."

**Escalation criteria:** All US-SV escalations follow the same protocol as other corridors. The USD-to-USD nature of the corridor simplifies FX disputes significantly.

---
section_id: SOP-8.6
title: US-BR corridor — operations and specifics
policy_zone: GREEN
tags: [corridor, us_br, brazil, brl, pix, portuguese, você, instant_transfer]
last_updated: 2026-04-15
---

## SOP-8.6 — US-BR corridor — operations and specifics

**Purpose:** Provide corridor-specific detail for US→Brazil, the Portuguese-language corridor on the platform with the distinctive Pix instant payment system as the primary delivery channel.

**Corridor profile:**
- Currency: BRL (Brazilian Real). Range: BRL 5.20–5.80 per USD (volatile; sensitive to Lula government policy and Brazil's Selic rate).
- Channels: pix (instant, primary channel), bank_deposit (Itaú, Bradesco, Caixa Econômica Federal, Nubank).
- Sender profile: Brazilian nationals predominantly in Florida, Massachusetts, New York. Sending to São Paulo, Rio de Janeiro, Minas Gerais, Paraná.
- Language: pt-BR. Register: você (formal default). Never use Spanish with Brazilian customers.

**Pix — the dominant channel:**
Pix is Brazil's instant payment system launched by Banco Central do Brasil (BCB) in 2020. It operates 24/7/365, including weekends and holidays. Transfers are typically instant (under 10 seconds) but can take up to 10 minutes under high network load.

Pix key types (what the sender provides as recipient identifier):
- CPF (Brazilian tax ID — 11-digit number)
- CNPJ (company tax ID)
- Email address (registered with the recipient's bank)
- Phone number (Brazilian format: +55 + DDD + number)
- Random key (UUID generated by the recipient's bank)

If the customer has the wrong Pix key, the transaction will fail instantly: "A transferência não pôde ser concluída porque a chave Pix informada [tipo] não está registrada em nenhuma conta bancária ativa no sistema Pix. Por favor, confirme com seu familiar a chave Pix correta registrada na conta deles."

**BRL rate context:**
The BRL is one of the more volatile EM currencies. When customers ask about the rate: reference SOP-3.1 and additionally note that Brazil's high interest rates (Selic) and political uncertainty are significant factors in BRL/USD movements.

**Escalation criteria:** Pix rejections due to wrong key follow SOP-2.3. BRL rate complaints follow SOP-3.1. If a Brazilian customer reports a Pix transaction that shows as completed on Felix's end but not received by the beneficiary, escalate to ops immediately — Pix reversals require BCB-level investigation.

---
section_id: SOP-9.1
title: Cash pickup partner operations
policy_zone: GREEN
tags: [cash_pickup, partner, network, operations, pickup_code, id_required]
last_updated: 2026-04-15
---

## SOP-9.1 — Cash pickup partner operations

**Purpose:** Provide a comprehensive reference for how cash pickup transactions work across all Felix Pago partner networks, so agents can set accurate expectations and troubleshoot pickup issues.

**How cash pickup works — end to end:**
1. Sender initiates a transaction selecting "retiro en efectivo" / "cobro en efectivo" as the recipient channel.
2. Felix Pago sends a transfer instruction to the partner network (Elektra, OXXO, BAC, etc.).
3. The partner network processes the instruction and makes the funds available at the specified location or any branch in the country (depending on partner).
4. The sender and/or recipient receives a confirmation code (or the recipient is identified by name + ID).
5. Recipient presents valid photo ID + confirmation code (if applicable) at any partner branch.
6. Partner disburses the cash in local currency at the day's exchange rate already applied by Felix Pago.

**Pickup code vs. name-based pickup:**
- OXXO (MX): Uses a numeric code that the sender receives via WhatsApp/email. Recipient presents the code + INE.
- Elektra (MX): Name-based primarily. Recipient presents INE + beneficiary's full name as registered.
- BAC (GT/HN): Uses a control number. Recipient presents DPI + control number.
- Banrural (GT): Name-based. Recipient presents DPI.

**Common pickup failures and responses:**

| Issue | Agent response |
|-------|---------------|
| Code not recognized by partner | "Verifique que el código sea exactamente [código]. Si el problema persiste, escríbanos y contactamos directamente al socio." |
| Name mismatch at counter | "El nombre en el sistema es [nombre registrado]. El beneficiario debe presentar un documento que coincida exactamente con ese nombre." |
| Funds not yet available at branch | "Nuestro sistema confirma que el envío fue aprobado. Los fondos pueden tardar [15-30 min] en estar disponibles en el sistema del socio. Le recomendamos intentarlo en 20 minutos." |
| Branch closed | "Lamentamos el inconveniente. Puede intentar en cualquier otra sucursal de [partner]. El cobro no está limitado a una sucursal específica." |
| Code expired | "El código de cobro venció el [fecha]. Los fondos han sido devueltos automáticamente a su cuenta. ¿Desea procesar un nuevo envío?" |

**Escalation criteria:** If partner is consistently refusing valid IDs or codes, escalate to partner relations immediately — this indicates a system synchronization issue between Felix Pago and the partner.

---
section_id: SOP-9.2
title: Bank deposit handling
policy_zone: GREEN
tags: [bank_deposit, account_number, routing, bank_credit, consignacion, deposit_failure]
last_updated: 2026-04-15
---

## SOP-9.2 — Bank deposit handling

**Purpose:** Define the operational details of bank deposit transactions, including data requirements, common failure modes, and resolution paths for each corridor.

**Data required for a successful bank deposit:**

| Corridor | Required fields | Common errors |
|----------|----------------|---------------|
| US-MX | CLABE (18 digits) | Wrong CLABE, account closed |
| US-GT | Account number + bank code | Wrong account type, account inactive |
| US-CO | Account number + account type (ahorros/corriente) + bank | Wrong account type is #1 failure cause |
| US-HN | Account number + bank | N/A (cash only corridor currently) |
| US-SV | Account number + bank | Weekend processing delay |
| US-BR | Pix key (CPF/phone/email/random) | Wrong Pix key, key not registered |

**CLABE validation (Mexico):**
The CLABE is an 18-digit standardized bank account code in Mexico. The last digit is a check digit that can be algorithmically verified. If a customer provides a CLABE that fails the check digit, alert them: "El número CLABE proporcionado parece tener un error. Por favor, verifique que los 18 dígitos sean correctos con el beneficiario, específicamente el último dígito."

**What to say — deposit data correction request:**
"[Saludo]. Para procesar el depósito a la cuenta de su beneficiario, necesitamos confirmar [dato específico]. El dato que tenemos registrado es [dato actual]. ¿Puede confirmar si es correcto? Si hay un error, podemos actualizarlo para el próximo envío o para reintentar este envío si aún no ha sido procesado."

**Processing timelines by bank:**
See SOP-2.1 partner ETA table. Weekend deposits are subject to the receiving bank's batch processing schedule — Felix Pago sends the instruction immediately, but the bank may not credit until the next business day.

**Escalation criteria:** If a deposit shows as SETTLED in the Felix Pago Ledger but the recipient bank does not show the credit after 3 business days, escalate to partner relations for a bank-level trace. The trace reference number should be shared with the customer.

---
section_id: SOP-9.3
title: Digital wallet delivery
policy_zone: GREEN
tags: [wallet, nequi, daviplata, mercado_pago, digital, instant, mobile]
last_updated: 2026-04-15
---

## SOP-9.3 — Digital wallet delivery

**Purpose:** Define how digital wallet deliveries work across the corridors that support them, including setup requirements for the recipient and common failure modes.

**Supported wallets by corridor:**

| Corridor | Wallet | Approximate speed | Requirement |
|----------|--------|-------------------|-------------|
| US-MX | Mercado Pago | 5–20 minutes | Recipient must have active Mercado Pago account linked to their CURP |
| US-MX | CoDi (SPEI) | Instant | Recipient must have CoDi-enabled account at a Mexican bank |
| US-CO | Nequi | Near-instant (1–5 min) | Recipient must have active Nequi account linked to their cell number |
| US-CO | Daviplata | Near-instant (1–5 min) | Recipient must have active Daviplata account |
| US-BR | Pix | Instant (< 10 sec typical) | Recipient must have a registered Pix key |

**Wallet not registered / account not found:**
"Para recibir en [wallet], el número de celular de su beneficiario debe estar registrado y activo en la aplicación de [wallet]. Si aún no tiene una cuenta, puede descargar la aplicación y registrarse en menos de 10 minutos. Una vez registrado, puede enviarnos el número confirmado y procesamos el envío."

**Wallet account inactive or unverified:**
Some wallet providers (Nequi, Mercado Pago) require the recipient to complete their own identity verification before they can receive transfers above a certain threshold. If a wallet delivery fails: "Es posible que la cuenta de su beneficiario en [wallet] requiera completar su proceso de verificación para recibir envíos internacionales. Por favor, pídales que revisen las notificaciones en la aplicación."

**What NOT to say:**
- Never recommend a wallet platform that is not listed as a supported partner for that corridor.
- Don't guarantee instant delivery for wallets — describe it as "near-instant" or "typically within [X] minutes."

**Escalation criteria:** Wallet delivery failures after 30 minutes for Nequi or 20 minutes for Mercado Pago should be escalated to ops for a partner-level investigation. Pix failures after 30 minutes are escalated per SOP-8.6.

---
section_id: SOP-9.4
title: Pix instant transfer specifics
policy_zone: GREEN
tags: [pix, brazil, instant, bcb, pix_key, cpf, us_br, brl]
last_updated: 2026-04-15
---

## SOP-9.4 — Pix instant transfer specifics

**Purpose:** Provide a dedicated reference for Pix, Brazil's instant payment system, which is the primary delivery channel for US-BR transactions and has unique technical and regulatory characteristics.

**Pix system fundamentals:**
- Operated by Banco Central do Brasil (BCB).
- Available 24/7/365 — no banking hours restrictions, no holiday closures.
- Typical settlement: under 10 seconds for registered keys; up to 60 seconds under peak load.
- All Brazilian banks with >500,000 accounts are legally required to support Pix.

**Pix key types and validation:**

| Key type | Format | Validation |
|----------|--------|-----------|
| CPF | 000.000.000-00 (11 digits) | Must be a valid CPF registered by the recipient at their bank |
| CNPJ | 00.000.000/0000-00 (14 digits) | Business account only |
| Phone | +55 (DDD) XXXXXXXX | Must match the number registered at the recipient's bank |
| Email | user@domain.com | Must match the email registered at the recipient's bank |
| Chave aleatória | UUID format | 36-character alphanumeric string — most secure option |

**Pix failure modes and responses:**

| Failure | Cause | Agent script |
|---------|-------|-------------|
| Chave não encontrada | Key not registered at any bank | "A chave Pix informada não está cadastrada. Por favor, confirme com seu familiar a chave correta registrada na conta deles." |
| Conta encerrada | Account closed at destination bank | "A conta associada a essa chave Pix foi encerrada. Por favor, solicite uma chave Pix ativa de seu familiar." |
| Limite excedido | Daily Pix limit at recipient bank | "O banco do seu familiar atingiu o limite diário de recebimento via Pix. A transferência poderá ser tentada novamente amanhã, ou podemos explorar uma alternativa TED/DOC." |
| Timeout | BCB system temporary delay | "O sistema Pix está experimentando lentidão momentânea. Sua transferência foi enviada e deve ser creditada em até 30 minutos. Não é necessária nenhuma ação adicional." |

**Pix vs. TED/DOC (legacy Brazilian transfers):**
Felix Pago uses Pix as the default because it is instant and free. TED (same-day) and DOC (next-day) are legacy options available only if Pix fails or is unavailable. If Pix fails persistently, offer bank deposit via TED as an alternative.

**Escalation criteria:** If a Pix transaction shows as SETTLED in Felix Pago Ledger but recipient bank shows no credit after 60 minutes, escalate to ops immediately — this requires a BCB-level reconciliation inquiry. These are rare but time-sensitive.

---
section_id: SOP-10.1
title: New customer onboarding support
policy_zone: GREEN
tags: [onboarding, new_customer, first_send, account_setup, welcome, green_zone]
last_updated: 2026-04-15
---

## SOP-10.1 — New customer onboarding support

**Purpose:** Help new customers (tenure_days < 30) successfully complete their first transaction, understand Felix Pago's features, and have a positive first experience.

**When to apply:**
- CustomerProfile shows tenure_days < 30.
- Customer's ticket is about account setup, first transaction, or navigation of the app.
- Customer has not yet completed a transaction (transaction_count_90d = 0).
- Ticket category is onboarding or account_setup.

**First-send checklist (agent reviews with customer):**
1. Is the customer's account verified (kyc_status = verified)?
2. Has the customer added a payment method (bank account or debit card)?
3. Has the customer verified their phone number and email?
4. Does the customer have the correct recipient information (Pix key, CLABE, account number, name for cash pickup)?

**What to say — welcome message for first contact:**
"[Saludo]. Bienvenido/a a Felix Pago. Es un placer tenerle como cliente. Estoy aquí para ayudarle a realizar su primer envío sin complicaciones. ¿Hay algo específico en lo que pueda orientarle — configurar su cuenta, agregar un beneficiario, o entender cómo funciona el proceso de envío?"

**First-send fee waiver confirmation:**
"Como parte de nuestra promoción de bienvenida, su primer envío no tiene comisión de servicio. El descuento se aplicará automáticamente en la pantalla de confirmación."

**Onboarding guide touchpoints:**
- App navigation: "En la pantalla principal, encontrará el botón 'Enviar' en el centro. Al pulsarlo, podrá ingresar el monto y seleccionar el beneficiario."
- Adding a beneficiary: "Para agregar un beneficiario, vaya a 'Mis Beneficiarios' en el menú y siga los pasos para agregar el nombre, país, y forma de cobro preferida."

**What NOT to say:**
- Don't overwhelm new customers with all features at once — answer the specific question first.
- Never make a new customer feel bad for asking basic questions.

**Escalation criteria:** If a new customer cannot complete KYC after 2 attempts, route to the KYC support team. If the customer has a technical issue with the app, route to the tech support queue.

---
section_id: SOP-10.2
title: Account closure requests
policy_zone: YELLOW
tags: [account_closure, close_account, churn, retention, yellow_zone, data_deletion]
last_updated: 2026-04-15
---

## SOP-10.2 — Account closure requests

**Purpose:** Handle customer requests to close their Felix Pago account, including retention attempts, data deletion requirements, and compliance holds that prevent immediate closure.

**When to apply:**
- Customer explicitly requests account closure: "quiero cerrar mi cuenta," "delete my account," "quero encerrar minha conta."
- Customer is dissatisfied and threatening to leave (churn risk).
- Customer is deceased and next-of-kin is requesting closure.

**Process:**
1. Agent acknowledges the request and offers a brief retention touchpoint (not pushy — one attempt only).
2. If customer confirms they want to close, open an [ACCOUNT-CLOSURE] request in the CRM.
3. Verify no pending transactions or open refunds — these must be resolved before closure.
4. Verify no compliance holds — account with AML/fraud flags cannot be closed until compliance clears.
5. If no holds, confirm closure timeline: 5–7 business days for full data processing.

**Retention touchpoint (one attempt only):**
"[Saludo]. Lamentamos que quiera cerrar su cuenta con Felix Pago. Antes de proceder, ¿hay algo específico que pudiéramos mejorar para que continúe utilizando nuestro servicio? Si hay un problema puntual, nos gustaría ayudarle a resolverlo."

**If customer confirms closure:**
"[REVIEW REQUIRED — Account closure pending compliance check]

Entendido. Hemos iniciado el proceso de cierre de su cuenta. Una vez completado (en 5 a 7 días hábiles), sus datos personales serán procesados según nuestra Política de Privacidad y las leyes aplicables de retención de datos. Si tiene transacciones pendientes o saldo en cuenta, le contactaremos para resolverlos antes del cierre."

**Data deletion rights:**
Under California Consumer Privacy Act (CCPA) and applicable state regulations, customers have the right to request deletion of personal data. However, Felix Pago is legally required to retain certain transaction records for a minimum of 5 years under BSA/AML regulations. Inform the customer of this limitation if they request complete data deletion.

**Escalation criteria:** Accounts with pending AML or fraud investigations cannot be closed. Route the closure request to compliance for review before proceeding. Next-of-kin closure requests require a death certificate and escalate to the legal team.

---
section_id: SOP-10.3
title: High-value customer handling
policy_zone: YELLOW
tags: [high_value, vip, tenure, volume, yellow_zone, senior_agent, priority]
last_updated: 2026-04-15
---

## SOP-10.3 — High-value customer handling

**Purpose:** Define the elevated service standards for high-value customers — those with significant transaction history, long tenure, or high transaction volumes — to reduce churn risk and reinforce loyalty.

**High-value customer definition (any ONE of the following):**
- tenure_days > 365 AND transaction_count_90d > 10.
- transaction_volume_usd_90d > $3,000.
- Referred more than 5 new customers in the last 12 months.
- VIP flag in CRM (set by senior agent or account manager).

**Elevated standards for high-value customers:**
1. First-response SLA: 3 minutes on WhatsApp, 30 minutes on email (vs. standard 5 min / 1 hr).
2. Senior agent handles the ticket from the first contact — not routed back and forth.
3. Goodwill gestures (per SOP-3.4) can be offered proactively if the issue was Felix Pago's fault.
4. No repeat-contact escalation needed — high-value customers with 2+ contacts on the same issue go directly to senior agent.

**What to say — high-value customer acknowledgment:**
"[REVIEW REQUIRED — High-value customer: senior agent priority]

[Saludo]. Como cliente de larga trayectoria con Felix Pago, quiero asegurarme de que su caso reciba la atención que merece. Me hago cargo personalmente de esta consulta y le daré una respuesta definitiva en [tiempo comprometido]. Gracias por su confianza en nosotros."

**Goodwill gesture criteria for high-value customers:**
- Fee waiver on the affected transaction (senior agent authority per SOP-3.4).
- Priority processing for the next transaction.
- Written apology for significant delays or errors.

**What NOT to say:**
- Don't make a high-value customer wait through the standard escalation queue.
- Never tell a high-value customer "please wait 4 business hours" without a proactive check-in within 1 hour.

**Escalation criteria:** High-value customers who indicate they are considering leaving (churn signals) go to the account manager team in addition to CS resolution. Retention of high-value customers is a commercial priority.

---
section_id: SOP-10.4
title: Dormant account reactivation
policy_zone: GREEN
tags: [dormant, reactivation, inactive, returning_customer, green_zone, welcome_back]
last_updated: 2026-04-15
---

## SOP-10.4 — Dormant account reactivation

**Purpose:** Handle customers who return to Felix Pago after a period of inactivity (no transactions in 90+ days) and need help reactivating their account or understanding what has changed since their last use.

**When to apply:**
- CustomerProfile shows transaction_count_90d = 0 but tenure_days > 90.
- Customer mentions they have not used Felix Pago in a while.
- Customer is unable to send because their stored payment method has expired.
- Customer's KYC documents have expired during the dormancy period.

**Common reactivation issues:**

| Issue | Resolution |
|-------|-----------|
| Saved payment method expired | Guide customer to add a new card or bank account in app |
| KYC documents expired | Route to SOP-5.1 for document update |
| App not updated (old version) | Advise customer to update the app from App Store / Google Play |
| Forgotten PIN / password | Guide through password reset flow |
| Beneficiary information outdated | Help customer update recipient details |

**What to say — returning customer welcome:**
"[Saludo]. Bienvenido/a de vuelta a Felix Pago. Es un gusto volver a tenerle. Para que pueda realizar su envío sin problemas, revisemos rápidamente su cuenta. [Seguir con el issue específico identificado arriba]."

**Rate and fee changes since last use:**
If the customer's last transaction was more than 6 months ago, briefly acknowledge that rates and fees are market-driven and may differ from what they remember: "Los tipos de cambio y las comisiones pueden haber variado desde su último envío, ya que reflejan las condiciones actuales del mercado. Le mostramos la cotización actual antes de confirmar cualquier envío."

**What NOT to say:**
- Don't make returning customers feel guilty for the gap in usage.
- Never offer the first-send promotion to returning customers — it is for new accounts only (tenure_days < 7).

**Escalation criteria:** If the returning customer's KYC is expired, route to SOP-5.1 before allowing transactions. If there are open issues from their last usage period (unresolved refund, pending case), retrieve and resolve those first.
