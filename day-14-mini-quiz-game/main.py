# Day 14: Mini Quiz Game
import argparse

QUESTIONS = [
    ("2 + 2 = ?", "4"),
    ("Capital of France?", "Paris"),
    ("Python keyword for a function?", "def"),
]


class Quiz:
    def __init__(self, questions=QUESTIONS):
        self.questions = list(questions)

    def run(self, answers):
        score = 0
        for (question, expected), given in zip(self.questions, answers):
            if str(given).strip().lower() == expected.lower():
                score += 1
        return score

    @property
    def total(self):
        return len(self.questions)


def demo():
    quiz = Quiz()
    print("perfect:", quiz.run(["4", "Paris", "def"]), "/", quiz.total)
    print("partial:", quiz.run(["5", "paris", "def"]), "/", quiz.total)


def main(argv=None):
    parser = argparse.ArgumentParser(description="A tiny quiz game")
    parser.add_argument("--demo", action="store_true")
    args = parser.parse_args(argv)

    if args.demo:
        demo()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
