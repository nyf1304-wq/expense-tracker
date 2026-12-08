"""
Creating and managing individual transactions
"""

from validation import (get_amount, get_choice, get_date, get_int,
                        get_yes_no, today_string)

CATEGORIES = ("Food", "Transport", "Bills", "Fun", "Other")
CURRENCY = "$"

def next_id(transactions):
    """
    Return the next unused transaction ID.
    IDs not reused, so new ID is +1 the highest ID
    """
    if not transactions:
        return 1
    return max(t["id"] for t in transactions) + 1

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
    divider = "  ----"
    print(header)
    print(divider)

    for t in transactions:
        amount_text = f"{CURRENCY}{t['amount']:.2f}"
        print(f"  {t['id']:>4}  {t['date']:<10}  {t['category']:<10}  "
              f"{amount_text:>10}  {t['note']}")

    total = sum(t["amount"] for t in transactions)
    print(divider)
    print(f"  {len(transactions)} transaction, total {CURRENCY}{total:.2f}")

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

    transaction = {
        "id": next_id(data["transactions"]),
        "date": date,
        "amount": amount,
        "category": category,
        "note": note,
    }
    data["transactions"].append(transaction)

    print(f"\n  Added {format_transaction(transaction)}")
    return transaction

def find_transaction_by_id(transactions, transaction_id):
    """Return transaction"""
    for transaction in transactions:
        if transaction["id"] == transaction_id:
            return transaction
    return None

def ask_for_transaction(transactions, action):
    """Ask for transaction ID and return matching transaction
    """
    transaction_id = get_int(f"Enter the ID of the transaction to {action}: ",
                             min_value=1)
    transaction = find_transaction_by_id(transactions, transaction_id)
    if transaction is None:
        note = input(f"Note [{transaction['note']}]: ").strip()
        if note:
            transaction["note"] = note
    return transaction

def edit_transaction(data):
    transaction = ask_for_transaction(data["transactions"], "edit")
    if transaction is None:
        return

    print(f"\n  Editing {format_transaction(transaction)}")
    print("  Press Enter to keep the current value shown in brackets.")

    transaction["date"] = get_date(f"Date [{transaction['date']}]: ",
                                   default=transaction["date"])
    transaction["amount"] = get_amount(
        f"Amount [{CURRENCY}{transaction['amount']:.2f}]: ",
        default=transaction["amount"])
    transaction["category"] = get_choice(
        f"Category (now {transaction['category']})", CATEGORIES,
        default=transaction["category"])

    note = input(f"Note [{transaction['note']}] (type - to clear): ").strip()
    if note == "-":
        transaction["note"] = ""
    elif note:
        transaction["note"] = note

    print(f"\n  Updated {format_transaction(transaction)}")

def delete_transaction(data):
    """Delete transaction"""
    transaction = ask_for_transaction(data["transactions"], "delete")
    if transaction is None:
        return

    print(f"\n  {format_transaction(transaction)}")
    if get_yes_no("Are you sure you want to delete this transaction?"):
        data["transactions"].remove(transaction)
        print("  Transaction deleted.")
    else:
        print("  Delete cancelled.")

def edit_or_delete_transaction(data):
    """Menu option"""
    if not data["transactions"]:
        print("\n  There are no transactions to edit or delete yet.")
        return

    print("\nEdit / delete transaction")
    print(" 1. Edit transaction")
    print(" 2. Delete transaction")
    print(" 0. Back to main menu")
    choice = get_int("Choose an option (0-2): ", min_value=0, max_value=2)

    if choice == 1:
        edit_transaction(data)
    elif choice == 2:
        delete_transaction(data)

def get_date_value(transaction):
    return transaction["date"]

def get_amount_value(transaction):
    return transaction["amount"]

def get_category_value(transaction):
    return transaction["category"]

def sort_transactions(data):
    """Show transactions sorted by date, amount or category"""
    if not data["transactions"]:
        print("\n  There are no transactions to sort yet.")
        return

    print("\n--- Sort transactions ---")
    print(" 1. By date")
    print(" 2. By amount")
    print(" 3. By category")
    field_choice = get_int("Sort by (1-3): ", min_value=1, max_value=3)

    if field_choice == 1:
        field, sort_key = "date", get_date_value
    elif field_choice == 2:
        field, sort_key = "amount", get_amount_value
    else:
        field, sort_key = "category", get_category_value

    print(" 1. Ascending (oldest / smallest / A first)")
    print(" 2. Descending (newest / largest / Z first)")
    order_choice = get_int("Order (1-2): ", min_value=1, max_value=2)
    descending = order_choice == 2

    sorted_list = sorted(data["transactions"],
                         key=sort_key, reverse=descending)

    direction = "descending" if descending else "ascending"
    print_transaction_table(sorted_list, f"Sorted by {field} ({direction})")