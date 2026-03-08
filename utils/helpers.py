
from datetime import datetime

def parse_date(date_str: str):
    if not date_str:
        return None
    try:
        return datetime.fromisoformat(date_str)
    except ValueError:
        return None


def hours_between(start: datetime, end: datetime) -> float:
    if not start or not end:
        return 0.0
    delta = end - start
    return delta.total_seconds() / 3600


def success_response(data, message="Success"):
    return {
        "status":  "success",
        "message": message,
        "data":    data
    }

def error_response(message: str):
    return {
        "status":  "error",
        "message": message,
        "data":    None
    }