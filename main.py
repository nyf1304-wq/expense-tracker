"""
Shows the main menu and passes user choice to correct feature
"""
from storage import load_data, save_data
from transactions import (add_transaction, edit_or_delete_transaction,
                          sort_transactions, view_all_transactions)
from validation import get_yes_no
from reports import show_monthly_summary

APP_TITLE = "PERSONAL EXPENSE and BUDGET TRACKER"

# Menu options shown to the user
MENU_OPTIONS = {
    "1": "Add transaction",
    "2": "View all transactions",
    "3": "Edit / delete transaction",
    "4": "Sort transactions",
    "5": "Monthly summary",
    "6": "Show chart",
    "0": "Save and exit",
}

MENU_ACTIONS = {
    "1": add_transaction,
    "2": view_all_transactions,
    "3": edit_or_delete_transaction,
    "4": sort_transactions,
    "5": show_monthly_summary,
}

def show_banner():
    """Print program title"""
    line = "=" * 40
    print(line)
    print(APP_TITLE.center(40))
    print(line)

def show_menu():
    """Print main menu"""
    print()
    for key, description in MENU_OPTIONS.items():
        print(f" {key}. {description}")

def get_menu_choice():
    """Ask user for a menu option until valid"""
    while True:
        choice = input("\nChoose an option (0-6): ").strip()
        if choice in MENU_OPTIONS:
            return choice
        print("  Error: please enter a number from 0 to 6.")

def feature_not_ready(name):
    """Placeholder for menu options so far"""
    print(f"  '{name}' to be added.")

def save_and_exit(data):
    """Save data before exiting"""
    if save_data(data):
        return True
    return get_yes_no("Saving failed. Exit anyway and lose your changes?")

def handle_choice(choice, data):
    """Run feature that matches user menu choice"""
    if choice == "0":
        return not save_and_exit(data)

    action = MENU_ACTIONS.get(choice)
    if action is None:
        feature_not_ready(MENU_OPTIONS[choice])
    else:
        action(data)
    return True

def main():
    """Start program"""
    show_banner()
    data = load_data()

    running = True
    while running:
        show_menu()
        choice = get_menu_choice()
        running = handle_choice(choice, data)

if __name__ == "__main__":
    main()