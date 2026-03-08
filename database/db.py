import mysql.connector
from config import Config

def get_connection():

    conn = mysql.connector.connect(
        host     = Config.MYSQL_HOST,
        port     = Config.MYSQL_PORT,
        user     = Config.MYSQL_USER,
        password = Config.MYSQL_PASSWORD,
        database = Config.MYSQL_DB
    )
    return conn

def init_db():
    conn = mysql.connector.connect(
        host     = Config.MYSQL_HOST,
        port     = Config.MYSQL_PORT,
        user     = Config.MYSQL_USER,
        password = Config.MYSQL_PASSWORD
    )
    cursor = conn.cursor()
    cursor.execute(f"CREATE DATABASE IF NOT EXISTS {Config.MYSQL_DB}")
    cursor.execute(f"USE {Config.MYSQL_DB}")
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS workflow_cases (
            id                  INT AUTO_INCREMENT PRIMARY KEY,
            case_id             VARCHAR(100)  NOT NULL,
            workflow_type       VARCHAR(100)  NOT NULL,
            team                VARCHAR(100)  NOT NULL,
            region              VARCHAR(100)  NOT NULL,
            current_stage       VARCHAR(100)  NOT NULL,
            stage_entry_time    DATETIME      NOT NULL,
            stage_exit_time     DATETIME      NULL,       -- NULL means still active
            case_creation_date  DATETIME      NOT NULL,
            created_at          DATETIME      DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    cursor.close()
    conn.close()
    print(" Database and table ready.")