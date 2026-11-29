# Day 01: Number Guessing Game

A command-line game. The computer picks a secret number and you guess it with higher/lower hints.

## Run
```
python main.py
```

## Features
- Three difficulty levels (1-10, 1-50, 1-100)
- Input validation (text and out-of-range numbers are rejected)
- Attempt counter and replay option

## What I learned
- `while True` loops with `return` / `continue`
- `try/except ValueError` to handle bad input
- `random.randint` (both ends included)
- `if / elif / else` for three-way decisions
- Dictionaries as lookup tables (`LEVELS`)
- `if __name__ == "__main__":` entry point

## Try it yourself
Always guess the middle of the remaining range. For 1-100 you need at most 7 guesses.

## Ideas to extend
- Limit the number of attempts
- Save a high score to a file
- Let the computer guess your number instead
