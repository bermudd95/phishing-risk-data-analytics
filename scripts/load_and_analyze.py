#!/usr/bin/env python3
"""Load synthetic phishing simulation data into SQLite and print core metrics.

Uses only the Python standard library. No real employee data.
"""

from __future__ import annotations

import csv
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = ROOT / "sql" / "schema.sql"
DB_PATH = ROOT / "data" / "phishing_sim.db"

# Compact synthetic dataset (illustrative; not production telemetry)
DEPARTMENTS = [(1, "Finance"), (2, "HR"), (3, "Engineering"), (4, "Sales"), (5, "Operations")]

USERS = [
    # (user_id, employee_code, department_id, role)
    (1, "E1001", 1, "Analyst"),
    (2, "E1002", 1, "Manager"),
    (3, "E1003", 1, "Clerk"),
    (4, "E2001", 2, "Generalist"),
    (5, "E2002", 2, "Coordinator"),
    (6, "E3001", 3, "Engineer"),
    (7, "E3002", 3, "Engineer"),
    (8, "E4001", 4, "AE"),
    (9, "E4002", 4, "AE"),
    (10, "E5001", 5, "Specialist"),
]

CAMPAIGNS = [
    (1, "Q1 Payroll Urgency", "urgency_payroll", "2026-01-15T14:00:00Z"),
    (2, "Password Expiry Notice", "credential_expiry", "2026-02-10T15:30:00Z"),
    (3, "Benefits Enrollment", "benefits_notice", "2026-03-05T16:00:00Z"),
]

# event: campaign_id, user_id, delivered, opened, clicked, submitted, event_at
EVENTS = [
    # Campaign 1 — urgency payroll (higher fail rates in Finance/HR)
    (1, 1, 1, 1, 1, 1, "2026-01-15T14:12:00Z"),
    (1, 2, 1, 1, 1, 1, "2026-01-15T14:18:00Z"),
    (1, 3, 1, 1, 1, 0, "2026-01-15T14:22:00Z"),
    (1, 4, 1, 1, 1, 1, "2026-01-15T14:25:00Z"),
    (1, 5, 1, 1, 0, 0, "2026-01-15T14:30:00Z"),
    (1, 6, 1, 1, 0, 0, "2026-01-15T14:35:00Z"),
    (1, 7, 1, 0, 0, 0, "2026-01-15T14:40:00Z"),
    (1, 8, 1, 1, 1, 0, "2026-01-15T14:45:00Z"),
    (1, 9, 1, 1, 0, 0, "2026-01-15T14:50:00Z"),
    (1, 10, 1, 1, 0, 0, "2026-01-15T14:55:00Z"),
    # Campaign 2 — credential expiry
    (2, 1, 1, 1, 1, 1, "2026-02-10T15:40:00Z"),
    (2, 2, 1, 1, 0, 0, "2026-02-10T15:42:00Z"),
    (2, 3, 1, 1, 0, 0, "2026-02-10T15:44:00Z"),
    (2, 4, 1, 1, 1, 0, "2026-02-10T15:46:00Z"),
    (2, 5, 1, 0, 0, 0, "2026-02-10T15:48:00Z"),
    (2, 6, 1, 1, 0, 0, "2026-02-10T15:50:00Z"),
    (2, 7, 1, 1, 0, 0, "2026-02-10T15:52:00Z"),
    (2, 8, 1, 1, 1, 0, "2026-02-10T15:54:00Z"),
    (2, 9, 1, 0, 0, 0, "2026-02-10T15:56:00Z"),
    (2, 10, 1, 1, 0, 0, "2026-02-10T15:58:00Z"),
    # Campaign 3 — benefits
    (3, 1, 1, 1, 0, 0, "2026-03-05T16:10:00Z"),
    (3, 2, 1, 1, 1, 0, "2026-03-05T16:12:00Z"),
    (3, 4, 1, 1, 1, 1, "2026-03-05T16:14:00Z"),
    (3, 6, 1, 0, 0, 0, "2026-03-05T16:16:00Z"),
    (3, 8, 1, 1, 0, 0, "2026-03-05T16:18:00Z"),
]


