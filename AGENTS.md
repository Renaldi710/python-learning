# Repository Guidelines

## Project Structure

This repository contains standalone Python learning exercises. `01-fundamentals/main.py` runs three interactive budgeting challenges covering console input and output, conditional logic, and functions. `01-fundamentals/transactions.py` contains the fourth challenge, which uses lists and dictionaries. Keep new exercises in the relevant numbered topic directory and follow the `01-fundamentals/` pattern when adding a topic. The root `pyproject.toml` requires Python 3.14 or newer and declares no third-party dependencies. The repository currently has no dedicated test or asset directories.

## Local Development Commands

- `python --version` confirms that your interpreter meets the project’s Python requirement.
- `python 01-fundamentals/main.py` runs the budgeting challenges from the repository root. Enter a name, integer income, and integer expenses for each of the first two challenges. The functions challenge reuses the second set of amounts.
- `python 01-fundamentals/transactions.py` displays the sample transactions and adds one item to the list.
- `python -m compileall -q 01-fundamentals` checks the exercise files for syntax errors.

The scripts run directly with Python and require no build step or dependency installation.

## Coding Style and Naming

Use four spaces for indentation and `snake_case` for new Python files, functions, and variables, following names such as `hitung_saldo` and `sisa_saldo`. Keep each challenge easy to follow and preserve the Indonesian console prompts when editing the budgeting exercises. No formatter or linter is configured.

## Testing Guidelines

No automated test framework or coverage threshold is configured. After changing balance logic, run the script with the second challenge’s income greater than, less than, and equal to expenses. Verify the respective `surplus`, `defisit`, and `seimbang` outputs. After changing the transaction exercise, verify that the added item appears in the updated list.

## Commits and Pull Requests

Write a short, imperative commit subject that names the exercise or behavior, such as `Fix balance status output`. In the pull request, identify the changed exercise, explain the expected behavior, and list the commands and sample inputs you used to verify it. Link a related issue when one exists.
