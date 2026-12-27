import json
import unittest
from pathlib import Path

from main import analyze


class Checks(unittest.TestCase):
    def setUp(self):
        self.rows = json.loads(Path("sample.json").read_text())

    def test_regression(self):
        self.assertEqual(analyze(self.rows), json.loads(Path("expected.json").read_text()))

    def test_boundary_and_open_ticket(self):
        self.assertEqual(analyze(self.rows)["late_ids"], ["T2"])
        self.assertEqual(analyze(self.rows)["on_time_percent"], 66.7)

    def test_reverse_time(self):
        with self.assertRaises(ValueError):
            analyze([dict(self.rows[0], resolved="2026-01-10T08:00+05:30")])
