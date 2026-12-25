# Day XX: Practice Drill
import argparse
import re
from collections import Counter


def tokenize(text):
    return re.findall(r"[a-z]+", text.lower())


def rank(items):
    counts = Counter(items)
    return sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))


def report(text):
    items = tokenize(text)
    return {"tokens": len(items), "top": rank(items)[:5]}


def demo():
    print(report("practice makes progress practice daily"))


def main(argv=None):
    parser = argparse.ArgumentParser(description="Daily practice drill")
    parser.add_argument("--demo", action="store_true")
    parser.add_argument("--text", default="practice makes progress")
    args = parser.parse_args(argv)

    if args.demo:
        demo()
        return 0
    print(report(args.text))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