def load_database(db_path: Path | None = None) -> sqlite3.Connection:
    """Create schema, insert seed data, return open connection."""
    path = db_path or DB_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        path.unlink()

    conn = sqlite3.connect(path)
    conn.executescript(SCHEMA.read_text(encoding="utf-8"))
    conn.executemany("INSERT INTO departments VALUES (?, ?)", DEPARTMENTS)
    conn.executemany("INSERT INTO users VALUES (?, ?, ?, ?)", USERS)
    conn.executemany("INSERT INTO campaigns VALUES (?, ?, ?, ?)", CAMPAIGNS)
    conn.executemany(
        """
        INSERT INTO events (
          campaign_id, user_id, delivered, opened, clicked, submitted_creds, event_at
        ) VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        EVENTS,
    )
    conn.commit()
    return conn


def department_failure_rates(conn: sqlite3.Connection) -> list[tuple]:
    return conn.execute(
        """
        SELECT d.name,
               COUNT(*) AS delivered,
               SUM(e.submitted_creds) AS submits,
               ROUND(100.0 * SUM(e.submitted_creds) / COUNT(*), 1) AS rate
        FROM events e
        JOIN users u ON u.user_id = e.user_id
        JOIN departments d ON d.department_id = u.department_id
        WHERE e.delivered = 1
        GROUP BY d.name
        ORDER BY rate DESC, d.name
        """
    ).fetchall()


def pretext_rates(conn: sqlite3.Connection) -> list[tuple]:
    return conn.execute(
        """
        SELECT c.pretext_type,
               COUNT(*) AS delivered,
               SUM(e.clicked) AS clicks,
               SUM(e.submitted_creds) AS submits,
               ROUND(100.0 * SUM(e.clicked) / COUNT(*), 1) AS click_rate,
               ROUND(100.0 * SUM(e.submitted_creds) / COUNT(*), 1) AS submit_rate
        FROM events e
        JOIN campaigns c ON c.campaign_id = e.campaign_id
        WHERE e.delivered = 1
        GROUP BY c.pretext_type
        ORDER BY submit_rate DESC, c.pretext_type
        """
    ).fetchall()


def repeat_submitters(conn: sqlite3.Connection) -> list[tuple]:
    return conn.execute(
        """
        SELECT u.employee_code, d.name, COUNT(*) AS n
        FROM events e
        JOIN users u ON u.user_id = e.user_id
        JOIN departments d ON d.department_id = u.department_id
        WHERE e.submitted_creds = 1
        GROUP BY u.user_id, u.employee_code, d.name
        HAVING COUNT(*) >= 2
        ORDER BY n DESC, d.name, u.employee_code
        """
    ).fetchall()


def main() -> int:
    conn = load_database()
    print(f"Database written: {DB_PATH}")

    print("\n=== Department failure rate ===")
    for name, delivered, submits, rate in department_failure_rates(conn):
        print(f"  {name:14} delivered={delivered:3} submits={submits:3} rate={rate}%")

    print("\n=== Repeat submitters (>= 2 credential submissions) ===")
    rows = repeat_submitters(conn)
    if not rows:
        print("  (none)")
    for code, dept, n in rows:
        print(f"  {code} ({dept}): {n} submissions")

    print("\n=== Pretext rates ===")
    for pretext, delivered, clicks, submits, click_rate, submit_rate in pretext_rates(conn):
        print(
            f"  {pretext:20} delivered={delivered:3} clicks={clicks:3} "
            f"submits={submits:3} click={click_rate}% submit={submit_rate}%"
        )

    csv_path = ROOT / "data" / "events_export.csv"
    cur = conn.execute(
        """
        SELECT e.event_id, c.name AS campaign, u.employee_code, d.name AS department,
               e.delivered, e.opened, e.clicked, e.submitted_creds, e.event_at
        FROM events e
        JOIN campaigns c ON c.campaign_id = e.campaign_id
        JOIN users u ON u.user_id = e.user_id
        JOIN departments d ON d.department_id = u.department_id
        ORDER BY e.event_id
        """
    )
    headers = [d[0] for d in cur.description]
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(headers)
        w.writerows(cur.fetchall())
    print(f"\nCSV export: {csv_path}")

    conn.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
