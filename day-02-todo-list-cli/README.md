# To-Do List CLI

A command-line to-do list that saves tasks to a JSON file.

## Demo
```
{'total': 2, 'done': 1, 'open': 1}
```

## Features
- Add a task from the command line
- Mark a task as done by its id
- Persist tasks in tasks.json and show a summary


## Setup
```
pip install -r requirements.txt
python main.py
```

## How it works
- Lists of dictionaries as a simple data model
- Functions with a single responsibility
- Reading and writing JSON with pathlib
- argparse for a non-interactive CLI

## Results
```
{'total': 2, 'done': 1, 'open': 1}
```

## What I learned
- Lists of dictionaries as a simple data model
- Functions with a single responsibility
- Reading and writing JSON with pathlib
- argparse for a non-interactive CLI


## Next steps
- Add a `--delete ID` option and a test that checks the task is gone.


## Thinking order

1. Write the small pure functions first and give them obvious names.
2. Add a `main()` that only handles CLI parsing and printing.
3. Write unit tests for the normal case and one edge case.
4. Run `--demo` and paste the real output into the README.
