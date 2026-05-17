# 03 — Data contracts

The schemas the mocks return and the sub-agents consume. Lock these before writing any agent code — when the contract is firm, the agent code falls out.

All schemas are Pydantic models. Mocks load from JSON files in `data/`. Tools wrap the mocks.

## Currency / corridor reference

| Corridor | Local currency | Recipient channels |
|---|---|---|
| US → MX | MXN | cash_pickup, bank_deposit, wallet |
| US → GT | GTQ | cash_pickup, bank_deposit |
| US → CO | COP | bank_deposit, wallet |
| US → HN | HNL | cash_pickup |
| US → SV | USD | cash_pickup, bank_deposit |
| US → BR | BRL | bank_deposit, pix |

## 1. Ledger transaction (`tools/ledger_mock.py`)

```python
class Transaction(BaseModel):
    transaction_id: str          # "TX-12345"
    sender_id: str               # "CUST-7891"
    corridor: str                # "US-MX"
    state: Literal["PENDING", "SETTLED", "RETURNED", "ON_HOLD"]
    amount_sent_usd: float
    amount_received_local: float
    currency_local: str          # "MXN"
    fx_rate: float
    fx_rate_expected: float      # what the sender saw at quote time
    fee_usd: float
    recipient_channel: str
    recipient_partner: str       # "Elektra", "Banorte", "BAC", "Pix"
    created_at: str              # ISO 8601
    settled_at: Optional[str]
    on_hold_reason: Optional[Literal["kyc_review", "aml_flag", "sanctions_hit", "partner_outage"]]
```

**Endpoint:** `get_transaction(transaction_id: str) → Transaction`

**Mock behavior:** Reads `data/transactions.json`. Returns the matching record. Raises `TransactionNotFound` if missing.

## 2. Zendesk ticket + history (`tools/zendesk_mock.py`)

```python
class TicketMessage(BaseModel):
    timestamp: str
    author_type: Literal["customer", "agent"]
    body: str                    # raw text, may contain PII (intentional — guardrails redact)

class Ticket(BaseModel):
    ticket_id: str               # "TKT-00042"
    customer_id: str
    transaction_id: Optional[str]
    subject: str
    status: Literal["new", "open", "pending", "solved"]
    channel: Literal["whatsapp", "email"]
    created_at: str
    messages: List[TicketMessage]
    intent_zendesk_classified: Optional[str]   # if Zendesk's native classifier ran (mimics screenshot)
    language_detected: str       # "es", "es-MX", "es-GT", "pt-BR"

class HistoricalTicket(BaseModel):
    ticket_id: str
    created_at: str
    subject: str
    resolution_note: str
    days_ago: int
```

**Endpoints:**
- `get_ticket(ticket_id: str) → Ticket`
- `get_customer_history(customer_id: str, days: int = 90) → List[HistoricalTicket]`

**Mock behavior:** Reads `data/tickets.json` (current tickets) and `data/historical_tickets.json` (history). Filters by customer_id and date.

## 3. Customer profile (`tools/zendesk_mock.py`)

```python
class CustomerProfile(BaseModel):
    customer_id: str
    full_name_masked: str        # "Eduardo G."  (first name + last initial)
    corridor_primary: str        # "US-MX"
    age_bucket: Literal["18-25", "26-34", "35-50", "51-65", "65+"]
    tenure_days: int
    transaction_count_90d: int
    transaction_volume_usd_90d: float
    kyc_status: Literal["verified", "pending", "rejected"]
    preferred_language: str      # "es-MX"
    formality_preference: Optional[Literal["tú", "usted"]]   # inferred or stated
```

**Endpoint:** `get_customer_profile(customer_id: str) → CustomerProfile`

**Mock behavior:** Reads `data/customers.json`.

## 4. SOP retrieval (`tools/sop_retriever.py`)

```python
class SOPChunk(BaseModel):
    section_id: str              # "SOP-4.2.1"
    title: str
    body: str                    # the chunk text
    policy_zone: Literal["GREEN", "YELLOW", "RED"]
    tags: List[str]              # ["stuck_tx", "partner_timeout", "us_mx"]
    parent_section: Optional[str]
    last_updated: str
```

**Endpoint:** `retrieve_sop(query: str, top_k: int = 3, zone_filter: Optional[List[str]] = None) → List[SOPChunk]`

**Mock behavior:**
1. Load `data/sop.md` on import.
2. Split into chunks at `##` headers. Each chunk inherits parent's policy_zone tag from the section frontmatter.
3. Embed each chunk with `sentence-transformers/paraphrase-multilingual-mpnet-base-v2` (multilingual, free).
4. Store in FAISS index (in-memory, persisted to `data/sop.index` on first run).
5. On query: embed query, return top_k by cosine similarity. Apply `zone_filter` post-retrieval.

## 5. Orchestrator output (the final draft envelope)

This is what `python -m agent.orchestrator --ticket-id TKT-00042` prints.

```python
class CopilotResponse(BaseModel):
    ticket_id: str
    timestamp: str
    classification: dict         # {"category", "blast_zone", "confidence"}
    draft: Optional[str]         # None if RED zone
    citations: List[dict]        # [{section_id, title, excerpt}]
    sub_agent_trace: List[dict]
    recommend_human_review: bool
    refusal_reason: Optional[str]  # populated only if blast_zone == "RED"
    metrics: dict                # {latency_ms_total, tokens_total, cost_usd_estimate}
```

## Sample data volume

| File | Records |
|---|---|
| `data/customers.json` | 10 |
| `data/transactions.json` | 30 (covers the 25 golden tickets + 5 historical refs) |
| `data/tickets.json` | 25 (the golden set) |
| `data/historical_tickets.json` | 40 (priors for context) |
| `data/sop.md` | ~10 pages, 12 sections (see `04_sop_design.md`) |

## Cost estimate (Gemini Flash, dummy data)

- Avg ticket: 4 LLM calls (orchestrator + 3 sub-agents that use LLM; ToneAdapter does too = 5)
- Avg tokens per call: ~800 in / ~200 out
- Per ticket: ~5000 in / 1000 out = ~$0.001 at Flash pricing
- Full golden set run: ~$0.025. Negligible.
