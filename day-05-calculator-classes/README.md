# Calculator with Classes

A small calculator class that records its own history.

## Demo
```
5 20 3.0
operations: 3 last: ('div', 9, 3, 3.0)
```

## Features
- add, subtract, multiply and divide methods
- Explicit ZeroDivisionError on divide by zero
- History of every operation


## Setup
```
pip install -r requirements.txt
python main.py
```

## How it works
- Instance state with self
- Private helper methods
- Raising exceptions instead of printing errors

## Results
```
5 20 3.0
operations: 3 last: ('div', 9, 3, 3.0)
```

## What I learned
- Instance state with self
- Private helper methods
- Raising exceptions instead of printing errors


## Next steps
- Add a `power` method and a test that checks negative exponents.


## Thinking order

1. Write the small pure functions first and give them obvious names.
2. Add a `main()` that only handles CLI parsing and printing.
3. Write unit tests for the normal case and one edge case.
4. Run `--demo` and paste the real output into the README.
