
class Config:

    MYSQL_HOST     = "localhost"
    MYSQL_PORT     = 3306
    MYSQL_USER     = "root"
    MYSQL_PASSWORD = "1234"
    MYSQL_DB       = "crm_workflow"

    SLA_THRESHOLDS = {
        "Lead Assignment": 2,
        "Qualification":   8,
        "Approval":        24,
        "Closure":         48
    }

    ACTIVE_CASE_THRESHOLD = 5