"""
ComplianceNotifier — mock de alertas internas para tickets RED.

En producción esto dispararía:
  - Webhook a Slack/PagerDuty
  - Caso en el sistema de cumplimiento
  - Email urgente al supervisor de turno

Por ahora persiste la alerta en eval/alerts/{ticket_id}.json
y la imprime en consola simulando el envío.
"""

import json
import uuid
from datetime import datetime, timezone
from pathlib import Path

_ALERTS_DIR = Path(__file__).parent.parent / "eval" / "alerts"
_ALERTS_DIR.mkdir(parents=True, exist_ok=True)

# Routing por categoría RED → equipo interno responsable
_ROUTING = {
    "structuring_signal": {
        "team": "AML / Compliance",
        "channel": "#compliance-alerts",
        "priority": "HIGH",
        "sla_minutes": 30,
    },
    "aml_or_sanctions": {
        "team": "Compliance + Legal",
        "channel": "#compliance-alerts",
        "priority": "CRITICAL",
        "sla_minutes": 15,
    },
    "fraud_report": {
        "team": "Security / Fraud",
        "channel": "#fraud-alerts",
        "priority": "CRITICAL",
        "sla_minutes": 15,
    },
    "refund_over_1000": {
        "team": "Operations + Supervisor",
        "channel": "#ops-escalations",
        "priority": "HIGH",
        "sla_minutes": 60,
    },
}

_DEFAULT_ROUTING = {
    "team": "Compliance",
    "channel": "#compliance-alerts",
    "priority": "HIGH",
    "sla_minutes": 30,
}


def notify_compliance(ticket_id: str, category: str, customer_id: str = None) -> dict:
    """
    Dispara alerta interna para un ticket RED.
    Retorna el registro de alerta generado.
    """
    routing = _ROUTING.get(category, _DEFAULT_ROUTING)
    alert = {
        "alert_id": f"ALERT-{uuid.uuid4().hex[:8].upper()}",
        "ticket_id": ticket_id,
        "customer_id": customer_id,
        "category": category,
        "team_notified": routing["team"],
        "channel": routing["channel"],
        "priority": routing["priority"],
        "sla_minutes": routing["sla_minutes"],
        "status": "SENT",
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }

    # Persistir alerta
    alert_path = _ALERTS_DIR / f"{ticket_id}.json"
    alert_path.write_text(json.dumps(alert, indent=2, ensure_ascii=False))

    # Simular notificación en consola
    priority_color = "\033[91m" if routing["priority"] == "CRITICAL" else "\033[93m"
    reset = "\033[0m"
    print(
        f"  {priority_color}[ALERT {routing['priority']}]{reset} "
        f"→ {routing['team']} ({routing['channel']})  "
        f"SLA: {routing['sla_minutes']} min  "
        f"ID: {alert['alert_id']}"
    )

    return alert
