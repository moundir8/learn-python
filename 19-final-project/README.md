# Expense register

## Purpose of the program

The program records expenses, calculates their total and saves them for future use.

## Requirements and acceptance criteria

- Expenses must be positive integers in cents.
- Adding 100 and 250 cents must give a total of 350 cents.
- Menu: 1 add, 2 total, 0 exit.
- The menu repeats until the user chooses to exit.
- Expenses remain saved after restarting the program.
- Invalid amounts and unknown menu options do not terminate the program.

## Increment plan

- P01: Requirements and project plan.
- P02: Functions, expense list and menu.
- P03: Persistent expense storage.
- P04: Validation and error handling.
- P05: Integrated project and tests.
- P06: Final documentation and project submission.

## How to run

Python 3 is required.

From the repository root, run:

```bash
(cd 19-final-project && python3 main.py)
```

## Data format

Expenses are stored in expenses.txt as positive integers in cents, with one amount per line.

The file is loaded when the program starts and saved after each valid expense is added.

## Tests

Run the automated tests from the repository root:

```bash
(cd 19-final-project && python3 test_main.py)
```

Automated test result: OK.

The tests cover invalid text, zero, negative amounts, valid amounts, an empty list, calculating the total, and saving and loading a test file.

Manual test results:

- Invalid amount: error message displayed.
- Unknown menu option: menu continues.
- Adding 100 and 250: total is 350.
- Restarting the program: total remains 350.

Test data is kept separate from the actual expense data.

## Known limitations

- Only positive whole amounts in cents are accepted.
- Expenses cannot be edited or removed through the menu.
- The program does not support expense categories.

## Increment history

The project was developed progressively from P01 to P06.

The changes for each increment are recorded in the GitHub commit history.