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

def print_transaction_table(transactions, title="Transactions"):
    """Print list of transactions as table with a total
    Args:
        transactions (list): transaction dictionaries to show.
        title (str): heading printed above the table.
    """
    print(f"\n--- {title} ---")

    if not transactions:
        print("  No transactions to show.")
        return

    header = f"  {'ID':>4}  {'Date':<10}  {'Category':<10}  {'Amount':>10}  Note"
    divider = "  " + "-" * (len(header) - 2 - len("Note") + NOTE_WIDTH)
    print(header)
    print(divider)

    for t in transactions:
        amount_text = f"{CURRENCY}{t['amount']:.2f}"
        note = t["note"]
        if len(note) > NOTE_WIDTH:
            note = note[:NOTE_WIDTH - 3] + "..."
        print(f"  {t['id']:>4}  {t['date']:<10}  {t['category']:<10}  "
              f"{amount_text:>10}  {note}")

    total = sum(t["amount"] for t in transactions)
    print(divider)
    print(f"  {len(transactions)} transaction(s), total {CURRENCY}{total:.2f}")

def view_all_transactions(data):
    """Show stored transaction in the order added"""
    print_transaction_table(data["transactions"], "All transactions")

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