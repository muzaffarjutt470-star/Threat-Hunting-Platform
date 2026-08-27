from datetime import datetime, timedelta, timezone

from app.models import Event


SEVERITY_LEVELS = {
    "low": 1,
    "medium": 2,
    "high": 3,
    "critical": 4,
}


class ThreatHuntingService:
    """Search, filter, and correlate security events."""

    def search(
        self,
        source_ip=None,
        destination_ip=None,
        hostname=None,
        username=None,
        event_type=None,
        severity=None,
        min_severity=None,
        keyword=None,
        hours=None,
        limit=100,
    ):
        query = Event.query

        if source_ip:
            query = query.filter(
                Event.source_ip == source_ip
            )

        if destination_ip:
            query = query.filter(
                Event.destination_ip == destination_ip
            )

        if hostname:
            query = query.filter(
                Event.hostname == hostname
            )

        if username:
            query = query.filter(
                Event.username == username
            )

        if event_type:
            query = query.filter(
                Event.event_type == event_type
            )

        if severity:
            query = query.filter(
                Event.severity == severity.lower()
            )

        if min_severity:
            minimum = SEVERITY_LEVELS.get(
                min_severity.lower(),
                1
            )

            allowed = [
                level
                for level, value in SEVERITY_LEVELS.items()
                if value >= minimum
            ]

            query = query.filter(
                Event.severity.in_(allowed)
            )

        if keyword:
            search_term = f"%{keyword}%"

            query = query.filter(
                Event.message.ilike(search_term)
            )

        if hours is not None:
            since = (
                datetime.now(timezone.utc)
                - timedelta(hours=hours)
            )

            query = query.filter(
                Event.timestamp >= since
            )

        query = query.order_by(
            Event.timestamp.desc()
        )

        return query.limit(min(limit, 500)).all()

    def correlate_host_activity(self, hostname, hours=24):
        """Find related activity for a single host."""

        events = self.search(
            hostname=hostname,
            hours=hours,
            limit=500,
        )

        summary = {
            "hostname": hostname,
            "total_events": len(events),
            "event_types": {},
            "severity": {},
            "source_ips": set(),
        }

        for event in events:
            summary["event_types"][event.event_type] = (
                summary["event_types"].get(
                    event.event_type,
                    0
                ) + 1
            )

            summary["severity"][event.severity] = (
                summary["severity"].get(
                    event.severity,
                    0
                ) + 1
            )

            if event.source_ip:
                summary["source_ips"].add(
                    event.source_ip
                )

        summary["source_ips"] = list(
            summary["source_ips"]
        )

        return summary
