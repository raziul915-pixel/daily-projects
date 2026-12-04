# Number Statistics

Computes count, min, max, mean and median for a list of numbers.

## Demo
```
{'count': 4, 'min': 1.0, 'max': 4.0, 'mean': 2.5, 'median': 2.5}
```

## Features
- Parse comma-separated numbers from the CLI
- Handle even and odd-length medians
- Fail clearly on empty input


## Setup
```
pip install -r requirements.txt
python main.py
```

## How it works
- Sorting and index arithmetic
- Aggregation with built-in functions
- Edge-case-first thinking

## Results
```
{'count': 4, 'min': 1.0, 'max': 4.0, 'mean': 2.5, 'median': 2.5}
```

## What I learned
- Sorting and index arithmetic
- Aggregation with built-in functions
- Edge-case-first thinking


## Next steps
- Add a `variance` function and test it with a single number.


## Thinking order

1. Write the small pure functions first and give them obvious names.
2. Add a `main()` that only handles CLI parsing and printing.
3. Write unit tests for the normal case and one edge case.
4. Run `--demo` and paste the real output into the README.
