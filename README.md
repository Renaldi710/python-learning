# Python Learning

A record of my Python learning path, focused on language fundamentals and small practical projects.

## Objectives

- Practice core Python syntax, data types, control flow, functions, and collections.
- Build small command-line programs with clear structure.
- Improve problem solving through hands-on exercises.
- Learn basic testing, error handling, and project organization.

## Current Progress

- `01-fundamentals/main.py`: console input and output, arithmetic, conditionals, and functions.
- `01-fundamentals/transactions.py`: lists, dictionaries, and iteration.
- `mini-project/finance-cli-tracker.py`: initial command-line finance tracker.

## Finance CLI Tracker

The Finance CLI Tracker is the first learning project in this repository. It provides a menu for adding income and expenses, viewing transactions, and displaying a summary.

```bash
python mini-project/finance-cli-tracker.py
```

Current limitations:

- Transactions are stored in memory only and are lost when the program exits. Persistent storage is not implemented.
- Numeric input is converted with `int()` without validation. Error handling and input validation are not complete.
- Invalid input can terminate the program.
- There are no automated tests yet.

## Requirements

- Python 3.14 or newer, as declared in `pyproject.toml`.
- No third-party dependencies.

## Running the Exercises

```bash
python 01-fundamentals/main.py
python 01-fundamentals/transactions.py
python mini-project/finance-cli-tracker.py
```
