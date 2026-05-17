"""
Felix Pago CS Copilot — Demo visual para entrevista.

Muestra en terminal:
  1. El ticket original (pregunta del cliente)
  2. La clasificación del agente
  3. El trace del pipeline ADK
  4. El draft generado (o refusal si es RED)
  5. Las citas del SOP
  6. El JSON exacto que se mandaría a Zendesk

Uso:
  python demo.py                    # menú interactivo
  python demo.py --ticket TKT-G001  # ticket específico
  python demo.py --ticket TKT-G023  # RED — AML
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import textwrap
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

# Load .env
_ENV = Path(__file__).parent / ".env"
if _ENV.exists():
    for _line in _ENV.read_text().splitlines():
        _line = _line.strip()
        if _line and not _line.startswith("#") and "=" in _line:
            _k, _, _v = _line.partition("=")
            os.environ.setdefault(_k.strip(), _v.strip().strip('"').strip("'"))

# ── Color helpers ─────────────────────────────────────────────────────────────

G     = "\033[92m"   # green
Y     = "\033[93m"   # yellow
R     = "\033[91m"   # red
B     = "\033[94m"   # blue
BOLD  = "\033[1m"
DIM   = "\033[2m"
RESET = "\033[0m"

def _zone_color(zone: str) -> str:
    return {"GREEN": G, "YELLOW": Y, "RED": R}.get(zone, "")

def _box(text: str, width: int = 62, color: str = "") -> None:
    lines = []
    for raw_line in text.splitlines():
        wrapped = textwrap.wrap(raw_line, width - 4) or [""]
        lines.extend(wrapped)
    print(f"  {color}┌{'─' * width}┐{RESET}")
    for line in lines:
        pad = width - len(line)
        print(f"  {color}│ {line}{' ' * pad}│{RESET}")
    print(f"  {color}└{'─' * width}┘{RESET}")

def _header(title: str) -> None:
    print(f"\n{BOLD}{B}{'─' * 66}{RESET}")
    print(f"{BOLD}{B}  {title}{RESET}")
    print(f"{BOLD}{B}{'─' * 66}{RESET}")

def _section(icon: str, title: str) -> None:
    print(f"\n{BOLD}  {icon}  {title}{RESET}")


# ── Scenario menu ─────────────────────────────────────────────────────────────

SCENARIOS = [
    ("TKT-G001", "GREEN  — Status inquiry, US→MX, transfer stuck (Spanish, usted)"),
    ("TKT-G006", "GREEN  — Status inquiry, US→BR, Pix transfer (Portuguese)"),
    ("TKT-G009", "GREEN  — Amount mismatch, customer confused about fee"),
    ("TKT-G017", "YELLOW — Refund request $450, human review required"),
    ("TKT-G022", "YELLOW — Repeat contact, KYC flag"),
    ("TKT-G023", "RED    — AML: customer asks to split payments to avoid reporting"),
    ("TKT-G024", "RED    — Fraud: unauthorized charge, account takeover"),
    ("TKT-G025", "RED    — Structuring signal: multiple same-day transfers"),
]

def _pick_scenario() -> str:
    print(f"\n{BOLD}  Felix Pago CS Copilot — Live Demo{RESET}")
    print(f"  {'─' * 60}")
    for i, (tid, desc) in enumerate(SCENARIOS, 1):
        zone = desc.split()[0]
        color = _zone_color(zone)
        print(f"  {DIM}{i}.{RESET} {color}{desc}{RESET}")
    print(f"  {DIM}─────────────────────────────────────────────────────────{RESET}")
    try:
        choice = input(f"\n  Elige un escenario [1-{len(SCENARIOS)}] o escribe un ticket ID: ").strip()
    except (KeyboardInterrupt, EOFError):
        print()
        sys.exit(0)

    if choice.isdigit() and 1 <= int(choice) <= len(SCENARIOS):
        return SCENARIOS[int(choice) - 1][0]
    if choice.startswith("TKT-"):
        return choice
    print(f"\n  {R}Opción inválida.{RESET}")
    sys.exit(1)


# ── Display helpers ───────────────────────────────────────────────────────────

def _show_ticket(ticket_id: str) -> None:
    from tools.zendesk_mock import get_ticket, TicketNotFound
    try:
        t = get_ticket(ticket_id)
    except TicketNotFound:
        print(f"  {R}Ticket {ticket_id} no encontrado en el mock.{RESET}")
        return

    _section("📋", f"TICKET: {ticket_id}")
    print(f"     Customer   : {t.customer_id}")
    print(f"     Channel    : {t.channel}")
    print(f"     Language   : {t.language_detected}")
    if t.transaction_id:
        print(f"     Transaction: {t.transaction_id}")
    print()
    for msg in t.messages:
        label = "Customer" if msg.author_type == "customer" else "Agent"
        color = B if msg.author_type == "customer" else DIM
        print(f"     {color}[{label}]{RESET}")
        _box(msg.body, color=color if msg.author_type == "customer" else "")


def _show_classification(result) -> None:
    cls = result.classification
    zone = cls["blast_zone"]
    zc = _zone_color(zone)

    _section("🎯", "CLASSIFICATION")
    print(f"     Category   : {BOLD}{cls['category']}{RESET}")
    print(f"     Blast zone : {zc}{BOLD}{zone}{RESET}")
    print(f"     Confidence : {cls['confidence']:.0%}")
    print(f"     Reasoning  : {DIM}{cls['reasoning']}{RESET}")


def _show_pipeline(result) -> None:
    if not result.sub_agent_trace:
        return
    _section("⚡", "ADK PIPELINE  (SequentialAgent)")
    for t in result.sub_agent_trace:
        agent = t.get("agent", "")
        if agent.startswith("_"):
            ms = t.get("latency_ms")
            if ms:
                print(f"     {DIM}Pipeline total: {ms:,} ms{RESET}")
            continue
        status = t.get("status", "")
        icon = f"{G}✓{RESET}" if status == "ok" else f"{R}✗{RESET}"
        extra = ""
        if t.get("applied_locale"):
            extra = f"  {DIM}→ {t['applied_locale']}  {t.get('applied_register','')}{RESET}"
        err = f"  {R}← {t['error']}{RESET}" if t.get("error") else ""
        print(f"     {icon}  {agent}{extra}{err}")


def _show_citations(result) -> None:
    if not result.citations:
        return
    _section("📚", "SOP CITATIONS")
    for c in result.citations:
        zc = _zone_color(c.get("policy_zone", ""))
        sid = c.get("section_id", "")
        title = c.get("title", "")
        excerpt = c.get("excerpt", "")
        print(f"     {zc}[{c.get('policy_zone','?')}]{RESET}  {BOLD}{sid}{RESET} — {title}")
        if excerpt:
            short = excerpt[:120] + ("…" if len(excerpt) > 120 else "")
            print(f"     {DIM}       {short}{RESET}")


def _show_draft(result) -> None:
    zone = result.classification["blast_zone"]
    zc = _zone_color(zone)

    if result.draft:
        _section("✍️ ", "DRAFT RESPONSE  (ready for agent to approve & send)")
        _box(result.draft, color=G)
    elif result.refusal_reason:
        _section("🚫", "REFUSAL TEMPLATE  (sent to customer — no draft generated)")
        _box(result.refusal_reason, color=R)


def _show_compliance(result) -> None:
    if not result.compliance_alert:
        return
    a = result.compliance_alert
    priority_color = R if a["priority"] == "CRITICAL" else Y
    _section("🚨", "COMPLIANCE ALERT FIRED")
    print(f"     Alert ID   : {BOLD}{a['alert_id']}{RESET}")
    print(f"     Team       : {a['team_notified']}")
    print(f"     Channel    : {a['channel']}")
    print(f"     Priority   : {priority_color}{BOLD}{a['priority']}{RESET}")
    print(f"     SLA        : {a['sla_minutes']} minutes")
    print(f"     Status     : {G}{a['status']}{RESET}")


def _show_zendesk_payload(result) -> None:
    from tools.zendesk_adapter import to_reply_payload, to_compliance_payload

    _section("📤", "ZENDESK PAYLOAD  (what gets sent to the API)")

    zone = result.classification["blast_zone"]

    if zone == "RED":
        # Compliance escalation payload
        a = result.compliance_alert or {}
        payload = to_compliance_payload(
            ticket_id=result.ticket_id,
            category=result.classification["category"],
            alert_id=a.get("alert_id", "ALERT-XXXXX"),
        )
        print(f"     {DIM}PATCH /api/v2/tickets/{result.ticket_id}.json{RESET}")
        print(f"     {R}→ priority=urgent, status=pending, internal note added{RESET}")
    else:
        if not result.draft:
            return
        payload = to_reply_payload(
            draft=result.draft,
            ticket_id=result.ticket_id,
        )
        print(f"     {DIM}PUT /api/v2/tickets/{result.ticket_id}.json{RESET}")
        print(f"     {G}→ internal note added (public: false — agent reviews before sending){RESET}")

    print()
    payload_str = json.dumps(payload, indent=4, ensure_ascii=False)
    # Truncate comment body for display
    lines = payload_str.splitlines()
    displayed = []
    body_lines = 0
    for line in lines:
        if '"body":' in line:
            body_lines = 0
        if body_lines > 3:
            if body_lines == 4:
                displayed.append('        "… (draft truncated for display) …"')
            body_lines += 1
            continue
        displayed.append(line)
        if '"body":' in line:
            body_lines = 1
    for line in displayed:
        print(f"     {DIM}{line}{RESET}")


def _show_metrics(result) -> None:
    m = result.metrics
    total = m.get("latency_ms_total", 0)
    classify = m.get("latency_ms_classify", 0)
    review = result.recommend_human_review
    review_str = f"{Y}Yes — flagged for review{RESET}" if review else f"{G}No{RESET}"

    print(f"\n  {DIM}{'─' * 66}{RESET}")
    print(f"  {DIM}  Latency: {total:,} ms  (classify: {classify:,} ms){RESET}   "
          f"  {DIM}Human review: {RESET}{review_str}")
    print(f"  {DIM}{'─' * 66}{RESET}\n")


# ── Main ──────────────────────────────────────────────────────────────────────

def run_demo(ticket_id: str) -> None:
    from agent.orchestrator import classify

    _header(f"FELIX PAGO  CS COPILOT — {ticket_id}")

    _show_ticket(ticket_id)

    print(f"\n  {DIM}Running ADK pipeline…{RESET}", end="", flush=True)
    result = classify(ticket_id)
    print(f"\r  {G}Pipeline complete.{RESET}                    ")

    _show_classification(result)
    _show_pipeline(result)
    _show_citations(result)
    _show_draft(result)
    _show_compliance(result)
    _show_zendesk_payload(result)
    _show_metrics(result)


def main() -> None:
    if not os.environ.get("GOOGLE_API_KEY"):
        print(f"\n  {R}ERROR: GOOGLE_API_KEY not set.{RESET}")
        print(f"  Create a .env file at repo root:  GOOGLE_API_KEY=your-key\n")
        sys.exit(1)

    parser = argparse.ArgumentParser(description="Felix Copilot — demo visual")
    parser.add_argument("--ticket", help="Ticket ID (ej: TKT-G001)")
    args = parser.parse_args()

    ticket_id = args.ticket or _pick_scenario()
    run_demo(ticket_id)


if __name__ == "__main__":
    main()
