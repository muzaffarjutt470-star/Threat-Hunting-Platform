import sys
from pathlib import Path

# Add project root to Python import path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from app import create_app, db
from app.models import Event, Alert
from detection.rules.default_rules import DETECTION_RULES


class DetectionEngine:
    """Rule-based security event detection engine."""

    def __init__(self):
        self.rules = DETECTION_RULES

    def detect_event(self, event):
        """Return detection rules matching the supplied event."""
        return [
            rule
            for rule in self.rules
            if event.event_type == rule["event_type"]
        ]

    def process_events(self):
        """Process stored events and create alerts for matching rules."""
        created_alerts = 0

        events = Event.query.all()

        for event in events:
            matches = self.detect_event(event)

            for rule in matches:
                existing_alert = Alert.query.filter_by(
                    event_id=event.id,
                    rule_name=rule["name"]
                ).first()

                if existing_alert:
                    continue

                alert = Alert(
                    title=rule["name"],
                    description=event.message,
                    rule_name=rule["name"],
                    severity=rule["severity"],
                    status="new",
                    source_ip=event.source_ip,
                    destination_ip=event.destination_ip,
                    hostname=event.hostname,
                    username=event.username,
                    mitre_tactic=rule["mitre_tactic"],
                    mitre_technique=rule["mitre_technique"],
                    risk_score=rule["risk_score"],
                    confidence_score=rule["confidence_score"],
                    event_id=event.id,
                )

                db.session.add(alert)
                created_alerts += 1

        db.session.commit()

        return created_alerts


def run_detection():
    """Run the detection engine."""
    engine = DetectionEngine()
    return engine.process_events()


if __name__ == "__main__":
    app = create_app()

    with app.app_context():
        count = run_detection()

        print("[+] Detection completed.")
        print(f"[+] New alerts created: {count}")
