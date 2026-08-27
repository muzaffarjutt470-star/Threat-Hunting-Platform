from datetime import datetime, timezone

from app import db


class Host(db.Model):
    __tablename__ = "hosts"

    id = db.Column(db.Integer, primary_key=True)

    hostname = db.Column(
        db.String(255),
        nullable=False,
        unique=True
    )

    ip_address = db.Column(
        db.String(45),
        index=True
    )

    operating_system = db.Column(db.String(100))

    asset_type = db.Column(db.String(100))

    criticality = db.Column(
        db.String(20),
        nullable=False,
        default="medium"
    )

    risk_score = db.Column(
        db.Float,
        nullable=False,
        default=0.0
    )

    status = db.Column(
        db.String(30),
        nullable=False,
        default="active"
    )

    last_seen = db.Column(
        db.DateTime,
        default=lambda: datetime.now(timezone.utc)
    )

    created_at = db.Column(
        db.DateTime,
        nullable=False,
        default=lambda: datetime.now(timezone.utc)
    )

    def to_dict(self):
        return {
            "id": self.id,
            "hostname": self.hostname,
            "ip_address": self.ip_address,
            "operating_system": self.operating_system,
            "asset_type": self.asset_type,
            "criticality": self.criticality,
            "risk_score": self.risk_score,
            "status": self.status,
            "last_seen": self.last_seen.isoformat()
            if self.last_seen else None,
        }
