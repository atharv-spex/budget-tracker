from src.expenses import load_expenses


def monthly_summary():
    expenses = load_expenses()

    if not expenses:
        print("No expenses found.")
        return

    totals = {}
    for row in expenses:
        category = row["category"]
        amount = float(row["amount"])
        totals[category] = totals.get(category, 0) + amount

    grand_total = 0
    for category, total in totals.items():
        print(f"{category}: ${total:.2f}")
        grand_total += total

    print(f"Grand Total: ${grand_total:.2f}")
