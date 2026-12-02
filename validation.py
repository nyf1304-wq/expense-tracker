"""
Input helpers
"""

import math
from datetime import date, datetime

DATE_FORMAT = "%Y-%m-%d"
MAX_AMOUNT = 1_000_000


def is_valid_date(text):
    """Return True if real date in YYYY-MM-DD format
    Dates like 2026-02-30 are also rejected.
    """
    pass

def get_non_empty(prompt, default=None):
    """Ask for text no blanks.
    
    Args:
        prompt (str): message shown to user.
        default (str | None): returned if user presses Enter.

    Returns:
        str: the text entered
    """
    pass

def get_float(prompt, min_value=None, max_value=None, default=None):
    """Ask for num in range optional

    Args:
        prompt (str): message shown to user
        min_value (float | None): min allowed value
        max_value (float | None): max allowed value
        default (float | None): returned if user presses Enter

    Returns:
        float: number entered rounded to 2 decimal
    """
    pass

def get_amount(prompt, default=None):
    """Ask for a money amount +ive and below MAX_AMOUNT."""
    pass

def get_int(prompt, min_value=None, max_value=None):
    """Ask for whole number within an optional range.

    Returns:
        int: number entered
    """
    pass

def get_date(prompt, default=None, allow_future=False):
    """Ask for a date in YYYY-MM-DD format.

    Args:
        prompt (str): message shown to user
        default (str | None): returned if user presses Enter,
        allow_future (bool): if False, dates after today are rejected,
            because an expense cannot have happened yet.

    Returns:
        str: the date as a YYYY-MM-DD string.
    """
    pass

def get_choice(prompt, options, default=None):
    """Ask user to pick one item from a list of options

    Args:
        prompt (str): message shown to user
        options (list | tuple): allowed values
        default (str | None): returned if user presses Enter

    Returns:
        str: the matching option
    """
    pass

def get_yes_no(prompt):
    """Ask a yes/no question. Returns True for yes, False for no."""
    pass

def today_string():
    """Return today's date as a YYYY-MM-DD string."""
    pass