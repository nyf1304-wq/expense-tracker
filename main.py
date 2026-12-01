APP_TITLE = "PERSONAL EXPENSE & BUDGET TRACKER"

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

def show_banner():
    line = "=" * 40
    print(line)
    print(APP_TITLE.center(40))
    print(line)

def show_menu():
    print()
    for key, description in MENU_OPTIONS.items():
        print(f" {key}. {description}")

def main():
    show_banner()
    show_menu()
    print("\nGoodbye!")

if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\n\nProgram closed by user. Goodbye!")