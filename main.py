"""
Shows the main menu and passes user choice to correct feature
"""

APP_TITLE = "PERSONAL EXPENSE & BUDGET TRACKER"

# Menu options shown to the user
MENU_OPTIONS = {
    "1": "Add transaction",
    "2": "View all transactions",
    "3": "Edit / delete transaction",
    "4": "Sort transactions",
    "5": "Search transactions",
    "6": "Monthly summary",
    "7": "Set budgets",
    "8": "Show charts",
    "9": "Import / export CSV",
    "0": "Save and exit",
}

def create_empty_data():
    """Return empty application state"""
    return {"transactions": [], "budgets": {}}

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
    """Ask user for a menu option until valid

    Returns:
        str: a key from MENU_OPTIONS
    """
    while True:
        choice = input("\nChoose an option (0-9): ").strip()
        if choice in MENU_OPTIONS:
            return choice
        print("  Error: please enter a number from 0 to 9.")

def feature_not_ready(name):
    """Placeholder for menu options so far"""
    print(f"  '{name}' to be added.")

def handle_choice(choice, data):
    """Run feature that matches user menu choice.

    Args:
        choice (str): a valid key from MENU_OPTIONS.
        data (dict): the application state.

    Returns:
        bool: False if the user chose to exit, otherwise True.
    """
    if choice == "0":
        return False

    feature_not_ready(MENU_OPTIONS[choice])
    return True

def main():
    """Start program"""
    data = create_empty_data()
    show_banner()

    running = True
    while running:
        show_menu()
        choice = get_menu_choice()
        running = handle_choice(choice, data)

    print("\nGoodbye!")

if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        # Ctrl+C (or Ctrl+D / Ctrl+Z) should close the program cleanly,
        # not show a traceback.
        print("\n\nProgram closed by user. Goodbye!")