from datetime import datetime, timezone

from app import db


class Event(db.Model):
    __tablename__ = "events"

    id = db.Column(db.Integer, primary_key=True)

    timestamp = db.Column(
        db.DateTime,
        nullable=False,
        default=lambda: datetime.now(timezone.utc)
    )

    event_type = db.Column(db.String(100), nullable=False)
    source = db.Column(db.String(100), nullable=False)

    source_ip = db.Column(db.String(45))
    destination_ip = db.Column(db.String(45))

    source_port = db.Column(db.Integer)
    destination_port = db.Column(db.Integer)

    username = db.Column(db.String(255))
    hostname = db.Column(db.String(255))

    process_name = db.Column(db.String(255))
    command_line = db.Column(db.Text)

    message = db.Column(db.Text)

    severity = db.Column(
        db.String(20),
        nullable=False,
        default="low"
    )

    raw_data = db.Column(db.Text)

    created_at = db.Column(
        db.DateTime,
        nullable=False,
        default=lambda: datetime.now(timezone.utc)
    )

    def to_dict(self):
        return {
            "id": self.id,
            "timestamp": self.timestamp.isoformat()
            if self.timestamp else None,
            "event_type": self.event_type,
            "source": self.source,
            "source_ip": self.source_ip,
            "destination_ip": self.destination_ip,
            "source_port": self.source_port,
            "destination_port": self.destination_port,
            "username": self.username,
            "hostname": self.hostname,
            "process_name": self.process_name,
            "command_line": self.command_line,
            "message": self.message,
            "severity": self.severity,
        }
