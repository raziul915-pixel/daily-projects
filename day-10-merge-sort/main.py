# Day 10: Merge Sort Visualizer
import argparse


def merge(left, right, key):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    return result + left[i:] + right[j:]


def merge_sort(values, key=None):
    if key is None:
        key = lambda value: value
    if len(values) <= 1:
        return list(values)
    middle = len(values) // 2
    left = merge_sort(values[:middle], key)
    right = merge_sort(values[middle:], key)
    combined = merge(left, right, key)
    print("merge", left, "+", right, "->", combined)
    return combined


def demo():
    print("result:", merge_sort([5, 2, 9, 1, 2]))


def main(argv=None):
    parser = argparse.ArgumentParser(description="Merge sort with a trace")
    parser.add_argument("--demo", action="store_true")
    parser.add_argument("--values", default="5,2,9,1,2")
    args = parser.parse_args(argv)

    if args.demo:
        demo()
        return 0
    values = [int(part) for part in args.values.split(",") if part]
    print("result:", merge_sort(values))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
