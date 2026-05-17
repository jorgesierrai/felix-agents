import json
import os
from typing import Optional, List
from pydantic import BaseModel

_DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data")
_TICKETS_PATH   = os.path.join(_DATA_DIR, "tickets.json")
_HISTORY_PATH   = os.path.join(_DATA_DIR, "historical_tickets.json")
_CUSTOMERS_PATH = os.path.join(_DATA_DIR, "customers.json")


class TicketMessage(BaseModel):
    timestamp: str
    author_type: str  # "customer" | "agent"
    body: str


class Ticket(BaseModel):
    ticket_id: str
    customer_id: str
    transaction_id: Optional[str]
    subject: str
    status: str  # new | open | pending | solved
    channel: str  # whatsapp | email
    created_at: str
    messages: List[TicketMessage]
    intent_zendesk_classified: Optional[str]
    language_detected: str


class HistoricalTicket(BaseModel):
    ticket_id: str
    customer_id: str
    transaction_id: Optional[str]
    created_at: str
    subject: str
    resolution_note: str
    days_ago: int


class CustomerProfile(BaseModel):
    customer_id: str
    full_name_masked: str
    corridor_primary: str
    age_bucket: str  # 18-25 | 26-34 | 35-50 | 51-65 | 65+
    tenure_days: int
    transaction_count_90d: int
    transaction_volume_usd_90d: float
    kyc_status: str  # verified | pending | rejected
    preferred_language: str
    formality_preference: Optional[str]


class TicketNotFound(Exception):
    pass


class CustomerNotFound(Exception):
    pass


# ── In-process caches ────────────────────────────────────────────────────────

_TICKETS: dict = {}
_HISTORY: List[dict] = []
_CUSTOMERS: dict = {}


def _load_all():
    global _TICKETS, _HISTORY, _CUSTOMERS
    if not _TICKETS:
        with open(_TICKETS_PATH, "r", encoding="utf-8") as f:
            _TICKETS = {r["ticket_id"]: r for r in json.load(f)}
    if not _HISTORY:
        with open(_HISTORY_PATH, "r", encoding="utf-8") as f:
            _HISTORY = json.load(f)
    if not _CUSTOMERS:
        with open(_CUSTOMERS_PATH, "r", encoding="utf-8") as f:
            _CUSTOMERS = {r["customer_id"]: r for r in json.load(f)}


def get_ticket(ticket_id: str) -> Ticket:
    _load_all()
    record = _TICKETS.get(ticket_id)
    if record is None:
        raise TicketNotFound(f"Ticket {ticket_id!r} not found.")
    return Ticket(**record)


def get_customer_history(customer_id: str, days: int = 90) -> List[HistoricalTicket]:
    _load_all()
    return [
        HistoricalTicket(**r)
        for r in _HISTORY
        if r["customer_id"] == customer_id and r["days_ago"] <= days
    ]


def get_customer_profile(customer_id: str) -> CustomerProfile:
    _load_all()
    record = _CUSTOMERS.get(customer_id)
    if record is None:
        raise CustomerNotFound(f"Customer {customer_id!r} not found.")
    return CustomerProfile(**record)
