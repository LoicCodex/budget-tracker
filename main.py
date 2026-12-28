import json
from pathlib import Path

FILE = Path("expenses.json")


def load_expenses():
    if FILE.exists():
        with open(FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


def save_expenses(expenses):
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(expenses, f, ensure_ascii=False, indent=2)


def ask_expense():
    while True:
        try:
            text = input("Amount of the expense (in €): ")
            amount = float(text.replace(",", "."))
            if amount <= 0:
                print("The amount must be positive.")
                continue
            break
        except ValueError:
            print("Invalid amount, enter a number (e.g. 12.50).")
    category = input("Category (e.g. groceries, transport): ").strip().lower()
    return {"amount": amount, "category": category}


def show_total(expenses):
    total = sum(e["amount"] for e in expenses)
    print(f"Total: €{total:.2f} ({len(expenses)} expenses)")


def total_by_category(expenses):
    totals = {}
    for e in expenses:
        totals[e["category"]] = totals.get(e["category"], 0) + e["amount"]
    return totals


def show_summary(expenses):
    if not expenses:
        print("No expenses recorded.")
        return
    print("\nTotal by category:")
    for category, total in sorted(total_by_category(expenses).items()):
        print(f"  {category}: €{total:.2f}")
    show_total(expenses)


def main():
    expenses = load_expenses()
    while True:
        print("\n1. Add an expense")
        print("2. See the summary")
        print("3. Quit")
        choice = input("Your choice: ").strip()
        if choice == "1":
            expenses.append(ask_expense())
            save_expenses(expenses)
            print("Expense saved.")
        elif choice == "2":
            show_summary(expenses)
        elif choice == "3":
            print("See you soon!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
