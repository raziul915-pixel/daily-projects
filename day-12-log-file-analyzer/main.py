# Day 12: Log File Analyzer
import argparse
import re
from pathlib import Path

PATTERN = re.compile(r"^\S+\s+(INFO|WARN|ERROR)\s+(.*)$")


def parse(line):
    match = PATTERN.match(line.strip())
    if not match:
        return None
    return match.group(1), match.group(2)


def analyze(lines):
    counts = {"INFO": 0, "WARN": 0, "ERROR": 0}
    for line in lines:
        item = parse(line)
        if item:
            counts[item[0]] += 1
    return counts


def demo():
    lines = [
        "2026-11-29 INFO started",
        "2026-11-29 WARN slow query",
        "2026-11-29 ERROR crashed",
        "not a log line",
    ]
    print(analyze(lines))


def main(argv=None):
    parser = argparse.ArgumentParser(description="Count log levels")
    parser.add_argument("--demo", action="store_true")
    parser.add_argument("--file")
    args = parser.parse_args(argv)

    if args.demo or not args.file:
        demo()
        return 0
    lines = Path(args.file).read_text(encoding="utf-8").splitlines()
    print(analyze(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
