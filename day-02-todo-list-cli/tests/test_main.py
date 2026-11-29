import tempfile
import unittest
from pathlib import Path

import main as app


class TodoTests(unittest.TestCase):
    def test_add_and_summary(self):
        tasks = []
        app.add(tasks, "  buy milk  ")
        self.assertEqual(tasks[0]["text"], "buy milk")
        self.assertEqual(app.summary(tasks), {"total": 1, "done": 0, "open": 1})

    def test_complete_missing_id(self):
        self.assertFalse(app.complete([], 7))

    def test_roundtrip(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "tasks.json"
            app.save([{"id": 1, "text": "x", "done": False}], path)
            self.assertEqual(app.load(path)[0]["text"], "x")

    def test_missing_file_is_empty(self):
        with tempfile.TemporaryDirectory() as folder:
            self.assertEqual(app.load(Path(folder) / "nope.json"), [])


if __name__ == "__main__":
    unittest.main()
