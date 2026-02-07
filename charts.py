# charts.py

import matplotlib.pyplot as plt


def category_chart(expenses):

    if not expenses:
        print("No data to plot\n")
        return

    summary = {}

    for e in expenses:
        summary[e.category] = summary.get(e.category, 0) + e.amount

    categories = list(summary.keys())
    amounts = list(summary.values())

    plt.figure(figsize=(6, 6))
    plt.pie(amounts, labels=categories, autopct='%1.1f%%')

    plt.title("Expense Distribution by Category")

    plt.show()
