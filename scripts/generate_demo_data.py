import sys
from pathlib import Path

# Add project root to Python import path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from datetime import datetime, timedelta, timezone
import json
import random

from app import create_app, db
from app.models import Event


app = create_app()


EVENTS = [
    {
        "event_type": "authentication_failure",
        "source": "linux_auth",
        "source_ip": "192.168.100.25",
        "destination_ip": "192.168.100.10",
        "source_port": 51234,
        "destination_port": 22,
        "username": "admin",
        "hostname": "web-server-01",
        "message": "Failed SSH authentication attempt",
        "severity": "medium",
    },
    {
        "event_type": "port_scan",
        "source": "network_sensor",
        "source_ip": "192.168.100.50",
        "destination_ip": "192.168.100.10",
        "source_port": 43821,
        "destination_port": 445,
        "username": None,
        "hostname": "web-server-01",
        "message": "Multiple connection attempts detected",
        "severity": "high",
    },
    {
        "event_type": "suspicious_process",
        "source": "endpoint_monitor",
        "source_ip": "192.168.100.20",
        "destination_ip": None,
        "source_port": None,
        "destination_port": None,
        "username": "user",
        "hostname": "workstation-01",
        "process_name": "powershell.exe",
        "command_line": "powershell.exe -enc <encoded_command>",
        "message": "Encoded PowerShell command detected",
        "severity": "high",
    },
    {
        "event_type": "web_attack",
        "source": "web_server",
        "source_ip": "10.10.10.25",
        "destination_ip": "192.168.100.15",
        "source_port": 49821,
        "destination_port": 443,
        "username": None,
        "hostname": "web-server-02",
        "message": "Possible SQL injection pattern detected",
        "severity": "high",
    },
    {
        "event_type": "privilege_change",
        "source": "linux_audit",
        "source_ip": "192.168.100.30",
        "destination_ip": None,
        "source_port": None,
        "destination_port": None,
        "username": "developer",
        "hostname": "app-server-01",
        "message": "User privileges changed",
        "severity": "medium",
    },
]


def generate_events(count=50):
    with app.app_context():
        for _ in range(count):
            template = random.choice(EVENTS)

            event_time = datetime.now(timezone.utc) - timedelta(
                minutes=random.randint(0, 1440)
            )

            event = Event(
                timestamp=event_time,
                event_type=template["event_type"],
                source=template["source"],
                source_ip=template.get("source_ip"),
                destination_ip=template.get("destination_ip"),
                source_port=template.get("source_port"),
                destination_port=template.get("destination_port"),
                username=template.get("username"),
                hostname=template.get("hostname"),
                process_name=template.get("process_name"),
                command_line=template.get("command_line"),
                message=template.get("message"),
                severity=template.get("severity", "low"),
                raw_data=json.dumps(template),
            )

            db.session.add(event)

        db.session.commit()

        print(f"[+] Generated {count} security events.")


if __name__ == "__main__":
    generate_events()
