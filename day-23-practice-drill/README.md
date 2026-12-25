# Daily Practice Drill

A small drill that tokenizes text and ranks the most common words.

## Demo
```
{'tokens': 5, 'top': [('practice', 2), ('daily', 1), ('makes', 1), ('progress', 1)]}
```

## Features
- Tokenize alphabetic words
- Rank words by frequency
- Print a deterministic demo


## Setup
```
pip install -r requirements.txt
python main.py
```

## How it works
- String methods
- collections.Counter
- Deterministic sorting

## Results
```
{'tokens': 5, 'top': [('practice', 2), ('daily', 1), ('makes', 1), ('progress', 1)]}
```

## What I learned
- String methods
- collections.Counter
- Deterministic sorting


## Next steps
- Add a stop-word list and a test that verifies words are removed.


## Thinking order

1. Write the small pure functions first and give them obvious names.
2. Add a `main()` that only handles CLI parsing and printing.
3. Write unit tests for the normal case and one edge case.
4. Run `--demo` and paste the real output into the README.
