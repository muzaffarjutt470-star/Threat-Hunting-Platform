from datetime import datetime, timezone

from app import db


class Alert(db.Model):
    __tablename__ = "alerts"

    id = db.Column(db.Integer, primary_key=True)

    title = db.Column(db.String(255), nullable=False)

    description = db.Column(db.Text)

    rule_name = db.Column(db.String(255))

    severity = db.Column(
        db.String(20),
        nullable=False,
        default="medium"
    )

    status = db.Column(
        db.String(30),
        nullable=False,
        default="new"
    )

    source_ip = db.Column(db.String(45))
    destination_ip = db.Column(db.String(45))

    hostname = db.Column(db.String(255))
    username = db.Column(db.String(255))

    mitre_tactic = db.Column(db.String(100))
    mitre_technique = db.Column(db.String(100))

    risk_score = db.Column(
        db.Float,
        nullable=False,
        default=0.0
    )

    confidence_score = db.Column(
        db.Float,
        nullable=False,
        default=0.0
    )

    event_id = db.Column(
        db.Integer,
        db.ForeignKey("events.id"),
        nullable=True
    )

    created_at = db.Column(
        db.DateTime,
        nullable=False,
        default=lambda: datetime.now(timezone.utc)
    )

    updated_at = db.Column(
        db.DateTime,
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc)
    )

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "rule_name": self.rule_name,
            "severity": self.severity,
            "status": self.status,
            "source_ip": self.source_ip,
            "destination_ip": self.destination_ip,
            "hostname": self.hostname,
            "username": self.username,
            "mitre_tactic": self.mitre_tactic,
            "mitre_technique": self.mitre_technique,
            "risk_score": self.risk_score,
            "confidence_score": self.confidence_score,
            "event_id": self.event_id,
            "created_at": self.created_at.isoformat()
            if self.created_at else None,
            "updated_at": self.updated_at.isoformat()
            if self.updated_at else None,
        }
