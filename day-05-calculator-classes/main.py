# Day 05: Calculator with Classes
import argparse


class Calculator:
    def __init__(self):
        self.history = []

    def _record(self, op, a, b, result):
        self.history.append((op, a, b, result))
        return result

    def add(self, a, b):
        return self._record("add", a, b, a + b)

    def sub(self, a, b):
        return self._record("sub", a, b, a - b)

    def mul(self, a, b):
        return self._record("mul", a, b, a * b)

    def div(self, a, b):
        if b == 0:
            raise ZeroDivisionError("cannot divide by zero")
        return self._record("div", a, b, a / b)

    def last(self):
        return self.history[-1] if self.history else None


def demo():
    calc = Calculator()
    print(calc.add(2, 3), calc.mul(4, 5), calc.div(9, 3))
    print("operations:", len(calc.history), "last:", calc.last())


def main(argv=None):
    parser = argparse.ArgumentParser(description="Calculator with history")
    parser.add_argument("--demo", action="store_true")
    parser.add_argument("--a", type=float, default=2)
    parser.add_argument("--b", type=float, default=3)
    args = parser.parse_args(argv)

    if args.demo:
        demo()
        return 0
    calc = Calculator()
    print(calc.add(args.a, args.b))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
