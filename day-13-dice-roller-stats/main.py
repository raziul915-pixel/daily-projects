# Day 13: Dice Roller Stats
import argparse
import random
from collections import Counter


def rolls(count, sides=6, seed=0):
    rng = random.Random(seed)
    return [rng.randint(1, sides) for _ in range(count)]


def distribution(values):
    counts = Counter(values)
    return {face: counts[face] for face in sorted(counts)}


def average(values):
    return sum(values) / len(values) if values else 0.0


def demo():
    values = rolls(600, seed=3)
    print("average:", round(average(values), 2))
    print("expected:", 3.5)
    print("distribution:", distribution(values))


def main(argv=None):
    parser = argparse.ArgumentParser(description="Roll dice and show statistics")
    parser.add_argument("--demo", action="store_true")
    parser.add_argument("--count", type=int, default=60)
    parser.add_argument("--sides", type=int, default=6)
    parser.add_argument("--seed", type=int, default=0)
    args = parser.parse_args(argv)

    if args.demo:
        demo()
        return 0
    values = rolls(args.count, args.sides, args.seed)
    print(distribution(values))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
