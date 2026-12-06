# Password Strength Checker

Scores a password against five simple strength rules.

## Demo
```
abc (1, 'weak', ['length8', 'digit', 'upper', 'symbol'])
Abcdefg1 (4, 'strong', ['symbol'])
Abcdefg1! (5, 'excellent', [])
```

## Features
- Check length, digits, case and symbols
- Return a score and a label
- List the rules that failed


## Setup
```
pip install -r requirements.txt
python main.py
```

## How it works
- Regular expressions for character classes
- Dictionaries of boolean rules
- Turning rules into a readable result

## Results
```
abc (1, 'weak', ['length8', 'digit', 'upper', 'symbol'])
Abcdefg1 (4, 'strong', ['symbol'])
Abcdefg1! (5, 'excellent', [])
```

## What I learned
- Regular expressions for character classes
- Dictionaries of boolean rules
- Turning rules into a readable result


## Next steps
- Add a common-password blacklist and a test for it.


## Thinking order

1. Write the small pure functions first and give them obvious names.
2. Add a `main()` that only handles CLI parsing and printing.
3. Write unit tests for the normal case and one edge case.
4. Run `--demo` and paste the real output into the README.
