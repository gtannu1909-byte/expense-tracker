"""
Personal Expense Tracker
------------------------
A command-line application to record daily expenses, store them in a CSV file,
and generate category-wise and monthly spending summaries.

Concepts demonstrated: functions, loops, file handling (CSV), dictionaries,
input validation, exception handling, and type hints.
"""

import csv
from collections import defaultdict
from datetime import datetime
from pathlib import Path

DATA_FILE = Path("expenses.csv")
FIELDS = ["date", "category", "description", "amount"]
CATEGORIES = ["Food", "Travel", "Education", "Shopping", "Bills", "Other"]


def init_storage() -> None:
    """Create the CSV file with a header row if it does not exist."""
    if not DATA_FILE.exists():
        with DATA_FILE.open("w", newline="", encoding="utf-8") as file:
            csv.DictWriter(file, fieldnames=FIELDS).writeheader()


def read_expenses() -> list[dict]:
    """Return all saved expenses as a list of dictionaries."""
    with DATA_FILE.open("r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def save_expense(category: str, description: str, amount: float) -> None:
    """Append a single expense record to the CSV file."""
    record = {
        "date": datetime.now().strftime("%Y-%m-%d"),
        "category": category,
        "description": description,
        "amount": f"{amount:.2f}",
    }
    with DATA_FILE.open("a", newline="", encoding="utf-8") as file:
        csv.DictWriter(file, fieldnames=FIELDS).writerow(record)


def get_valid_amount() -> float:
    """Keep asking until the user enters a positive number."""
    while True:
        try:
            amount = float(input("Amount (INR): ").strip())
            if amount > 0:
                return amount
            print("Amount must be greater than zero.")
        except ValueError:
            print("Invalid input. Please enter a number.")


def choose_category() -> str:
    """Display the category list and return the user's choice."""
    for number, name in enumerate(CATEGORIES, start=1):
        print(f"  {number}. {name}")
    while True:
        choice = input("Select category number: ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(CATEGORIES):
            return CATEGORIES[int(choice) - 1]
        print("Invalid choice. Try again.")


def add_expense() -> None:
    """Collect expense details from the user and save them."""
    category = choose_category()
    description = input("Description: ").strip() or "N/A"
    amount = get_valid_amount()
    save_expense(category, description, amount)
    print("Expense added successfully.\n")


def view_expenses() -> None:
    """Print all expenses in a table."""
    expenses = read_expenses()
    if not expenses:
        print("No expenses recorded yet.\n")
        return
    print(f"\n{'Date':<12}{'Category':<12}{'Description':<22}{'Amount':>10}")
    print("-" * 56)
    for item in expenses:
        print(
            f"{item['date']:<12}{item['category']:<12}"
            f"{item['description'][:20]:<22}{float(item['amount']):>10.2f}"
        )
    print()


def category_summary() -> None:
    """Show total spending per category with percentage share."""
    expenses = read_expenses()
    if not expenses:
        print("No data available.\n")
        return
    totals = defaultdict(float)
    for item in expenses:
        totals[item["category"]] += float(item["amount"])
    grand_total = sum(totals.values())

    print("\nCategory-wise Summary")
    print("-" * 40)
    for category, total in sorted(totals.items(), key=lambda x: x[1], reverse=True):
        share = total / grand_total * 100
        print(f"{category:<12}{total:>10.2f}   ({share:.1f}%)")
    print("-" * 40)
    print(f"{'Total':<12}{grand_total:>10.2f}\n")


def monthly_summary() -> None:
    """Show total spending for each month."""
    expenses = read_expenses()
    if not expenses:
        print("No data available.\n")
        return
    months = defaultdict(float)
    for item in expenses:
        months[item["date"][:7]] += float(item["amount"])

    print("\nMonthly Summary")
    print("-" * 25)
    for month in sorted(months):
        print(f"{month:<12}{months[month]:>10.2f}")
    print()


def main() -> None:
    """Run the main menu loop."""
    init_storage()
    actions = {
        "1": add_expense,
        "2": view_expenses,
        "3": category_summary,
        "4": monthly_summary,
    }
    while True:
        print("=== Personal Expense Tracker ===")
        print("1. Add expense")
        print("2. View all expenses")
        print("3. Category-wise summary")
        print("4. Monthly summary")
        print("5. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "5":
            print("Goodbye!")
            break
        action = actions.get(choice)
        if action:
            action()
        else:
            print("Invalid option. Please try again.\n")


if __name__ == "__main__":
    main()
