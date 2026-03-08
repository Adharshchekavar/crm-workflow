from database.db import get_connection
from config import Config
from utils.helpers import hours_between

def insert_case(case):
    conn = get_connection()
    cursor = conn.cursor()
    sql = """
    INSERT INTO workflow_cases
    (case_id, workflow_type, team, region, current_stage,
     stage_entry_time, stage_exit_time, case_creation_date)
    VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
    """
    values = (
        case["case_id"],
        case["workflow_type"],
        case["team"],
        case["region"],
        case["current_stage"],
        case["stage_entry_time"],
        case["stage_exit_time"],
        case["case_creation_date"]
    )
    cursor.execute(sql, values)
    conn.commit()
    new_id = cursor.lastrowid
    cursor.close()
    conn.close()
    return new_id


def get_stage_metrics():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
    SELECT current_stage,
           COUNT(*) as total_cases,
           SUM(stage_exit_time IS NULL) as active_cases
    FROM workflow_cases
    GROUP BY current_stage
    """)
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return rows


def detect_bottlenecks():
    metrics = get_stage_metrics()
    result = []
    for m in metrics:
        stage = m["current_stage"]
        active = m["active_cases"]
        if active > Config.ACTIVE_CASE_THRESHOLD:
            result.append({
                "stage": stage,
                "reason": "Too many active cases"
            })
    return result


def get_workflow_summary():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
    SELECT
    SUM(stage_exit_time IS NULL) as active_cases
    FROM workflow_cases
    """)
    row = cursor.fetchone()
    cursor.close()
    conn.close()
    return {
        "total_active_cases": row["active_cases"] or 0
    }