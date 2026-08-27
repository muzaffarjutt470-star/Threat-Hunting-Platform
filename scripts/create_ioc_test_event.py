import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from datetime import datetime, timezone

from app import create_app, db
from app.models import Event


app = create_app()


def create_test_event():
    with app.app_context():
        event = Event(
            timestamp=datetime.now(timezone.utc),
            event_type="network_connection",
            source="ioc_test_sensor",
            source_ip="203.0.113.50",
            destination_ip="192.168.100.10",
            source_port=49152,
            destination_port=443,
            hostname="test-workstation",
            message="Controlled IOC matching test event",
            severity="high",
        )

        db.session.add(event)
        db.session.commit()

        print(f"[+] IOC test event created: Event ID {event.id}")


if __name__ == "__main__":
    create_test_event()
