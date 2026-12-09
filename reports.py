"""
Summary of spending
"""

from transactions import CATEGORIES, CURRENCY

def build_monthly_summary(transactions):
    """Add spending for category in every month"""
    summary = {}

    for transaction in transactions:
        month = transaction["date"][:7]
        category = transaction["category"]

        if month not in summary:
            summary[month] = {}

        if category not in summary[month]:
            summary[month][category] = 0

        summary[month][category] += transaction["amount"]

    return summary

def show_monthly_summary(data):
    if not data["transactions"]:
        print("\n  There are no transactions to summarise yet.")
        return

    summary = build_monthly_summary(data["transactions"])

    print("\n--- Monthly summary ---")

    for month in sorted(summary):
        print(f"\n  {month}")
        month_total = 0

        for category in CATEGORIES:
            if category in summary[month]:
                total = summary[month][category]
                month_total += total
                amount_text = f"{CURRENCY}{total:.2f}"
                print(f"    {category:<10} {amount_text:>10}")

        total_text = f"{CURRENCY}{month_total:.2f}"
        print(f"    {'Total':<10} {total_text:>10}")