from flask import Blueprint, jsonify, request

from app.services.hunting_service import ThreatHuntingService


hunting_bp = Blueprint(
    "hunting",
    __name__,
    url_prefix="/api/hunting",
)


@hunting_bp.route("/search", methods=["GET"])
def search_events():
    service = ThreatHuntingService()

    limit = request.args.get(
        "limit",
        default=100,
        type=int,
    )

    hours = request.args.get(
        "hours",
        default=None,
        type=float,
    )

    results = service.search(
        source_ip=request.args.get("source_ip"),
        destination_ip=request.args.get("destination_ip"),
        hostname=request.args.get("hostname"),
        username=request.args.get("username"),
        event_type=request.args.get("event_type"),
        severity=request.args.get("severity"),
        min_severity=request.args.get("min_severity"),
        keyword=request.args.get("keyword"),
        hours=hours,
        limit=limit,
    )

    return jsonify({
        "status": "success",
        "count": len(results),
        "results": [
            event.to_dict()
            for event in results
        ],
    })


@hunting_bp.route("/host/<hostname>/summary", methods=["GET"])
def host_summary(hostname):
    service = ThreatHuntingService()

    hours = request.args.get(
        "hours",
        default=24,
        type=float,
    )

    summary = service.correlate_host_activity(
        hostname=hostname,
        hours=hours,
    )

    return jsonify({
        "status": "success",
        "summary": summary,
    })
