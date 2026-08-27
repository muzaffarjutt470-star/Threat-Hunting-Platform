import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from app import create_app
from app.models import Event, Indicator


class IOCMatcher:
    """Match stored indicators against security events."""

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
            values = event_values.get(indicator.indicator_type, set())

            if indicator.value in values:
                matches.append(indicator)

        return matches


def run_ioc_hunt():
    app = create_app()

    with app.app_context():
        matcher = IOCMatcher()
        events = Event.query.all()

        total_matches = 0

        for event in events:
            matches = matcher.match_event(event)

            if matches:
                total_matches += len(matches)

                for indicator in matches:
                    print(
                        f"[IOC MATCH] "
                        f"Event={event.id} "
                        f"Type={indicator.indicator_type} "
                        f"Value={indicator.value} "
                        f"Severity={indicator.severity}"
                    )

        print(f"[+] IOC hunting completed.")
        print(f"[+] Total IOC matches: {total_matches}")


if __name__ == "__main__":
    run_ioc_hunt()
