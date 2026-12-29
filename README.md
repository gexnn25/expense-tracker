# Expense Tracker

A Python-based command-line application for managing personal expenses. Add, delete, and track expenses while viewing detailed reports and category statistics. All expense data is stored locally in JSON format.

## Features

- **Add Expenses** — Record expenses with a name, category, and price.
- **Delete Expenses** — Remove expenses by their assigned number.
- **Undo Deletion** — Cancel a deletion operation.
- **Category Management** — Automatically assigns `other` when no category is provided.
- **Expense Reports** — View total spending, the most expensive expense, and the cheapest expense.
- **Category Statistics** — Analyze spending by category, sorted from highest to lowest.
- **Input Validation** — Ensures that prices are positive integers.
- **Data Persistence** — Automatically saves expense data in `expenses.json`, keeping records between sessions.

## Technologies

- Python 3
- JSON
- Python Standard Library

## Project Structure

```text
expense-tracker/
│
├── main.py
├── expenses.json
├── .gitignore
└── README.md
```

`expenses.json` is generated automatically when the application saves expense data.

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/gexnn25/expense-tracker.git
```

### 2. Navigate to the project directory

```bash
cd expense-tracker
```

### 3. Run the application

```bash
python main.py
```

Make sure Python 3 is installed on your computer.

## Usage

Launch the application using Python and follow the instructions displayed in the terminal.

You can add expenses, delete existing records, and generate reports to better understand your spending.

## Data Storage

All expense records are stored locally in a JSON file named `expenses.json`.

This allows your data to remain available after closing and restarting the application.

## Future Improvements

Potential features for future versions:

- Edit existing expenses.
- Add expense dates.
- Search and filter expenses.
- Generate monthly and weekly reports.
- Add graphical expense statistics.

## Author

**gexnn25**

GitHub: [@gexnn25](https://github.com/gexnn25)

---

*This project was created as a practical Python programming project to develop skills in functions, data structures, file handling, JSON, and input validation.*
