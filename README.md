
# Expense Tracker CLI

A simple command-line expense tracker built using the **Typer library in Python**. It allows you to add, view, update, and delete expenses directly from your terminal.

All expenses are stored locally in a CSV file (`expenses.csv`), making the data easy to access and manage.

## Features

- **Add Expense:** Record a new expense with a description and amount.
- **List Expenses:** Display all recorded expenses in a formatted table.
- **Summary:** Calculate the total amount spent.
- **Update Expense:** Modify the description and amount of an existing expense.
- **Delete Expense:** Remove an expense using its ID.
- **Persistent Storage:** Store expenses locally in a CSV file.
- **Unique IDs:** Assign a unique ID to each expense.

## Tech Stack

- **Typer (Python):** Building the command-line interface.
- **Rich:** Displaying expenses in formatted tables.
- **CSV:** Storing expense records.
- **uv:** Python project and dependency management.

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/AmareswarNagam/expense_tracker_cli
cd expense-tracker-cli
```

### 2. Install dependencies

Make sure you have [uv](https://docs.astral.sh/uv/) installed.

Navigate to the project directory and run:

```bash
uv sync
```

This installs the project dependencies and sets up the virtual environment.

Activate the virtual environment:

```bash
source .venv/bin/activate
```

## Usage

Once the virtual environment is activated, you can use the `expense-tracker` command directly from the terminal.

### Add an expense

```bash
expense-tracker add "Lunch" 25
```

### List all expenses

```bash
expense-tracker list
```

### View total expenses

```bash
expense-tracker summary
```

### Update an expense

```bash
expense-tracker update --id 1 "Dinner" 40
```

### Delete an expense

```bash
expense-tracker delete --id 1
```

### View available commands

```bash
expense-tracker --help
```

## Data Storage

The application automatically creates two files in the current working directory:

- **`expenses.csv`** – Stores expense records, including ID, date, description, and amount.
- **`meta.json`** – Maintains the expense ID counter to generate unique IDs.

Example `expenses.csv`:

| ID | Date | Description | Amount(in $) |
|---|---|---|---|
| 1 | 2026-12-09 | Lunch | 25 |
| 2 | 2026-12-09 | Groceries | 50 |
| 3 | 2026-12-09 | Transport | 15 |

The data is stored locally and does not require an external database.

## License

This project is licensed under the [MIT License](LICENSE).
