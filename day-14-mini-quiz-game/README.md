# Mini Quiz Game

A three-question quiz scored from a list of answers.

## Demo
```
perfect: 3 / 3
partial: 2 / 3
```

## Features
- Question/answer pairs as data
- Case-insensitive scoring
- No interactive input needed to test


## Setup
```
pip install -r requirements.txt
python main.py
```

## How it works
- Separating data from logic
- zip() to pair questions with answers
- A property for a computed value

## Results
```
perfect: 3 / 3
partial: 2 / 3
```

## What I learned
- Separating data from logic
- zip() to pair questions with answers
- A property for a computed value


## Next steps
- Add a `shuffle(seed)` method that randomizes question order.


## Thinking order

1. Write the small pure functions first and give them obvious names.
2. Add a `main()` that only handles CLI parsing and printing.
3. Write unit tests for the normal case and one edge case.
4. Run `--demo` and paste the real output into the README.
