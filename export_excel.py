# export_excel.py

from openpyxl import Workbook


def export_to_excel(expenses):

    wb = Workbook()
    ws = wb.active
    ws.title = "Expenses"

    ws.append(["Date", "Category", "Amount", "Description"])

    for e in expenses:
        ws.append([e.date, e.category, e.amount, e.description])

    wb.save("data/expenses.xlsx")

    print("✅ Exported to data/expenses.xlsx\n")
