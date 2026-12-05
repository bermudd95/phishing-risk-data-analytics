#!/usr/bin/env python3
"""Regression checks: seeded metrics must match the README sample tables."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from load_and_analyze import (  # noqa: E402
    department_failure_rates,
    load_database,
    pretext_rates,
    repeat_submitters,
)


class TestReadmeMetrics(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls._tmpdir = tempfile.TemporaryDirectory()
        db_path = Path(cls._tmpdir.name) / "test.db"
        cls.conn = load_database(db_path)

    @classmethod
    def tearDownClass(cls) -> None:
        cls.conn.close()
        cls._tmpdir.cleanup()

    def test_department_failure_rates_match_readme(self) -> None:
        # README orders by rate DESC; HR 40%, Finance 37.5%, others 0%
        rows = {name: (delivered, submits, rate) for name, delivered, submits, rate in department_failure_rates(self.conn)}
        self.assertEqual(rows["HR"], (5, 2, 40.0))
        self.assertEqual(rows["Finance"], (8, 3, 37.5))
        self.assertEqual(rows["Sales"], (5, 0, 0.0))
        self.assertEqual(rows["Engineering"], (5, 0, 0.0))
        self.assertEqual(rows["Operations"], (2, 0, 0.0))

    def test_pretext_rates_match_readme(self) -> None:
        rows = {
            pretext: (delivered, clicks, submits, click_rate, submit_rate)
            for pretext, delivered, clicks, submits, click_rate, submit_rate in pretext_rates(self.conn)
        }
        self.assertEqual(rows["urgency_payroll"], (10, 5, 3, 50.0, 30.0))
        self.assertEqual(rows["benefits_notice"], (5, 2, 1, 40.0, 20.0))
        self.assertEqual(rows["credential_expiry"], (10, 3, 1, 30.0, 10.0))

    def test_repeat_submitters_match_readme(self) -> None:
        rows = {(code, dept): n for code, dept, n in repeat_submitters(self.conn)}
        self.assertEqual(rows[("E1001", "Finance")], 2)
        self.assertEqual(rows[("E2001", "HR")], 2)
        self.assertEqual(len(rows), 2)

    def test_event_count(self) -> None:
        n = self.conn.execute("SELECT COUNT(*) FROM events WHERE delivered = 1").fetchone()[0]
        self.assertEqual(n, 25)


if __name__ == "__main__":
    unittest.main()
