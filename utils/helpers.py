from datetime import datetime


def parse_date(date_str):
    if not date_str:
        return None
    try:
        return datetime.fromisoformat(date_str)
    except:
        return None

def hours_between(start, end):
    if not start or not end:
        return 0

    diff = end - start
    return diff.total_seconds() / 3600

def success_response(data, message="Success"):
    return {
        "status": "success",
        "message": message,
        "data": data
    }

def error_response(message):
    return {
        "status": "error",
        "message": message,
        "data": None
    }