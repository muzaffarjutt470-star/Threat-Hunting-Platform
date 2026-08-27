import json
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from app import create_app, db
from app.models import Indicator


IOC_FILE = PROJECT_ROOT / "data" / "sample_iocs" / "demo_iocs.json"


def load_iocs():
    with open(IOC_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def import_iocs():
    app = create_app()

    with app.app_context():
        indicators = load_iocs()
        imported = 0

        for item in indicators:
            existing = Indicator.query.filter_by(
                indicator_type=item["indicator_type"],
                value=item["value"]
            ).first()

            if existing:
                continue

            indicator = Indicator(
                indicator_type=item["indicator_type"],
                value=item["value"],
                source=item.get("source"),
                confidence=item.get("confidence", 0),
                severity=item.get("severity", "medium"),
                threat_type=item.get("threat_type"),
                description=item.get("description"),
            )

            db.session.add(indicator)
            imported += 1

        db.session.commit()

        print(f"[+] IOC import completed.")
        print(f"[+] New indicators imported: {imported}")


if __name__ == "__main__":
    import_iocs()
