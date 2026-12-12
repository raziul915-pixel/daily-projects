import tempfile
import unittest
from pathlib import Path

import main as app


class ContactTests(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.book = app.ContactBook(Path(self.folder.name) / "contacts.json")

    def tearDown(self):
        self.folder.cleanup()

    def test_add_and_find(self):
        self.book.add("Ada", "111")
        self.assertEqual(self.book.find("Ada"), "111")
        self.assertIsNone(self.book.find("Nobody"))

    def test_remove(self):
        self.book.add("Ada", "111")
        self.assertTrue(self.book.remove("Ada"))
        self.assertFalse(self.book.remove("Ada"))

    def test_persistence(self):
        self.book.add("Ada", "111")
        again = app.ContactBook(self.book.path)
        self.assertEqual(again.all(), [("Ada", "111")])


if __name__ == "__main__":
    unittest.main()
