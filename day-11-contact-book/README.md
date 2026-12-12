# Contact Book

A contact book with add, find, remove and JSON storage.

## Demo
```
[('Ada', '111'), ('Bob', '222')]
found: 111
removed: True
```

## Features
- Add and look up contacts by name
- Remove contacts safely
- Save and reload from contacts.json


## Setup
```
pip install -r requirements.txt
python main.py
```

## How it works
- CRUD operations in a small class
- Dictionary keys and lookups
- Persistence with json.dumps(sort_keys=True)

## Results
```
[('Ada', '111'), ('Bob', '222')]
found: 111
removed: True
```

## What I learned
- CRUD operations in a small class
- Dictionary keys and lookups
- Persistence with json.dumps(sort_keys=True)


## Next steps
- Add duplicate detection on `add` and a test for it.


## Thinking order

1. Write the small pure functions first and give them obvious names.
2. Add a `main()` that only handles CLI parsing and printing.
3. Write unit tests for the normal case and one edge case.
4. Run `--demo` and paste the real output into the README.
