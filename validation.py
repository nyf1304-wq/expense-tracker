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
    try:
        datetime.strptime(text, DATE_FORMAT)
        return True
    except (ValueError, TypeError):
        return False

def get_non_empty(prompt, default=None):
    """Ask for text no blanks.
    
    Args:
        prompt (str): message shown to user.
        default (str | None): returned if user presses Enter.

    Returns:
        str: the text entered
    """
    while True:
        text = input(prompt).strip()
        if text:
            returns text
        if default is not None:
            return default
        print("  Error: this field cannot be empty. Try again.")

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
    while True:
        text = input(prompt).strip()

        if not text and default is not None:
            return default

        try:
            value = float(text)
        except ValueError:
            print("  Error: please enter a number (e.g. 12.50). Try again.")
            continue

        if math.isnan(value) or math.isinf(value):
            print("  Error: please enter a normal number. Try again.")
        elif min_value is not None and value < min_value:
            print(f"  Error: the value must be at least {min_value}. Try again.")
        elif max_value is not None and value > max_value:
            print(f"  Error: the value must be at most {max_value}. Try again.")
        else:
            return round(value, 2)

def get_amount(prompt, default=None):
    """Ask for a money amount +ive and below MAX_AMOUNT."""
    return get_float(prompt, min_value=0.01, max_value=MAX_AMOUNT,
                     default=default)

def get_int(prompt, min_value=None, max_value=None):
    """Ask for whole number within an optional range.

    Returns:
        int: number entered
    """
    while True:
        text = input(prompt).strip()
        try:
            value = int(text)
        except ValueError:
            print("  Error: please enter a whole number. Try again.")
            continue

        if min_value is not None and value < min_value:
            print(f"  Error: the number must be at least {min_value}. Try again.")
        elif max_value is not None and value > max_value:
            print(f"  Error: the number must be at most {max_value}. Try again.")
        else:
            return value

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
    while True:
        text = input(prompt).strip()

        if not text and default is not None:
            return default

        if not is_valid_date(text):
            print("  Error: invalid date. Use YYYY-MM-DD, e.g. 2026-12-01.")
            continue

        if not allow_future and text > today_string():
            # ISO dates compare correctly as strings.
            print("  Error: the date cannot be in the future. Try again.")
            continue

        return text

def get_choice(prompt, options, default=None):
    """Ask user to pick one item from a list of options

    Args:
        prompt (str): message shown to user
        options (list | tuple): allowed values
        default (str | None): returned if user presses Enter

    Returns:
        str: the matching option
    """
    lookup = {option.lower(): option for option in options}

    while True:
        text = input(f"{prompt} [{', '.join(options)}]: ").strip()

        if not text and default is not None:
            return default

        if text.lower() in lookup:
            return lookup[text.lower()]

        print(f"  Error: '{text}' is not a valid option. Try again.")

def get_yes_no(prompt):
    """Ask a yes/no question. Returns True for yes, False for no."""
    while True:
        text = input(f"{prompt} (y/n): ").strip().lower()
        if text in ("y", "yes"):
            return True
        if text in ("n", "no"):
            return False
        print("  Error: please type y or n.")

def today_string():
    """Return today's date as a YYYY-MM-DD string."""
    return date.today().strftime(DATE_FORMAT)