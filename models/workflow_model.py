from datetime import datetime


def create_workflow_case(data):

    required = [
        "case_id",
        "workflow_type",
        "team",
        "region",
        "current_stage",
        "stage_entry_time"
    ]

    for field in required:
        if field not in data:
            raise ValueError(f"{field} is required")

    def convert_date(value):
        if not value:
            return None
        return datetime.fromisoformat(value)

    case = {
        "case_id": data["case_id"],
        "workflow_type": data["workflow_type"],
        "team": data["team"],
        "region": data["region"],
        "current_stage": data["current_stage"],
        "stage_entry_time": convert_date(data["stage_entry_time"]),
        "stage_exit_time": convert_date(data.get("stage_exit_time")),
        "case_creation_date": convert_date(data.get("case_creation_date")) or datetime.utcnow()
    }

    return case