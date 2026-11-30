# Day 03: Temperature Converter
import argparse


def c_to_f(c):
    return c * 9.0 / 5.0 + 32.0


def f_to_c(f):
    return (f - 32.0) * 5.0 / 9.0


def convert(value, unit):
    unit = unit.upper()
    if unit == "C":
        return c_to_f(value), "F"
    if unit == "F":
        return f_to_c(value), "C"
    raise ValueError("unit must be C or F")


def demo():
    for value in (0.0, 100.0, -40.0):
        converted, unit = convert(value, "C")
        back, _ = convert(converted, unit)
        assert abs(back - value) < 1e-9
        print("%gC = %g%s" % (value, converted, unit))


def main(argv=None):
    parser = argparse.ArgumentParser(description="Convert Celsius <-> Fahrenheit")
    parser.add_argument("--demo", action="store_true")
    parser.add_argument("--value", type=float)
    parser.add_argument("--unit", choices=["C", "F"], default="C")
    args = parser.parse_args(argv)

    if args.demo or args.value is None:
        demo()
        return 0
    converted, unit = convert(args.value, args.unit)
    print("%.2f%s" % (converted, unit))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
