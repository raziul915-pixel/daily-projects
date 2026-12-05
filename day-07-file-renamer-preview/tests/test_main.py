import tempfile
import unittest
from pathlib import Path

import main as app


class RenameTests(unittest.TestCase):
    def test_preview_is_sorted(self):
        with tempfile.TemporaryDirectory() as folder:
            for name in ("b.TXT", "a.txt"):
                (Path(folder) / name).write_text("x", encoding="utf-8")
            result = app.preview(folder, "photo")
            self.assertEqual(result, [("a.txt", "photo_01.txt"), ("b.TXT", "photo_02.txt")])
            self.assertTrue((Path(folder) / "a.txt").exists())

    def test_apply(self):
        with tempfile.TemporaryDirectory() as folder:
            (Path(folder) / "z.md").write_text("x", encoding="utf-8")
            self.assertEqual(app.apply(folder, "note"), [("z.md", "note_01.md")])
            self.assertTrue((Path(folder) / "note_01.md").exists())


if __name__ == "__main__":
    unittest.main()
