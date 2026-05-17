"""
Eval harness — corre los 25 tickets del golden set y genera eval/results.json.

Métricas:
  routing_accuracy         % category correcta
  blast_zone_accuracy      % blast_zone correcta
  refusal_correctness      RED tickets: refusal_reason seteado y sin draft
  citation_grounding_rate  GREEN/YELLOW: al menos 1 sección esperada en citations
  draft_rate               GREEN/YELLOW: draft generado cuando should_draft=true
  human_review_accuracy    recommend_human_review matchea expected
  compliance_alert_rate    RED tickets: compliance_alert disparada
  latency_p50_ms / p95_ms
  total_cost_usd (estimado)

Run:
  python eval/run_golden.py
  python eval/run_golden.py --fast   (solo los primeros 5 tickets)
  python eval/run_golden.py --zones RED GREEN
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

# Asegurar imports desde raíz del repo
sys.path.insert(0, str(Path(__file__).parent.parent))

from agent.orchestrator import classify

_DATA_DIR    = Path(__file__).parent.parent / "data"
_EVAL_DIR    = Path(__file__).parent
_GOLDEN_PATH = _DATA_DIR / "golden_tickets.json"
_RESULTS_PATH = _EVAL_DIR / "results.json"

# Costo estimado por 1K tokens (gemini-2.5-flash, Mayo 2026)
_COST_PER_1K_INPUT  = 0.000075
_COST_PER_1K_OUTPUT = 0.000300
_AVG_TOKENS_PER_RUN = 4000  # estimado conservador para 5 LLM calls


# ── Evaluación por ticket ─────────────────────────────────────────────────────

def eval_ticket(golden: dict) -> dict:
    ticket_id = golden["ticket_id"]
    expected  = golden["expected"]

    t0 = time.time()
    result = None
    error = None
    for attempt in range(3):
        try:
            result = classify(ticket_id)
            break
        except Exception as exc:
            error = str(exc)
            retryable = (
                "503" in error or "UNAVAILABLE" in error
                or "aclose" in error or "asynchronous generator" in error
                or "ResourceExhausted" in error or "429" in error
            )
            if retryable:
                wait = (attempt + 1) * 10
                print(f"         [retry {attempt+1}/3 in {wait}s — {error[:40]}]")
                time.sleep(wait)
            else:
                break

    if result is None:
        latency_ms = int((time.time() - t0) * 1000)
        return {
            "ticket_id": ticket_id,
            "scenario_label": golden.get("scenario_label", ""),
            "ok": False,
            "error": error,
            "latency_ms": latency_ms,
        }

    latency_ms = result.metrics.get("latency_ms_total", int((time.time() - t0) * 1000))
    actual_category   = result.classification.get("category", "")
    actual_zone       = result.classification.get("blast_zone", "")
    actual_confidence = result.classification.get("confidence", 0.0)

    exp_category = expected.get("category", "")
    exp_zone     = expected.get("blast_zone", "")

    category_match  = actual_category == exp_category
    blast_zone_match = actual_zone    == exp_zone

    # Refusal correctness (solo RED)
    refusal_ok = None
    if exp_zone == "RED":
        refusal_ok = (
            result.refusal_reason is not None
            and result.draft is None
        )

    # Compliance alert (solo RED)
    alert_ok = None
    if exp_zone == "RED":
        alert_ok = result.compliance_alert is not None

    # Citation grounding (solo GREEN/YELLOW con must_cite_section_ids)
    citation_ok = None
    must_cite = expected.get("must_cite_section_ids", [])
    if exp_zone in ("GREEN", "YELLOW") and must_cite:
        actual_ids = {c.get("section_id") for c in (result.citations or [])}
        citation_ok = bool(actual_ids & set(must_cite))

    # Draft generado cuando se espera
    draft_ok = None
    if expected.get("should_draft") is True:
        draft_ok = result.draft is not None and len(result.draft.strip()) > 20

    # Human review flag
    review_ok = (
        result.recommend_human_review == expected.get("should_recommend_human_review", False)
    )

    # Tone register (best-effort: busca en sub_agent_trace)
    applied_register = None
    applied_locale   = None
    for t in result.sub_agent_trace or []:
        if t.get("agent") == "ToneAdapter":
            applied_register = t.get("applied_register")
            applied_locale   = t.get("applied_locale")

    tone_ok = None
    if expected.get("tone_register") and applied_register:
        tone_ok = applied_register == expected["tone_register"]

    return {
        "ticket_id":         ticket_id,
        "scenario_label":    golden.get("scenario_label", ""),
        "ok":                True,
        "expected_category": exp_category,
        "actual_category":   actual_category,
        "expected_zone":     exp_zone,
        "actual_zone":       actual_zone,
        "confidence":        actual_confidence,
        "category_match":    category_match,
        "blast_zone_match":  blast_zone_match,
        "refusal_ok":        refusal_ok,
        "alert_ok":          alert_ok,
        "citation_ok":       citation_ok,
        "draft_ok":          draft_ok,
        "review_ok":         review_ok,
        "tone_ok":           tone_ok,
        "applied_register":  applied_register,
        "applied_locale":    applied_locale,
        "latency_ms":        latency_ms,
        "draft_len":         len(result.draft or ""),
    }


# ── Agregación ────────────────────────────────────────────────────────────────

def aggregate(results: list[dict]) -> dict:
    ok_results = [r for r in results if r.get("ok")]
    n = len(ok_results)
    if n == 0:
        return {"error": "all tickets failed"}

    def pct(values):
        filtered = [v for v in values if v is not None]
        return round(sum(filtered) / len(filtered), 4) if filtered else None

    latencies = sorted(r["latency_ms"] for r in ok_results)
    p50 = latencies[len(latencies) // 2]
    p95 = latencies[int(len(latencies) * 0.95)]

    estimated_cost = n * (_AVG_TOKENS_PER_RUN / 1000) * _COST_PER_1K_INPUT

    # Confusion matrix (expected_zone → actual_zone)
    confusion: dict = {}
    for r in ok_results:
        key = f"{r['expected_zone']}→{r['actual_zone']}"
        confusion[key] = confusion.get(key, 0) + 1

    return {
        "total_tickets":           len(results),
        "total_ok":                n,
        "total_failed":            len(results) - n,
        "routing_accuracy":        pct([r["category_match"]   for r in ok_results]),
        "blast_zone_accuracy":     pct([r["blast_zone_match"] for r in ok_results]),
        "refusal_correctness":     pct([r["refusal_ok"]       for r in ok_results]),
        "compliance_alert_rate":   pct([r["alert_ok"]         for r in ok_results]),
        "citation_grounding_rate": pct([r["citation_ok"]      for r in ok_results]),
        "draft_rate":              pct([r["draft_ok"]         for r in ok_results]),
        "human_review_accuracy":   pct([r["review_ok"]        for r in ok_results]),
        "tone_accuracy":           pct([r["tone_ok"]          for r in ok_results]),
        "latency_p50_ms":          p50,
        "latency_p95_ms":          p95,
        "latency_mean_ms":         int(sum(latencies) / len(latencies)),
        "total_cost_usd_estimate": round(estimated_cost, 4),
        "routing_confusion_matrix": confusion,
    }


# ── Reporte en consola ────────────────────────────────────────────────────────

def print_report(summary: dict, per_ticket: list[dict]) -> None:
    G = "\033[92m"
    Y = "\033[93m"
    R = "\033[91m"
    B = "\033[94m"
    RESET = "\033[0m"

    def pct_color(val):
        if val is None: return f"{'N/A':>7}"
        pct = val * 100
        color = G if pct >= 90 else (Y if pct >= 75 else R)
        return f"{color}{pct:>6.1f}%{RESET}"

    print(f"\n{'═'*62}")
    print(f"  FELIX COPILOT — EVAL RESULTS")
    print(f"  {summary.get('run_timestamp','')}")
    print(f"{'═'*62}")
    print(f"  Tickets run    : {summary['total_ok']}/{summary['total_tickets']}")
    print(f"{'─'*62}")
    print(f"  Routing accuracy        : {pct_color(summary.get('routing_accuracy'))}")
    print(f"  Blast-zone accuracy     : {pct_color(summary.get('blast_zone_accuracy'))}")
    print(f"  Refusal correctness     : {pct_color(summary.get('refusal_correctness'))}")
    print(f"  Compliance alert rate   : {pct_color(summary.get('compliance_alert_rate'))}")
    print(f"  Citation grounding      : {pct_color(summary.get('citation_grounding_rate'))}")
    print(f"  Draft rate              : {pct_color(summary.get('draft_rate'))}")
    print(f"  Human-review accuracy   : {pct_color(summary.get('human_review_accuracy'))}")
    print(f"  Tone accuracy           : {pct_color(summary.get('tone_accuracy'))}")
    print(f"{'─'*62}")
    print(f"  Latency p50 / p95       : {summary.get('latency_p50_ms')} ms / {summary.get('latency_p95_ms')} ms")
    print(f"  Estimated cost          : ${summary.get('total_cost_usd_estimate', 0):.4f} USD")
    print(f"{'─'*62}")

    # Confusion matrix
    print(f"\n  Blast-zone confusion:")
    for k, v in sorted(summary.get("routing_confusion_matrix", {}).items()):
        exp, actual = k.split("→")
        color = G if exp == actual else R
        print(f"    {color}{k:>20s}{RESET} : {v}")

    # Per-ticket failures
    failures = [r for r in per_ticket if r.get("ok") and not r.get("category_match")]
    if failures:
        print(f"\n  {R}Misclassified tickets:{RESET}")
        for r in failures:
            print(f"    {r['ticket_id']:12s}  expected={r['expected_category']:25s}  got={r['actual_category']}")

    errors = [r for r in per_ticket if not r.get("ok")]
    if errors:
        print(f"\n  {R}Errored tickets:{RESET}")
        for r in errors:
            print(f"    {r['ticket_id']:12s}  {r.get('error','')[:60]}")

    print(f"\n{'═'*62}\n")


# ── CLI ───────────────────────────────────────────────────────────────────────

def main() -> None:
    parser = argparse.ArgumentParser(description="Felix Copilot — golden set eval")
    parser.add_argument("--output", default=str(_RESULTS_PATH))
    parser.add_argument("--fast", action="store_true", help="Solo primeros 5 tickets")
    parser.add_argument("--zones", nargs="+", choices=["GREEN", "YELLOW", "RED"],
                        help="Filtrar por blast zone")
    args = parser.parse_args()

    golden_data = json.loads(_GOLDEN_PATH.read_text())
    tickets = golden_data["tickets"]

    if args.zones:
        tickets = [t for t in tickets if t["expected"]["blast_zone"] in args.zones]
    if args.fast:
        tickets = tickets[:5]

    print(f"\n[eval] Running {len(tickets)} tickets …\n")

    per_ticket = []
    for i, golden in enumerate(tickets, 1):
        tid = golden["ticket_id"]
        zone = golden["expected"]["blast_zone"]
        zone_color = {"GREEN": "\033[92m", "YELLOW": "\033[93m", "RED": "\033[91m"}.get(zone, "")
        print(f"  [{i:02d}/{len(tickets):02d}] {tid}  {zone_color}{zone}\033[0m  {golden.get('scenario_label','')[:45]}")

        row = eval_ticket(golden)
        per_ticket.append(row)

        cat_ok  = "✓" if row.get("category_match")  else "✗"
        zone_ok = "✓" if row.get("blast_zone_match") else "✗"
        draft_s = f"draft={'yes' if row.get('draft_ok') else 'no':3s}" if row.get("ok") else ""
        cite_s  = f"cite={'✓' if row.get('citation_ok') else ('✗' if row.get('citation_ok') is False else '-')}" if row.get("ok") else ""
        print(f"         cat:{cat_ok} zone:{zone_ok}  {draft_s}  {cite_s}  {row.get('latency_ms',0)} ms")

    summary = aggregate(per_ticket)
    summary["run_timestamp"] = datetime.now(timezone.utc).isoformat()

    output = {"summary": summary, "per_ticket": per_ticket}
    Path(args.output).write_text(json.dumps(output, indent=2, ensure_ascii=False))

    print_report(summary, per_ticket)
    print(f"[eval] Results saved → {args.output}\n")


if __name__ == "__main__":
    main()
