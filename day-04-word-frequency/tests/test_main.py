import unittest

import main as app


class WordTests(unittest.TestCase):
    def test_tokenize(self):
        self.assertEqual(app.words("Hello, hello!"), ["hello", "hello"])

    def test_count_with_stop_words(self):
        self.assertEqual(app.count("the cat the dog", {"the"}), {"cat": 1, "dog": 1})

    def test_top_is_deterministic(self):
        self.assertEqual(app.top("b b a a c", 2), [("a", 2), ("b", 2)])

    def test_empty_text(self):
        self.assertEqual(app.count(""), {})


if __name__ == "__main__":
    unittest.main()
