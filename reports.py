#Reports -> Calculation
# Total,Average ,Category wise


def total_expense(expenses):
    return sum(e.amount for e in expenses)

def average_expense(expenses):
    if not expenses:
        return 0
    return total_expense(expenses) / len(expenses)

def category_summary(expenses):
    summary = {}

    for e in expenses:
        summary[e.category] = summary.get(e.category, 0)+ e.amount

    return summary    


# monthly report module

def monthly_report(expenses):
    month =input("Enter month (YYYY-MM):")

    #filtered = [e for e in expenses if e.date.startswich(month)]
    filtered = [e for e in expenses if e.date.startswith(month)]

    if not filtered:
        print("No date for this month\n")
        return
    
    total =sum(e.amount for e in filtered)

    print(f"\nTotal expense for {month} = ₹{total}\n")

    for e in filtered:
        print(e)

