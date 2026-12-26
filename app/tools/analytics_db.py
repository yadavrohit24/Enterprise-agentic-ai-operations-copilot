"""Run validated, read-only queries against the analytics views."""
import sqlite3
from pathlib import Path

from app.tools.safe_sql import ALLOWED_VIEWS, validate_read_only_query

DB_PATH = Path("data/analytics.db")
MAX_ROWS = 50


def _load_views() -> sqlite3.Connection:
    """Copy only the approved views into memory, so raw tables are out of reach."""
    if not DB_PATH.exists():
        raise FileNotFoundError("Run: python -m app.tools.seed_db")

    conn = sqlite3.connect(":memory:")
    conn.execute("ATTACH DATABASE ? AS source", (str(DB_PATH),))
    conn.execute("ATTACH DATABASE ':memory:' AS analytics")
    for name in sorted(ALLOWED_VIEWS):
        view = name.split(".")[1]
        conn.execute(f"CREATE TABLE analytics.{view} AS SELECT * FROM source.{view}")
    conn.commit()
    conn.execute("DETACH DATABASE source")
    conn.execute("PRAGMA query_only = ON")
    return conn


def run_query(sql: str) -> list[dict]:
    validate_read_only_query(sql)
    conn = _load_views()
    try:
        # Returning non-zero stops a query that runs for too long.
        steps = iter(range(1000))
        conn.set_progress_handler(lambda: next(steps, None) is None, 1000)
        cursor = conn.execute(sql)
        columns = [column[0] for column in cursor.description]
        return [dict(zip(columns, row)) for row in cursor.fetchmany(MAX_ROWS)]
    finally:
        conn.close()


if __name__ == "__main__":
    query = (
        "SELECT month, SUM(total) AS complaints "
        "FROM analytics.customer_complaint_summary GROUP BY month"
    )
    for row in run_query(query):
        print(row)