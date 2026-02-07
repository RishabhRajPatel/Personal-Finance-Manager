from file_manager import load_expenses
from menu import start_menu

def main():
    expenses = load_expenses()
    start_menu(expenses)


if __name__ == "__main__":
    main()    