# File Renamer Preview

Previews numbered renames for a folder before applying them.

## Demo
```
a.txt -> photo_01.txt
b.TXT -> photo_02.txt
```

## Features
- Build a rename plan without changing files
- Apply the plan only when explicitly asked
- Lowercase file extensions


## Setup
```
pip install -r requirements.txt
python main.py
```

## How it works
- pathlib.Path iteration and suffixes
- Separating planning from applying
- Avoiding destructive defaults

## Results
```
a.txt -> photo_01.txt
b.TXT -> photo_02.txt
```

## What I learned
- pathlib.Path iteration and suffixes
- Separating planning from applying
- Avoiding destructive defaults


## Next steps
- Add a `--start` option to choose the first number and test it.


## Thinking order

1. Write the small pure functions first and give them obvious names.
2. Add a `main()` that only handles CLI parsing and printing.
3. Write unit tests for the normal case and one edge case.
4. Run `--demo` and paste the real output into the README.
