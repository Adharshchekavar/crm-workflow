from flask import Blueprint, request, jsonify
from models.workflow_model import create_workflow_case
from services import workflow_service
from utils.helpers import success_response, error_response

workflow_bp = Blueprint("workflow", __name__)


@workflow_bp.route("/cases", methods=["POST"])
def add_case():
    data = request.get_json()
    if not data:
        return jsonify(error_response("Invalid JSON")), 400
    try:
        case = create_workflow_case(data)
        new_id = workflow_service.insert_case(case)
        return jsonify(success_response({"id": new_id}, "Case created")), 201
    except Exception as e:
        return jsonify(error_response(str(e))), 400


@workflow_bp.route("/metrics/stages")
def stage_metrics():
    result = workflow_service.get_stage_metrics()
    return jsonify(success_response(result))


@workflow_bp.route("/metrics/bottlenecks")
def bottlenecks():
    result = workflow_service.detect_bottlenecks()
    return jsonify(success_response(result))


@workflow_bp.route("/metrics/summary")
def summary():
    result = workflow_service.get_workflow_summary()
    return jsonify(success_response(result))