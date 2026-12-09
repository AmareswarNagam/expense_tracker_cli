import typer
from typing import Annotated
import csv
import json
from pathlib import Path
from datetime import date
from rich.console import Console
from rich.table import Table

APP_NAME = 'expense-tracker-cli'

CSV_HEADERS = ["ID", "Date", "Description", "Amount(in $)"]

app = typer.Typer(help="Expense Tracker CLI", no_args_is_help=True)

def get_csv_path():
    """Ensure the app directory and CSV file exist, then return the file path."""

    # app_dir = Path(typer.get_app_dir(APP_NAME)) 
    app_dir = Path('./') # csv file is created in teh same folder as the project

    app_dir.mkdir(parents=True, exist_ok=True)

    csv_path: Path = app_dir / "expenses.csv"
    
    if not csv_path.is_file():
        with csv_path.open(mode="w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(CSV_HEADERS)
        print(f"# Created a CSV file to store expenses at {csv_path}")
    return csv_path

def get_current_max_id(increment: bool = True) -> int:
    """Increment and persist a monotonic ID counter in meta.json"""

    # app_dir = Path(typer.get_app_dir(APP_NAME))
    app_dir = Path('./') # json file is created in teh same folder as the project
    app_dir.mkdir(parents=True, exist_ok=True)
    meta_path: Path = app_dir / "meta.json"

    # read the last used ID (defaulting to 0 if meta.json doesn't exist yet)
    if meta_path.is_file():
        data = json.loads(meta_path.read_text(encoding="utf-8"))
        current_max = data.get("current_max", 0)
    else:
        current_max = 0

    # increment and save immediately
    if increment:
        next_max = current_max + 1

        meta_path.write_text(json.dumps({"current_max": next_max}), encoding="utf-8")

    return current_max


@app.command(help="Add a new expense")
def add(
    desc: Annotated[str, typer.Argument(help="Purpose of expense")],
    amount: Annotated[int, typer.Argument(min=1, help="Amount spent (in $)")],
):
    csv_path = get_csv_path()
    max_id = get_current_max_id()

    expense_date = date.today()

    with csv_path.open(mode="a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([max_id+1, expense_date, desc, amount])
    
    print(f"# Expense added successfully (ID: {max_id+1})")


@app.command(name="list", help="Display all expenses")
def list_expenses():

    csv_path = get_csv_path()

    max_id = get_current_max_id(increment=False)

    if max_id == 0:
        print("Your expenses list is empty!")
        raise typer.Exit()
    
    table = Table(title="Expense List")

    with csv_path.open(mode="r", newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        headers = next(reader, [])
        # print(headers, type(headers))
        for column in headers:
            # print(headers)
            table.add_column(column, style="cyan")
        for row in reader:
            table.add_row(*row)
    Console().print(table)


@app.command(help="Total expense")
def summary():

    csv_path = get_csv_path()

    with csv_path.open(mode="r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        amounts = [int(row["Amount(in $)"]) for row in reader if row["Amount(in $)"]]

    print(f"# Total expenses: ${sum(amounts)}")

@app.command(help="Delete an expense")
def delete(
    id: Annotated[int, typer.Option(help="ID of expense to be deleted")],
):

    csv_path = get_csv_path()

    with csv_path.open(mode="r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        headers = reader.fieldnames
        # print(headers)
        rows = list(reader)

    updated_rows = [row for row in rows if int(row["ID"]) != id]

    if len(updated_rows) == len(rows):
        typer.secho(f"# Expense with ID: {id} not found.", fg=typer.colors.RED, err=True)
        raise typer.Exit(code=1)

    with csv_path.open(mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=headers)
        writer.writeheader()
        writer.writerows(updated_rows)

    print("# Expense deleted successfully")

@app.command(help="Update an expense (Description or Amount)")
def update(
    id: Annotated[int, typer.Option(help="ID of expense to be updated")],
    desc: Annotated[str, typer.Argument(help="New description of expense")],
    amount: Annotated[int, typer.Argument(min=1, help="New amount (in $)")]
):

    csv_path = get_csv_path()
    
    with csv_path.open(mode="r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        headers = reader.fieldnames
        rows = list(reader)
    found = False
    for row in rows:
        if int(row["ID"]) == id:
            row["Description"] = desc
            row["Amount(in $)"] = amount
            with csv_path.open(mode="w", newline="", encoding="utf-8") as f:
                writer = csv.DictWriter(f, fieldnames=headers)
                writer.writeheader()
                writer.writerows(rows)
            found = True

    if found:
        print(f"# Expense updated successfully (ID: {id})")
        raise typer.Exit()
    
    print(f"Expense with {id} not found")
    raise typer.Exit(code=1)

# if __name__ == "__main__":
#     app()
