from datetime import datetime, timezone

from app import db


class Incident(db.Model):
    __tablename__ = "incidents"

    id = db.Column(db.Integer, primary_key=True)

    title = db.Column(
        db.String(255),
        nullable=False
    )

    description = db.Column(db.Text)

    severity = db.Column(
        db.String(20),
        nullable=False,
        default="medium"
    )

    status = db.Column(
        db.String(30),
        nullable=False,
        default="open"
    )

    priority = db.Column(
        db.String(20),
        nullable=False,
        default="medium"
    )

    assigned_to = db.Column(db.String(255))

    attack_tactic = db.Column(db.String(100))

    attack_technique = db.Column(db.String(100))

    risk_score = db.Column(
        db.Float,
        nullable=False,
        default=0.0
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

    resolved_at = db.Column(db.DateTime)

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "severity": self.severity,
            "status": self.status,
            "priority": self.priority,
            "assigned_to": self.assigned_to,
            "attack_tactic": self.attack_tactic,
            "attack_technique": self.attack_technique,
            "risk_score": self.risk_score,
            "created_at": self.created_at.isoformat()
            if self.created_at else None,
            "updated_at": self.updated_at.isoformat()
            if self.updated_at else None,
            "resolved_at": self.resolved_at.isoformat()
            if self.resolved_at else None,
        }
