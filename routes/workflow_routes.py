from flask import Blueprint, request, jsonify
from models.workflow_model import create_workflow_case
from services import workflow_service
from utils.helpers import success_response, error_response, parse_date

workflow_bp = Blueprint("workflow", __name__)


@workflow_bp.route("/cases", methods=["POST"])
def add_case():
    data = request.get_json()
    if not data:
        return jsonify(error_response("Request body must be valid JSON")), 400
    try:
        case       = create_workflow_case(data)
        new_id     = workflow_service.insert_case(case)
        return jsonify(success_response(
            {"id": new_id},
            message="Workflow case created successfully"
        )), 201
    except ValueError as e:
        return jsonify(error_response(str(e))), 400


@workflow_bp.route("/metrics/stages", methods=["GET"])
def stage_metrics():
    team          = request.args.get("team")           # ?team=...
    workflow_type = request.args.get("workflow_type")  # ?workflow_type=...
    start_date    = parse_date(request.args.get("start_date"))
    end_date      = parse_date(request.args.get("end_date"))
    if start_date and end_date and start_date > end_date:
        return jsonify(error_response("start_date must be before end_date")), 400
    metrics = workflow_service.get_stage_metrics(team, workflow_type, start_date, end_date)
    if not metrics:
        return jsonify(success_response([], message="No data found for the given filters")), 200
    return jsonify(success_response(metrics)), 200


@workflow_bp.route("/metrics/bottlenecks", methods=["GET"])
def bottlenecks():
    team          = request.args.get("team")
    workflow_type = request.args.get("workflow_type")
    start_date    = parse_date(request.args.get("start_date"))
    end_date      = parse_date(request.args.get("end_date"))
    if start_date and end_date and start_date > end_date:
        return jsonify(error_response("start_date must be before end_date")), 400
    result = workflow_service.detect_bottlenecks(team, workflow_type, start_date, end_date)
    if not result:
        return jsonify(success_response([], message="No bottlenecks detected")), 200
    return jsonify(success_response(result)), 200


@workflow_bp.route("/metrics/summary", methods=["GET"])
def workflow_summary():
    team          = request.args.get("team")
    workflow_type = request.args.get("workflow_type")
    start_date    = parse_date(request.args.get("start_date"))
    end_date      = parse_date(request.args.get("end_date"))

    if start_date and end_date and start_date > end_date:
        return jsonify(error_response("start_date must be before end_date")), 400
    summary = workflow_service.get_workflow_summary(team, workflow_type, start_date, end_date)
    return jsonify(success_response(summary)), 200