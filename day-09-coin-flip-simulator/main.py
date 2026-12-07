# Day 09: Coin Flip Simulator
import argparse
import random


def flips(count, seed=0):
    rng = random.Random(seed)
    return [rng.choice(("H", "T")) for _ in range(count)]


def summary(results):
    heads = results.count("H")
    tails = len(results) - heads
    percent = round(100.0 * heads / len(results), 1) if results else 0.0
    return {"n": len(results), "H": heads, "T": tails, "heads_pct": percent}


def longest_streak(results):
    best = current = 0
    previous = None
    for value in results:
        current = current + 1 if value == previous else 1
        best = max(best, current)
        previous = value
    return best


def demo():
    results = flips(100, seed=1)
    print(summary(results))
    print("longest streak:", longest_streak(results))


def main(argv=None):
    parser = argparse.ArgumentParser(description="Simulate coin flips")
    parser.add_argument("--demo", action="store_true")
    parser.add_argument("--count", type=int, default=100)
    parser.add_argument("--seed", type=int, default=0)
    args = parser.parse_args(argv)

    if args.demo:
        demo()
        return 0
    results = flips(args.count, args.seed)
    print(summary(results))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
