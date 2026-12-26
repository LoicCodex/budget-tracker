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


def main():
    expenses = load_expenses()
    expenses.append(ask_expense())
    save_expenses(expenses)
    show_total(expenses)


if __name__ == "__main__":
    main()
