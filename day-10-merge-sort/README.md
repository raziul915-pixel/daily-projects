# Merge Sort Visualizer

A readable merge sort implementation with a step-by-step trace.

## Demo
```
merge [5] + [2] -> [2, 5]
merge [1] + [2] -> [1, 2]
merge [9] + [1, 2] -> [1, 2, 9]
merge [2, 5] + [1, 2, 9] -> [1, 2, 2, 5, 9]
result: [1, 2, 2, 5, 9]
```

## Features
- Recursive divide-and-conquer sorting
- Stable ordering for equal keys
- Print the intermediate merges in demo mode


## Setup
```
pip install -r requirements.txt
python main.py
```

## How it works
- Recursion with a base case
- Two-pointer merging
- Why stability matters

## Results
```
merge [5] + [2] -> [2, 5]
merge [1] + [2] -> [1, 2]
merge [9] + [1, 2] -> [1, 2, 9]
merge [2, 5] + [1, 2, 9] -> [1, 2, 2, 5, 9]
result: [1, 2, 2, 5, 9]
```

## What I learned
- Recursion with a base case
- Two-pointer merging
- Why stability matters


## Next steps
- Add an `iterations` counter and test it on a reversed list.


## Thinking order

1. Write the small pure functions first and give them obvious names.
2. Add a `main()` that only handles CLI parsing and printing.
3. Write unit tests for the normal case and one edge case.
4. Run `--demo` and paste the real output into the README.
