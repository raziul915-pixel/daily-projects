# Day 04: Word Frequency Counter
import argparse
import re
from pathlib import Path

STOP = {"a", "the", "and", "is", "to", "of", "in", "it", "for", "on"}


def words(text):
    return re.findall(r"[a-z']+", text.lower())


def count(text, stop=None):
    stop = set() if stop is None else set(stop)
    result = {}
    for word in words(text):
        if word not in stop:
            result[word] = result.get(word, 0) + 1
    return result


def top(text, n=5, stop=None):
    items = count(text, stop).items()
    return sorted(items, key=lambda pair: (-pair[1], pair[0]))[:n]


def demo():
    text = "the cat and the dog and the cat sat on the mat"
    print(top(text, 3, STOP))


def main(argv=None):
    parser = argparse.ArgumentParser(description="Count words in text")
    parser.add_argument("--demo", action="store_true")
    parser.add_argument("--file")
    parser.add_argument("--top", type=int, default=5)
    args = parser.parse_args(argv)

    if args.demo or not args.file:
        demo()
        return 0
    text = Path(args.file).read_text(encoding="utf-8")
    print(top(text, args.top, STOP))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
