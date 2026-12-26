import tempfile
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from unittest.mock import patch

from study import load_sessions, read_hours, save_sessions, show_totals


class StudyTrackerTests(unittest.TestCase):
    def test_sessions_are_saved_and_loaded(self):
        sessions = [
            {
                "subject": "Biology",
                "hours": 1.5,
                "date": "2026-12-26T14:00:00+00:00",
            }
        ]
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "sessions.json"
            save_sessions(sessions, path)
            self.assertEqual(load_sessions(path), sessions)

    def test_invalid_session_file_reports_an_error(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "sessions.json"
            path.write_text("{", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "invalid JSON"):
                load_sessions(path)

    def test_totals_are_combined_per_subject(self):
        sessions = [
            {"subject": "Math", "hours": 1.5, "date": "2026-12-26T14:00:00+00:00"},
            {"subject": "Math", "hours": 2, "date": "2026-12-26T15:00:00+00:00"},
            {"subject": "History", "hours": 1, "date": "2026-12-26T16:00:00+00:00"},
        ]
        output = StringIO()
        with redirect_stdout(output):
            show_totals(sessions)
        self.assertIn("Math: 3.50 hours", output.getvalue())
        self.assertIn("History: 1.00 hours", output.getvalue())

    def test_hours_prompt_retries_invalid_values(self):
        with patch("builtins.input", side_effect=["not a number", "0", "2.5"]):
            with redirect_stdout(StringIO()):
                self.assertEqual(read_hours(), 2.5)


if __name__ == "__main__":
    unittest.main()
