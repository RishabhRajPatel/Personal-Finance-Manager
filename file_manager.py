import csv
import os
from expense import Expense

FILENAME = "data/expenses.csv"




def save_expenses(expenses):


    os.makedirs("data", exist_ok=True)
    print("Saving to:", FILENAME) 

    with open(FILENAME, "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(["Date", "Category", "Amount", "Description"])

        for expense in expenses:
            writer.writerow(expense.to_list())


def load_expenses():
    expenses = []

    try:
        with open(FILENAME, "r") as file:
            reader = csv.reader(file)
            next(reader, None)

            for row in reader:
                if len(row) == 4:
                    date, category, amount, description = row
                    expenses.append(Expense(amount, category, date, description))

    except FileNotFoundError:
        pass

    return expenses
