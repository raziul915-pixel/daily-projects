# Day 08: Password Strength Checker
import argparse
import re


def rules(password):
    return {
        "length8": len(password) >= 8,
        "digit": bool(re.search(r"\d", password)),
        "upper": bool(re.search(r"[A-Z]", password)),
        "lower": bool(re.search(r"[a-z]", password)),
        "symbol": bool(re.search(r"[^A-Za-z0-9]", password)),
    }


def score(password):
    checks = rules(password)
    total = sum(checks.values())
    if total <= 2:
        label = "weak"
    elif total == 3:
        label = "ok"
    elif total == 4:
        label = "strong"
    else:
        label = "excellent"
    missing = [name for name, passed in checks.items() if not passed]
    return total, label, missing


def demo():
    for value in ("abc", "Abcdefg1", "Abcdefg1!"):
        print(value, score(value))


def main(argv=None):
    parser = argparse.ArgumentParser(description="Check password strength")
    parser.add_argument("--demo", action="store_true")
    parser.add_argument("--password")
    args = parser.parse_args(argv)

    if args.demo or args.password is None:
        demo()
        return 0
    print(score(args.password))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
