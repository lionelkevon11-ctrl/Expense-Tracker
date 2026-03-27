import json
import os
import datetime

def load_expenses(path):
    if not os.path.exists(path):
        return []
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def save_expenses(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def nice_date(ts=None):
    return datetime.datetime.fromisoformat(ts).strftime("%Y-%m-%d %H:%M") if ts else datetime.datetime.now().isoformat()

def print_line():
    print("=" * 52)

def show_expenses(expenses):
    if not expenses:
        print("No expense records found yet. You can add one now.")
        return
    print_line()
    print(f"{'ID':>3}  {'Date':19}  {'Category':12}  {'Description':20}  {'Amount':>8}")
    print_line()
    for e in sorted(expenses, key=lambda x: x["date"], reverse=True):
        print(f"{e['id']:>3}  {e['date'][:16]:19}  {e['category'][:12]:12}  {e['note'][:20]:20}  ${e['amount']:>7.2f}")
    print_line()

def input_float(prompt):
    while True:
        value = input(prompt).strip()
        try:
            amount = float(value)
            if amount < 0:
                print("Please enter a non-negative amount.")
                continue
            return amount
        except ValueError:
            print("That does not look like a valid number. Please try again.")

def input_nonempty(prompt):
    while True:
        text = input(prompt).strip()
        if text:
            return text
        print("I need a value here so we can continue.")

def add_expense(expenses):
    print("Let’s add a new expense.")
    category = input_nonempty("Category (e.g., groceries, rent, travel): ")
    note = input_nonempty("Short note/description: ")
    amount = input_float("Amount (USD): $")
    now = datetime.datetime.now().isoformat()
    next_id = max((x['id'] for x in expenses), default=0) + 1
    expenses.append({"id": next_id, "date": now, "category": category, "note": note, "amount": amount})
    print("Saved. Your expense is now tracked.")

def edit_expense(expenses):
    if not expenses:
        print("You don’t have anything to edit yet.")
        return
    show_expenses(expenses)
    try:
        target = int(input("Enter the ID of the expense you want to update: ").strip())
    except ValueError:
        print("That’s not a valid ID number.")
        return
    item = next((e for e in expenses if e['id'] == target), None)
    if not item:
        print("Could not find an expense with that ID.")
        return
    print(f"Updating ID {target}. Press enter to keep the current value.")
    new_category = input(f"Category [{item['category']}]: ").strip()
    new_note = input(f"Note [{item['note']}]: ").strip()
    new_amount = input(f"Amount [{item['amount']}]: $").strip()
    if new_category:
        item['category'] = new_category
    if new_note:
        item['note'] = new_note
    if new_amount:
        try:
            am = float(new_amount)
            if am < 0:
                print("Amount must be non-negative; keeping original value.")
            else:
                item['amount'] = am
        except ValueError:
            print("Invalid number entered; keeping the original amount.")
    item['date'] = datetime.datetime.now().isoformat()
    print("Updated successfully.")

def delete_expense(expenses):
    if not expenses:
        print("No expense to remove.")
        return
    show_expenses(expenses)
    try:
        target = int(input("Enter the ID to remove: ").strip())
    except ValueError:
        print("That’s not a valid ID.")
        return
    idx = next((i for i, e in enumerate(expenses) if e['id'] == target), None)
    if idx is None:
        print("No expense matched that ID.")
        return
    removed = expenses.pop(idx)
    print(f"Removed: {removed['category']} - {removed['note']} ${removed['amount']:.2f}")

def summary(expenses):
    if not expenses:
        print("No expenses to summarize yet.")
        return
    totals = {}
    for e in expenses:
        totals[e['category']] = totals.get(e['category'], 0) + e['amount']
    print_line()
    print("Category summary (total amount):")
    for cat, ttl in sorted(totals.items(), key=lambda x: x[1], reverse=True):
        print(f"  {cat:15}  ${ttl:,.2f}")
    print_line()
    total = sum(e['amount'] for e in expenses)
    print(f"Grand total: ${total:,.2f}")

def main():
    data_path = os.path.join(os.path.dirname(__file__), "expenses.json")
    expenses = load_expenses(data_path)
    print("Welcome to your friendly expense tracker.")
    while True:
        print("\nWhat would you like to do?")
        print("1) View all expenses")
        print("2) Add an expense")
        print("3) Edit an expense")
        print("4) Delete an expense")
        print("5) Show category summary")
        print("6) Exit")
        choice = input("Choose a number: ").strip()
        if choice == "1":
            show_expenses(expenses)
        elif choice == "2":
            add_expense(expenses)
            save_expenses(data_path, expenses)
        elif choice == "3":
            edit_expense(expenses)
            save_expenses(data_path, expenses)
        elif choice == "4":
            delete_expense(expenses)
            save_expenses(data_path, expenses)
        elif choice == "5":
            summary(expenses)
        elif choice == "6":
            save_expenses(data_path, expenses)
            print("Bye! Your changes are saved.")
            break
        else:
            print("Sorry, that choice is not recognized. Try 1-6.")

if __name__ == "__main__":
    main()
