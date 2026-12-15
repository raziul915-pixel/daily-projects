import unittest

import main as app


class QuizTests(unittest.TestCase):
    def test_perfect(self):
        quiz = app.Quiz()
        self.assertEqual(quiz.run(["4", "Paris", "def"]), 3)
        self.assertEqual(quiz.total, 3)

    def test_case_insensitive(self):
        quiz = app.Quiz()
        self.assertEqual(quiz.run(["4", "paris", " DEF "]), 3)

    def test_partial(self):
        self.assertEqual(app.Quiz().run(["5", "Paris", "x"]), 1)

    def test_no_answers(self):
        self.assertEqual(app.Quiz().run([]), 0)


if __name__ == "__main__":
    unittest.main()
