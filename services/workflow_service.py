
from datetime import datetime
from database.db import get_connection
from config import Config
from utils.helpers import hours_between


def insert_case(case: dict) -> int:
    conn   = get_connection()
    cursor = conn.cursor()
    sql = """
        INSERT INTO workflow_cases
            (case_id, workflow_type, team, region, current_stage,
             stage_entry_time, stage_exit_time, case_creation_date)
        VALUES
            (%s, %s, %s, %s, %s, %s, %s, %s)
    """
    values = (
        case["case_id"],
        case["workflow_type"],
        case["team"],
        case["region"],
        case["current_stage"],
        case["stage_entry_time"],
        case["stage_exit_time"],
        case["case_creation_date"],
    )

    cursor.execute(sql, values)
    conn.commit()
    new_id = cursor.lastrowid
    cursor.close()
    conn.close()
    return new_id


def _build_where(team=None, workflow_type=None, start_date=None, end_date=None):
    conditions = []
    params     = []
    if team:
        conditions.append("team = %s")
        params.append(team)
    if workflow_type:
        conditions.append("workflow_type = %s")
        params.append(workflow_type)

    if start_date:
        conditions.append("case_creation_date >= %s")
        params.append(start_date)

    if end_date:
        conditions.append("case_creation_date <= %s")
        params.append(end_date)


    where_clause = ("WHERE " + " AND ".join(conditions)) if conditions else ""
    return where_clause, params


def get_stage_metrics(team=None, workflow_type=None, start_date=None, end_date=None) -> list:
    conn   = get_connection()
    cursor = conn.cursor(dictionary=True)   # dictionary=True → rows returned as dicts
    where, params = _build_where(team, workflow_type, start_date, end_date)


    sql = f"""
        SELECT
            current_stage,
            COUNT(*) AS total_cases,
            SUM(stage_exit_time IS NULL) AS active_cases,
            AVG(
                CASE
                    WHEN stage_exit_time IS NOT NULL
                    THEN TIMESTAMPDIFF(SECOND, stage_entry_time, stage_exit_time) / 3600.0
                END
            )                                                          AS avg_time_hours
        FROM workflow_cases
        {where}
        GROUP BY current_stage
        ORDER BY current_stage
    """

    cursor.execute(sql, params)
    rows = cursor.fetchall()
    cursor.close()
    conn.close()

    metrics = []
    for row in rows:
        metrics.append({
            "stage":          row["current_stage"],
            "total_cases":    row["total_cases"],
            "active_cases":   int(row["active_cases"] or 0),
            "avg_time_hours": round(float(row["avg_time_hours"] or 0), 2)
        })

    return metrics


def detect_bottlenecks(team=None, workflow_type=None, start_date=None, end_date=None) -> list:

    metrics     = get_stage_metrics(team, workflow_type, start_date, end_date)
    bottlenecks = []

    for m in metrics:
        stage          = m["stage"]
        active_cases   = m["active_cases"]
        avg_time_hours = m["avg_time_hours"]

        sla = Config.SLA_THRESHOLDS.get(stage, 24)

        reasons = []

        if active_cases > Config.ACTIVE_CASE_THRESHOLD:
            reasons.append(
                f"High active cases: {active_cases} (threshold: {Config.ACTIVE_CASE_THRESHOLD})"
            )

        if avg_time_hours > sla:
            reasons.append(
                f"Avg time {avg_time_hours}h exceeds SLA of {sla}h"
            )

        if reasons:
            bottlenecks.append({
                "stage":          stage,
                "active_cases":   active_cases,
                "avg_time_hours": avg_time_hours,
                "sla_threshold":  sla,
                "reasons":        reasons
            })

    return bottlenecks

def get_workflow_summary(team=None, workflow_type=None, start_date=None, end_date=None) -> dict:

    conn   = get_connection()
    cursor = conn.cursor(dictionary=True)

    where, params = _build_where(team, workflow_type, start_date, end_date)

    sql_summary = f"""
        SELECT
            SUM(stage_exit_time IS NULL)  AS total_active,
            AVG(
                CASE
                    WHEN stage_exit_time IS NOT NULL AND case_creation_date IS NOT NULL
                    THEN TIMESTAMPDIFF(SECOND, case_creation_date, stage_exit_time) / 3600.0
                END
            )                             AS avg_completion_hours
        FROM workflow_cases
        {where}
    """
    cursor.execute(sql_summary, params)
    summary_row = cursor.fetchone()

    sql_cases = f"""
        SELECT current_stage, stage_entry_time, stage_exit_time
        FROM workflow_cases
        {where}
        AND stage_exit_time IS NOT NULL
    """
    where2 = where.replace("WHERE", "WHERE") if where else ""
    sql_cases = f"""
        SELECT current_stage, stage_entry_time, stage_exit_time
        FROM workflow_cases
        {where}
    """
    cursor.execute(sql_cases, params)
    all_cases = cursor.fetchall()
    cursor.close()
    conn.close()

    sla_breaches = 0
    for c in all_cases:
        if c["stage_exit_time"] and c["stage_entry_time"]:
            stage    = c["current_stage"]
            sla      = Config.SLA_THRESHOLDS.get(stage, 24)
            duration = hours_between(c["stage_entry_time"], c["stage_exit_time"])
            if duration > sla:
                sla_breaches += 1

    return {
        "total_active_cases":            int(summary_row["total_active"] or 0),
        "avg_workflow_completion_hours":  round(float(summary_row["avg_completion_hours"] or 0), 2),
        "total_sla_breaches":            sla_breaches
    }