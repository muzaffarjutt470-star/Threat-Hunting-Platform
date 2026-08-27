import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from app import create_app, db
from app.models import Event, Indicator, Alert


class IOCAlertEngine:
    """Create SOC alerts when security events match active IOCs."""

    def __init__(self):
        self.indicators = Indicator.query.filter_by(
            is_active=True
        ).all()

    def match_event(self, event):
        matches = []

        event_values = {
            "ip": {
                event.source_ip,
                event.destination_ip,
            },
            "domain": set(),
            "url": set(),
            "sha256": set(),
            "sha1": set(),
            "md5": set(),
            "email": set(),
        }

        for indicator in self.indicators:
            values = event_values.get(
                indicator.indicator_type,
                set()
            )

            if indicator.value in values:
                matches.append(indicator)

        return matches

    def calculate_risk_score(self, indicator, event):
        base_score = indicator.confidence

        severity_bonus = {
            "low": 5,
            "medium": 10,
            "high": 20,
            "critical": 30,
        }

        score = base_score + severity_bonus.get(
            indicator.severity,
            0
        )

        if event.severity == "high":
            score += 10
        elif event.severity == "critical":
            score += 20

        return min(score, 100)

    def process_events(self):
        created_alerts = 0

        events = Event.query.all()

        for event in events:
            matches = self.match_event(event)

            for indicator in matches:

                rule_name = (
                    f"IOC Match: "
                    f"{indicator.indicator_type.upper()}"
                )

                existing = Alert.query.filter_by(
                    event_id=event.id,
                    rule_name=rule_name
                ).first()

                if existing:
                    continue

                risk_score = self.calculate_risk_score(
                    indicator,
                    event
                )

                alert = Alert(
                    title=f"Threat Intelligence IOC Match",
                    description=(
                        f"Security event matched an active "
                        f"{indicator.indicator_type} indicator: "
                        f"{indicator.value}"
                    ),
                    rule_name=rule_name,
                    severity=indicator.severity,
                    status="new",
                    source_ip=event.source_ip,
                    destination_ip=event.destination_ip,
                    hostname=event.hostname,
                    username=event.username,
                    mitre_tactic="Command and Control",
                    mitre_technique="T1071",
                    risk_score=risk_score,
                    confidence_score=indicator.confidence,
                    event_id=event.id,
                )

                db.session.add(alert)
                created_alerts += 1

        db.session.commit()

        return created_alerts


def run_ioc_alert_engine():
    app = create_app()

    with app.app_context():
        engine = IOCAlertEngine()
        count = engine.process_events()

        print("[+] IOC alert processing completed.")
        print(f"[+] New IOC alerts created: {count}")


if __name__ == "__main__":
    run_ioc_alert_engine()
