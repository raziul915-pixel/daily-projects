# Word Frequency Counter

Counts words in text, ignoring common stop words.

## Demo
```
[('cat', 2), ('dog', 1), ('mat', 1)]
```

## Features
- Lowercase and tokenize text with regex
- Count occurrences in a dictionary
- Sort by count then alphabetically


## Setup
```
pip install -r requirements.txt
python main.py
```

## How it works
- Dictionary get/set patterns
- Stable, deterministic sorting with tuple keys
- Reading a text file with pathlib

## Results
```
[('cat', 2), ('dog', 1), ('mat', 1)]
```

## What I learned
- Dictionary get/set patterns
- Stable, deterministic sorting with tuple keys
- Reading a text file with pathlib


## Next steps
- Add a `--exclude` flag for extra stop words and test it.


## Thinking order

1. Write the small pure functions first and give them obvious names.
2. Add a `main()` that only handles CLI parsing and printing.
3. Write unit tests for the normal case and one edge case.
4. Run `--demo` and paste the real output into the README.
