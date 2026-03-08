from datetime import datetime

def create_workflow_case(data: dict) -> dict:
    required_fields = [
        "case_id", "workflow_type", "team",
        "region", "current_stage", "stage_entry_time"
    ]
    for field in required_fields:
        if field not in data or not data[field]:
            raise ValueError(f"Missing required field: '{field}'")
    def to_dt(value):
        try:
            return datetime.fromisoformat(value)
        except (ValueError, TypeError):
            raise ValueError(f"Invalid date format for value: '{value}'. Use ISO format e.g. 2024-01-15T10:00:00")

    case = {
        "case_id":           data["case_id"],
        "workflow_type":     data["workflow_type"],
        "team":              data["team"],
        "region":            data["region"],
        "current_stage":     data["current_stage"],
        "stage_entry_time":  to_dt(data["stage_entry_time"]),
        "stage_exit_time":   to_dt(data["stage_exit_time"]) if data.get("stage_exit_time") else None,
        "case_creation_date": to_dt(data["case_creation_date"]) if data.get("case_creation_date") else datetime.utcnow(),
    }

    return case