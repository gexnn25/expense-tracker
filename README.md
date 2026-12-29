# Expense Tracker

A console-based expense tracker in Python. Helps record expenses and see where your money goes.

## Features

- Add expenses with a name, category, and price
- Fall back to `other` if the category is left blank
- Delete an expense by number with undo (`0`)
- Report: list of expenses, total spent, most expensive, and cheapest item
- Category breakdown sorted from highest to lowest
- Input validation: price must be a positive integer
- JSON persistence in `expenses.json` so data is saved after exit

## Usage

Requires Python 3. No third-party libraries are needed.

```bash
python main.py
```

### Menu Options

- `1` — Add expenses
- `2` — Show report
- `3` — Delete expense
- `0` — Exit

## Configuration

Main settings are constants at the top of `main.py`:

- `FILE_NAME` — path to the JSON storage file (`expenses.json` by default)
- `DEFAULT_CATEGORY` — fallback category when none is entered (`other` by default)