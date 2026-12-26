def ask_expense():
    amount = float(input("Amount of the expense (in €): "))
    category = input("Category (e.g. groceries, transport): ")
    return amount, category


amount, category = ask_expense()
print(f"Expense saved: €{amount:.2f} in {category}")
