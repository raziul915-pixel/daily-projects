# Dice Roller Stats

Rolls dice with a seed and summarizes the distribution.

## Demo
```
average: 3.54
expected: 3.5
distribution: {1: 101, 2: 89, 3: 100, 4: 98, 5: 117, 6: 95}
```

## Features
- Seeded dice rolls for reproducibility
- Distribution via Counter
- Mean value of all rolls


## Setup
```
pip install -r requirements.txt
python main.py
```

## How it works
- random.randint with a local Random instance
- Counter as a frequency table
- Comparing observed and expected averages

## Results
```
average: 3.54
expected: 3.5
distribution: {1: 101, 2: 89, 3: 100, 4: 98, 5: 117, 6: 95}
```

## What I learned
- random.randint with a local Random instance
- Counter as a frequency table
- Comparing observed and expected averages


## Next steps
- Add two-dice sums and test the triangular distribution shape.


## Thinking order

1. Write the small pure functions first and give them obvious names.
2. Add a `main()` that only handles CLI parsing and printing.
3. Write unit tests for the normal case and one edge case.
4. Run `--demo` and paste the real output into the README.
