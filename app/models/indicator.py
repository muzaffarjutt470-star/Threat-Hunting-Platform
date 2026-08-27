from datetime import datetime, timezone

from app import db


class Indicator(db.Model):
    __tablename__ = "indicators"

    id = db.Column(db.Integer, primary_key=True)

    indicator_type = db.Column(
        db.String(50),
        nullable=False
    )

    value = db.Column(
        db.String(500),
        nullable=False,
        index=True
    )

    source = db.Column(db.String(255))

    confidence = db.Column(
        db.Float,
        nullable=False,
        default=0.0
    )

    severity = db.Column(
        db.String(20),
        nullable=False,
        default="medium"
    )

    threat_type = db.Column(db.String(100))

    first_seen = db.Column(
        db.DateTime,
        default=lambda: datetime.now(timezone.utc)
    )

    last_seen = db.Column(
        db.DateTime,
        default=lambda: datetime.now(timezone.utc)
    )

    description = db.Column(db.Text)

    is_active = db.Column(
        db.Boolean,
        nullable=False,
        default=True
    )

    def to_dict(self):
        return {
            "id": self.id,
            "indicator_type": self.indicator_type,
            "value": self.value,
            "source": self.source,
            "confidence": self.confidence,
            "severity": self.severity,
            "threat_type": self.threat_type,
            "first_seen": self.first_seen.isoformat()
            if self.first_seen else None,
            "last_seen": self.last_seen.isoformat()
            if self.last_seen else None,
            "description": self.description,
            "is_active": self.is_active,
        }
