import json
import os
from typing import Optional
from pydantic import BaseModel

DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "transactions.json")


class Transaction(BaseModel):
    transaction_id: str
    sender_id: str
    corridor: str
    state: str  # PENDING | SETTLED | RETURNED | ON_HOLD
    amount_sent_usd: float
    amount_received_local: float
    currency_local: str
    fx_rate: float
    fx_rate_expected: float
    fee_usd: float
    recipient_channel: str
    recipient_partner: str
    created_at: str
    settled_at: Optional[str]
    on_hold_reason: Optional[str]


class TransactionNotFound(Exception):
    pass


def _load_transactions() -> dict:
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        records = json.load(f)
    return {r["transaction_id"]: r for r in records}


_CACHE: dict = {}


def get_transaction(transaction_id: str) -> Transaction:
    global _CACHE
    if not _CACHE:
        _CACHE = _load_transactions()
    record = _CACHE.get(transaction_id)
    if record is None:
        raise TransactionNotFound(f"Transaction {transaction_id!r} not found in ledger.")
    return Transaction(**record)
