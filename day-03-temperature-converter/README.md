# Temperature Converter

Converts between Celsius and Fahrenheit with round-trip checks.

## Demo
```
0C = 32F
100C = 212F
-40C = -40F
```

## Features
- Convert C to F and F to C
- Reject unknown units with a clear error
- Deterministic demo with three reference temperatures


## Setup
```
pip install -r requirements.txt
python main.py
```

## How it works
- Pure functions with no side effects
- Floating point arithmetic and tolerance checks
- ValueError for invalid input

## Results
```
0C = 32F
100C = 212F
-40C = -40F
```

## What I learned
- Pure functions with no side effects
- Floating point arithmetic and tolerance checks
- ValueError for invalid input


## Next steps
- Add Kelvin support and a test for the C -> K -> C round trip.


## Thinking order

1. Write the small pure functions first and give them obvious names.
2. Add a `main()` that only handles CLI parsing and printing.
3. Write unit tests for the normal case and one edge case.
4. Run `--demo` and paste the real output into the README.
