import csv
import os
from datetime import date

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
CSV_PATH = os.path.join(DATA_DIR, "expenses.csv")
FIELDS = ["date", "amount", "category", "note"]


def add_expense(amount, category, note):
    os.makedirs(DATA_DIR, exist_ok=True)
    file_exists = os.path.exists(CSV_PATH)

    with open(CSV_PATH, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        if not file_exists:
            writer.writeheader()
        writer.writerow({
            "date": date.today().isoformat(),
            "amount": str(amount),
            "category": category,
            "note": note,
        })


def load_expenses():
    if not os.path.exists(CSV_PATH):
        print("No expenses found.")
        return

    with open(CSV_PATH, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for i, row in enumerate(reader, start=1):
            print(f"{i}. {row['date']} | {row['category']} | {row['note']} | {row['amount']}")
