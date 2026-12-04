# Day 06: Number Statistics
import argparse


def median(values):
    ordered = sorted(values)
    n = len(ordered)
    if n == 0:
        raise ValueError("no numbers supplied")
    mid = n // 2
    if n % 2:
        return ordered[mid]
    return (ordered[mid - 1] + ordered[mid]) / 2.0


def stats(values):
    if not values:
        raise ValueError("no numbers supplied")
    return {
        "count": len(values),
        "min": min(values),
        "max": max(values),
        "mean": sum(values) / len(values),
        "median": median(values),
    }


def parse(text):
    return [float(part) for part in text.replace(" ", "").split(",") if part]


def demo():
    print(stats(parse("1,2,3,4")))


def main(argv=None):
    parser = argparse.ArgumentParser(description="Describe a list of numbers")
    parser.add_argument("--demo", action="store_true")
    parser.add_argument("--numbers", default="1,2,3,4")
    args = parser.parse_args(argv)

    if args.demo:
        demo()
        return 0
    print(stats(parse(args.numbers)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
