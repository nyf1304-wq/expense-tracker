"""
Creating and managing individual transactions
"""

from validation import get_amount, get_choice, get_date, today_string

CATEGORIES = ("Food", "Transport", "Bills", "Fun", "Other")
CURRENCY = "£"

def next_id(transactions):
    """
    Return the next unused transaction ID.
    IDs not reused, so new ID is +1 the highest ID
    """
    pass

def create_transaction(transaction_id, date, amount, category, note=""):
    """Build transaction dictionary from validated values"""
    pass

def format_transaction(transaction):
    """Return transaction as one line for display."""
    pass

def add_transaction(data):
    """Ask user for the details of a new transaction and store it"""
    pass