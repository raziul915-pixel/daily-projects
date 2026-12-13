# Log File Analyzer

Counts INFO, WARN and ERROR lines in a simple log file.

## Demo
```
{'INFO': 1, 'WARN': 1, 'ERROR': 1}
```

## Features
- Parse one line into a level and message
- Ignore lines that do not match
- Return deterministic counts


## Setup
```
pip install -r requirements.txt
python main.py
```

## How it works
- Compiled regular expressions
- Handling malformed input gracefully
- Counting with a fixed-shape dictionary

## Results
```
{'INFO': 1, 'WARN': 1, 'ERROR': 1}
```

## What I learned
- Compiled regular expressions
- Handling malformed input gracefully
- Counting with a fixed-shape dictionary


## Next steps
- Add a `--level` filter and test that only matching lines are counted.


## Thinking order

1. Write the small pure functions first and give them obvious names.
2. Add a `main()` that only handles CLI parsing and printing.
3. Write unit tests for the normal case and one edge case.
4. Run `--demo` and paste the real output into the README.
