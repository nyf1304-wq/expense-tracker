"""
Creating and managing individual transactions
"""

from validation import get_amount, get_choice, get_date, today_string

CATEGORIES = ("Food", "Transport", "Bills", "Fun", "Other")
CURRENCY = "$"
NOTE_WIDTH = 30

def next_id(transactions):
    """
    Return the next unused transaction ID.
    IDs not reused, so new ID is +1 the highest ID
    """
    if not transactions:
        return 1
    return max(t["id"] for t in transactions) + 1

def create_transaction(transaction_id, date, amount, category, note=""):
    """Build transaction dictionary from validated values"""
    return {
        "id": transaction_id,
        "date": date,
        "amount": round(float(amount), 2),
        "category": category,
        "note": note.strip(),
    }

def format_transaction(transaction):
    """Return transaction as one line for display."""
    amount_text = f"{CURRENCY}{transaction['amount']:.2f}"
    return (f"#{transaction['id']}: {transaction['date']}  "
            f"{transaction['category']:<10} "
            f"{amount_text:>10}  "
            f"{transaction['note']}")

def add_transaction(data):
    """Ask user for the details of a new transaction and store it"""
    print("\n--- Add transaction ---")
    date = get_date("Date (YYYY-MM-DD, blank = today): ",
                    default=today_string())
    amount = get_amount(f"Amount ({CURRENCY}): ")
    category = get_choice("Category", CATEGORIES)
    note = input("Note (optional): ").strip()

    transaction = create_transaction(next_id(data["transactions"]),
                                     date, amount, category, note)
    data["transactions"].append(transaction)

    print(f"\n  Added {format_transaction(transaction)}")
    return transaction