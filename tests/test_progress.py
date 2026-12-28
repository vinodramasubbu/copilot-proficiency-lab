import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "progress.py"


class ProgressCLITests(unittest.TestCase):
    def run_cli(self, path):
        return subprocess.run(
            [sys.executable, str(SCRIPT), str(path)],
            capture_output=True,
            text=True,
            check=False,
        )

    def run_json(self, value):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "activities.json"
            path.write_text(json.dumps(value), encoding="utf-8")
            return self.run_cli(path)

    def test_valid_activities(self):
        result = self.run_json([
            {"title": "Read", "status": "done"},
            {"title": "Practice", "status": "planned"},
            {"title": "Review", "status": "done"},
        ])
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "Total: 3\nPlanned: 1\nDone: 2\n")
        self.assertEqual(result.stderr, "")

    def test_empty_activities(self):
        result = self.run_json([])
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "Total: 0\nPlanned: 0\nDone: 0\n")
        self.assertEqual(result.stderr, "")

    def test_invalid_entries(self):
        invalid_values = [
            {},
            [None],
            [{}],
            [{"title": "", "status": "done"}],
            [{"title": "  ", "status": "done"}],
            [{"title": 1, "status": "done"}],
            [{"title": "Read"}],
            [{"title": "Read", "status": ""}],
            [{"title": "Read", "status": "other"}],
            [{"title": "Read", "status": []}],
        ]
        for value in invalid_values:
            with self.subTest(value=value):
                result = self.run_json(value)
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(result.stdout, "")
                self.assertIn("Error:", result.stderr)
                self.assertNotIn("Traceback", result.stderr)

    def test_missing_file(self):
        with tempfile.TemporaryDirectory() as directory:
            result = self.run_cli(Path(directory) / "missing.json")
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "")
        self.assertIn("missing.json", result.stderr)
        self.assertNotIn("Traceback", result.stderr)

    def test_malformed_json(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "activities.json"
            path.write_text("[", encoding="utf-8")
            result = self.run_cli(path)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "")
        self.assertIn("line 1", result.stderr)
        self.assertNotIn("Traceback", result.stderr)


if __name__ == "__main__":
    unittest.main()
