"""
Expense Analyzer
----------------
Reads the expenses.csv file created by expense_tracker.py, analyses it with
Pandas, and saves charts as PNG images using Matplotlib.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

DATA_FILE = Path("expenses.csv")
OUTPUT_DIR = Path("charts")


def load_data() -> pd.DataFrame:
    """Load expenses from CSV and parse the date column."""
    if not DATA_FILE.exists():
        raise FileNotFoundError("expenses.csv not found. Run expense_tracker.py first.")
    df = pd.read_csv(DATA_FILE, parse_dates=["date"])
    if df.empty:
        raise ValueError("No expenses recorded yet.")
    return df


def print_insights(df: pd.DataFrame) -> None:
    """Print key statistics about spending."""
    by_category = df.groupby("category")["amount"].sum()
    print("\n=== Spending Insights ===")
    print(f"Total spent       : {df['amount'].sum():.2f}")
    print(f"Average expense   : {df['amount'].mean():.2f}")
    print(f"Largest expense   : {df['amount'].max():.2f}")
    print(f"Top category      : {by_category.idxmax()} ({by_category.max():.2f})")


def plot_category_pie(df: pd.DataFrame) -> None:
    """Save a pie chart of spending by category."""
    totals = df.groupby("category")["amount"].sum()
    plt.figure(figsize=(6, 6))
    plt.pie(totals, labels=totals.index, autopct="%1.1f%%", startangle=90)
    plt.title("Spending by Category")
    plt.savefig(OUTPUT_DIR / "category_pie.png", dpi=150, bbox_inches="tight")
    plt.close()


def plot_monthly_bar(df: pd.DataFrame) -> None:
    """Save a bar chart of monthly spending."""
    monthly = df.groupby(df["date"].dt.to_period("M"))["amount"].sum()
    plt.figure(figsize=(8, 5))
    monthly.plot(kind="bar", color="#4C78A8")
    plt.title("Monthly Spending")
    plt.xlabel("Month")
    plt.ylabel("Amount (INR)")
    plt.xticks(rotation=0)
    plt.savefig(OUTPUT_DIR / "monthly_bar.png", dpi=150, bbox_inches="tight")
    plt.close()


def main() -> None:
    OUTPUT_DIR.mkdir(exist_ok=True)
    df = load_data()
    print_insights(df)
    plot_category_pie(df)
    plot_monthly_bar(df)
    print(f"\nCharts saved in the '{OUTPUT_DIR}' folder.")


if __name__ == "__main__":
    main()
