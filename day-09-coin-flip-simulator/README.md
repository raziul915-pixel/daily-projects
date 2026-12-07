# Coin Flip Simulator

Simulates coin flips with a fixed seed and reports streak statistics.

## Demo
```
{'n': 100, 'H': 46, 'T': 54, 'heads_pct': 46.0}
longest streak: 6
```

## Features
- Reproducible flips using a seed
- Heads/tails counts and percentage
- Longest streak calculation


## Setup
```
pip install -r requirements.txt
python main.py
```

## How it works
- random.Random instead of global randomness
- Deterministic tests for random code
- Single-pass streak tracking

## Results
```
{'n': 100, 'H': 46, 'T': 54, 'heads_pct': 46.0}
longest streak: 6
```

## What I learned
- random.Random instead of global randomness
- Deterministic tests for random code
- Single-pass streak tracking


## Next steps
- Add a `--bias` option and test that the counts shift as expected.


## Thinking order

1. Write the small pure functions first and give them obvious names.
2. Add a `main()` that only handles CLI parsing and printing.
3. Write unit tests for the normal case and one edge case.
4. Run `--demo` and paste the real output into the README.
