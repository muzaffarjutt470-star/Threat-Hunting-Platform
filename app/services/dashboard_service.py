from sqlalchemy import func

from app import db
from app.models import Event, Alert, Indicator


class DashboardService:

    def overview(self):
        total_events = db.session.query(Event).count()
        total_alerts = db.session.query(Alert).count()

        high_alerts = (
            db.session.query(Alert)
            .filter(Alert.severity == "high")
            .count()
        )

        critical_alerts = (
            db.session.query(Alert)
            .filter(Alert.severity == "critical")
            .count()
        )

        active_iocs = db.session.query(Indicator).count()

        average_risk = (
            db.session.query(func.avg(Alert.risk_score)).scalar()
        )

        return {
            "events": total_events,
            "alerts": total_alerts,
            "high_alerts": high_alerts,
            "critical_alerts": critical_alerts,
            "active_iocs": active_iocs,
            "average_risk_score": round(float(average_risk or 0), 2),
        }

    def severity_distribution(self):
        rows = (
            db.session.query(
                Alert.severity,
                func.count(Alert.id)
            )
            .group_by(Alert.severity)
            .all()
        )

        return {
            severity: count
            for severity, count in rows
        }

    def event_type_distribution(self):
        rows = (
            db.session.query(
                Event.event_type,
                func.count(Event.id)
            )
            .group_by(Event.event_type)
            .order_by(func.count(Event.id).desc())
            .all()
        )

        return {
            event_type: count
            for event_type, count in rows
        }

    def top_source_ips(self):
        rows = (
            db.session.query(
                Event.source_ip,
                func.count(Event.id).label("events")
            )
            .filter(Event.source_ip.isnot(None))
            .group_by(Event.source_ip)
            .order_by(func.count(Event.id).desc())
            .limit(10)
            .all()
        )

        return [
            {
                "source_ip": source_ip,
                "events": events
            }
            for source_ip, events in rows
        ]

    def top_hosts(self):
        rows = (
            db.session.query(
                Event.hostname,
                func.count(Event.id).label("events")
            )
            .filter(Event.hostname.isnot(None))
            .group_by(Event.hostname)
            .order_by(func.count(Event.id).desc())
            .limit(10)
            .all()
        )

        return [
            {
                "hostname": hostname,
                "events": events
            }
            for hostname, events in rows
        ]

    def events_over_time(self):
        rows = (
            db.session.query(
                func.strftime("%Y-%m-%d %H:00", Event.timestamp).label("hour"),
                func.count(Event.id).label("events")
            )
            .group_by("hour")
            .order_by("hour")
            .all()
        )

        return [
            {
                "time": hour,
                "events": events
            }
            for hour, events in rows
        ]

    def recent_alerts(self, limit=20):
        alerts = (
            db.session.query(Alert)
            .order_by(Alert.created_at.desc())
            .limit(limit)
            .all()
        )

        results = []

        for alert in alerts:
            results.append({
                "id": alert.id,
                "title": alert.title,
                "description": alert.description,
                "rule_name": alert.rule_name,
                "severity": alert.severity,
                "status": alert.status,
                "source_ip": alert.source_ip,
                "destination_ip": alert.destination_ip,
                "hostname": alert.hostname,
                "username": alert.username,
                "mitre_tactic": alert.mitre_tactic,
                "mitre_technique": alert.mitre_technique,
                "risk_score": alert.risk_score,
                "confidence_score": alert.confidence_score,
                "event_id": alert.event_id,
                "created_at": (
                    alert.created_at.isoformat()
                    if alert.created_at
                    else None
                ),
            })

        return results
