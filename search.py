def search_expenses(expenses):
    keyword =input("Enter Category or description to search:").lower()

    results =[
        e for e in expenses
        if keyword in e.category.lower() or keyword in e.description.lower()

    ]
    print("\n=== SEARCH RESULTS ===")

    if not results:
        print("No matching expenses found\n")
        return
    
    for r in results:
        print(r)

    print()    