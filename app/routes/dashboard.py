from flask import Blueprint, jsonify

from app.services.dashboard_service import DashboardService
from app import db
from app.models import Alert, Event


dashboard_bp = Blueprint(
    "dashboard",
    __name__,
    url_prefix="/api/dashboard",
)


@dashboard_bp.route("/overview", methods=["GET"])
def overview():
    service = DashboardService()

    return jsonify({
        "status": "success",
        "data": service.overview(),
    })


@dashboard_bp.route("/severity", methods=["GET"])
def severity():
    service = DashboardService()

    return jsonify({
        "status": "success",
        "data": service.severity_distribution(),
    })


@dashboard_bp.route("/event-types", methods=["GET"])
def event_types():
    service = DashboardService()

    return jsonify({
        "status": "success",
        "data": service.event_type_distribution(),
    })


@dashboard_bp.route("/top-source-ips", methods=["GET"])
def top_source_ips():
    service = DashboardService()

    return jsonify({
        "status": "success",
        "data": service.top_source_ips(),
    })


@dashboard_bp.route("/top-hosts", methods=["GET"])
def top_hosts():
    service = DashboardService()

    return jsonify({
        "status": "success",
        "data": service.top_hosts(),
    })


@dashboard_bp.route("/alerts", methods=["GET"])
def alerts():
    """
    Return recent security alerts with related event information.
    """

    alerts = (
        Alert.query
        .order_by(Alert.created_at.desc())
        .limit(50)
        .all()
    )

    results = []

    for alert in alerts:

        event = None

        if alert.event_id:
            event = Event.query.get(alert.event_id)

        results.append({
            "id": alert.id,
            "title": alert.title,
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
            "event_type": (
                event.event_type
                if event
                else None
            ),
            "message": (
                event.message
                if event
                else alert.description
            ),
        })

    return jsonify({
        "status": "success",
        "count": len(results),
        "data": results,
    })
