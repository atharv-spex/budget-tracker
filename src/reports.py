from src.expenses import load_expenses
from src.currency import get_usd_rate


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

    try:
        rate = get_usd_rate()
        usd_total = grand_total * rate
        print(f"USD Total (SGD → USD): ${usd_total:.2f} (rate: {rate:.4f})")
    except Exception as e:
        print(f"USD conversion unavailable: {e}")
