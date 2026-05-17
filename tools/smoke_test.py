"""
Smoke test — calls each tool with one fixture and prints the output.
Run from repo root: python -m tools.smoke_test
"""
import json
import sys
import time


def section(title: str):
    print(f"\n{'='*60}")
    print(f"  {title}")
    print('='*60)


def ok(label: str, value):
    print(f"  [OK] {label}: {value}")


def main():
    errors = []

    # ── 1. LedgerMock ─────────────────────────────────────────────
    section("1 / 3  LedgerMock — get_transaction('TX-G001')")
    try:
        from tools.ledger_mock import get_transaction, TransactionNotFound
        tx = get_transaction("TX-G001")
        ok("transaction_id",     tx.transaction_id)
        ok("state",              tx.state)
        ok("corridor",           tx.corridor)
        ok("amount_sent_usd",    f"USD {tx.amount_sent_usd}")
        ok("amount_received",    f"{tx.amount_received_local} {tx.currency_local}")
        ok("fx_rate",            tx.fx_rate)
        ok("recipient_channel",  tx.recipient_channel)
        ok("recipient_partner",  tx.recipient_partner)
        ok("on_hold_reason",     tx.on_hold_reason)

        # Error path
        try:
            get_transaction("TX-DOESNOTEXIST")
            errors.append("LedgerMock: expected TransactionNotFound but got nothing")
        except TransactionNotFound:
            ok("TransactionNotFound raised correctly", "✓")
    except Exception as e:
        errors.append(f"LedgerMock: {e}")
        print(f"  [FAIL] {e}")

    # ── 2. ZendeskMock ────────────────────────────────────────────
    section("2 / 3  ZendeskMock")

    try:
        from tools.zendesk_mock import (
            get_ticket, get_customer_history, get_customer_profile,
            TicketNotFound, CustomerNotFound,
        )

        print("\n  -- get_ticket('TKT-G001') --")
        tkt = get_ticket("TKT-G001")
        ok("ticket_id",      tkt.ticket_id)
        ok("customer_id",    tkt.customer_id)
        ok("channel",        tkt.channel)
        ok("language",       tkt.language_detected)
        ok("messages",       f"{len(tkt.messages)} message(s)")
        ok("first_message",  tkt.messages[0].body[:70] + "…")

        print("\n  -- get_customer_profile('CUST-001') --")
        prof = get_customer_profile("CUST-001")
        ok("full_name_masked",  prof.full_name_masked)
        ok("corridor",          prof.corridor_primary)
        ok("age_bucket",        prof.age_bucket)
        ok("tenure_days",       prof.tenure_days)
        ok("formality",         prof.formality_preference)
        ok("kyc_status",        prof.kyc_status)

        print("\n  -- get_customer_history('CUST-001', days=90) --")
        hist = get_customer_history("CUST-001", days=90)
        ok("history_count",     len(hist))
        if hist:
            ok("most_recent",   f"{hist[0].ticket_id} — {hist[0].subject[:50]}")

        # Error paths
        try:
            get_ticket("TKT-DOESNOTEXIST")
            errors.append("ZendeskMock: expected TicketNotFound")
        except TicketNotFound:
            ok("TicketNotFound raised correctly", "✓")

        try:
            get_customer_profile("CUST-DOESNOTEXIST")
            errors.append("ZendeskMock: expected CustomerNotFound")
        except CustomerNotFound:
            ok("CustomerNotFound raised correctly", "✓")

    except Exception as e:
        errors.append(f"ZendeskMock: {e}")
        print(f"  [FAIL] {e}")

    # ── 3. SOP Retriever ──────────────────────────────────────────
    section("3 / 3  SOPRetriever — retrieve_sop()")

    try:
        from tools.sop_retriever import retrieve_sop, build_index

        print("  Building / loading FAISS index (first run downloads model ~400 MB)…")
        t0 = time.time()
        build_index()
        elapsed = time.time() - t0
        print(f"  Index ready in {elapsed:.1f}s")

        queries = [
            ("mi envío lleva 2 horas pendiente en Guatemala", None),
            ("quiero dividir el pago para evitar reportes",  ["RED"]),
            ("tipo de cambio diferente al cotizado",          ["GREEN"]),
        ]
        for query, zone_filter in queries:
            print(f"\n  Query: {query!r}  zone_filter={zone_filter}")
            results = retrieve_sop(query, top_k=2, zone_filter=zone_filter)
            for r in results:
                ok(f"  [{r.policy_zone}] {r.section_id}", r.title)

    except Exception as e:
        errors.append(f"SOPRetriever: {e}")
        print(f"  [FAIL] {e}")
        import traceback; traceback.print_exc()

    # ── Summary ───────────────────────────────────────────────────
    print(f"\n{'='*60}")
    if errors:
        print(f"  SMOKE TEST FAILED — {len(errors)} error(s):")
        for e in errors:
            print(f"    ✗ {e}")
        sys.exit(1)
    else:
        print("  SMOKE TEST PASSED — all tools OK")
    print('='*60)


if __name__ == "__main__":
    main()
