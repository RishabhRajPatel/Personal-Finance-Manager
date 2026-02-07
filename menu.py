# menu.py

from expense import Expense
from file_manager import save_expenses
from reports import total_expense, average_expense, category_summary
from utils import get_float_input, get_non_empty

from search import search_expenses
from backup import backup_data
from export_excel import export_to_excel
from charts import category_chart
from reports import monthly_report



# -------------------------
# Add Expense
# -------------------------
def add_expense(expenses):
    print("\n=== ADD NEW EXPENSE ===")

    amount = get_float_input("Amount: ")
    category = get_non_empty("Category: ")
    date = get_non_empty("Date (YYYY-MM-DD): ")
    description = get_non_empty("Description: ")

    expense = Expense(amount, category, date, description)
    expenses.append(expense)

    save_expenses(expenses)

    print("✅ Expense added successfully!\n")


# -------------------------
# View Expenses
# -------------------------
def view_expenses(expenses):
    print("\n=== ALL EXPENSES ===")

    if not expenses:
        print("No expenses found\n")
        return

    for e in expenses:
        print(e)

    print()


# -------------------------
# Reports
# -------------------------
def show_report(expenses):
    print("\n=== REPORT ===")

    if not expenses:
        print("No data available\n")
        return

    print(f"Total Expense: ₹{total_expense(expenses)}")
    print(f"Average Expense: ₹{average_expense(expenses)}")

    print("\nCategory Wise Summary:")
    summary = category_summary(expenses)

    for cat, amt in summary.items():
        print(f"{cat} → ₹{amt}")

    print()


# -------------------------
# Main Menu Loop
# -------------------------
def start_menu(expenses):

    while True:
        print("""
============================
 PERSONAL FINANCE MANAGER
============================

1. Add Expense
2. View Expenses
3. Report
4. Search
5. Monthly Report
6. Backup
7. Export Excel
8. Charts
9. Exit
""")

        choice = input("Enter choice: ")   # ✅ loop ke andar

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            view_expenses(expenses)

        elif choice == "3":
            show_report(expenses)

        elif choice == "4":
            search_expenses(expenses)

        elif choice == "5":
            monthly_report(expenses)

        elif choice == "6":
            backup_data()

        elif choice == "7":
            export_to_excel(expenses)

        elif choice == "8":
            category_chart(expenses)

        elif choice == "9":
            print("Goodbye 👋")
            break   # ✅ ab 100% valid

        else:
            print("❌ Invalid choice\n")
