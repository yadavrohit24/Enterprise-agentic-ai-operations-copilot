"""Create a small SQLite database with sample data for the analytics agent.

Run from the project root:  python -m app.tools.seed_db
"""
import sqlite3
from pathlib import Path

DB_PATH = Path("data/analytics.db")

SCHEMA = """
DROP VIEW IF EXISTS customer_complaint_summary;
DROP VIEW IF EXISTS monthly_sales;
DROP TABLE IF EXISTS complaints;
DROP TABLE IF EXISTS sales;

CREATE TABLE complaints (
    id INTEGER PRIMARY KEY,
    month TEXT NOT NULL,
    category TEXT NOT NULL,
    status TEXT NOT NULL
);

CREATE TABLE sales (
    id INTEGER PRIMARY KEY,
    month TEXT NOT NULL,
    region TEXT NOT NULL,
    amount INTEGER NOT NULL
);

-- The agent only queries these views, never the raw tables.
CREATE VIEW customer_complaint_summary AS
SELECT month, category, status, COUNT(*) AS total
FROM complaints
GROUP BY month, category, status;

CREATE VIEW monthly_sales AS
SELECT month, region, SUM(amount) AS revenue
FROM sales
GROUP BY month, region;
"""

# Made-up records, only for local testing.
COMPLAINTS = [
    ("2026-10", "Delivery", "closed"),
    ("2026-10", "Billing", "closed"),
    ("2026-11", "Delivery", "closed"),
    ("2026-11", "Delivery", "open"),
    ("2026-11", "Product", "closed"),
    ("2026-12", "Billing", "open"),
    ("2026-12", "Delivery", "open"),
    ("2026-12", "Delivery", "open"),
]

SALES = [
    ("2026-10", "North", 120000),
    ("2026-10", "South", 95000),
    ("2026-11", "North", 135000),
    ("2026-11", "South", 99000),
    ("2026-12", "North", 128000),
    ("2026-12", "South", 110000),
]


def seed():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.executescript(SCHEMA)
    conn.executemany(
        "INSERT INTO complaints (month, category, status) VALUES (?, ?, ?)",
        COMPLAINTS,
    )
    conn.executemany(
        "INSERT INTO sales (month, region, amount) VALUES (?, ?, ?)",
        SALES,
    )
    conn.commit()
    conn.close()
    print(f"Created {DB_PATH} with {len(COMPLAINTS)} complaints and {len(SALES)} sales rows.")


if __name__ == "__main__":
    seed()