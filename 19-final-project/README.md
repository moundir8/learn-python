# Expense register

## Purpose of the program

The program records expenses, calculates their total and saves them for future use.

## Requirements and acceptance criteria

- Expenses must be positive integers in cents.
- Adding 100 and 250 cents must give a total of 350 cents.
- Menu: 1 add, 2 show total, 0 exit.
- The menu must repeat until the user chooses to exit.
- Expenses must remain saved after restarting the program.
- Invalid inputs and unknown menu options must not crash the program.

## Increment plan

- P01: Write the requirements and project plan.
- P02: Create functions, a list and a menu.
- P03: Save and load expenses from a file.
- P04: Add validation and error handling.
- P05: Combine all features and test the program.
- P06: Complete the documentation and submit the project.

## How to run

Run main.py using Python 3.

## Tests

- Add 100 and 250 and check that the total is 350.
- Enter zero, a negative number and invalid text.
- Enter an unknown menu option.
- Restart the program and check that expenses are still saved.
- Use separate test data to avoid overwriting real expenses.