import json
import os

FILENAME = "expenses.json"

# Load expenses from JSON
def load_expenses():
    if not os.path.exists(FILENAME):
        return []
    with open(FILENAME, "r") as file:
        return json.load(file)

# Save expenses to JSON
def save_expenses(expenses):
    with open(FILENAME, "w") as file:
        json.dump(expenses, file, indent=4)

# Add new expense
def add_expense(expenses):
    name = input("Enter expense name: ")
    amount = float(input("Enter amount: "))
    category = input("Enter category: ")
    expenses.append({"name": name, "amount": amount, "category": category})
    save_expenses(expenses)
    print("Expense added successfully!\n")

# View all expenses
def view_expenses(expenses):
    if not expenses:
        print("No expenses found.\n")
        return
    print("\nExpenses:")
    for i, exp in enumerate(expenses, start=1):
        print(f"{i}. {exp['name']} - {exp['amount']} - {exp['category']}")
    print("")

# Main menu
def main():
    expenses = load_expenses()
    while True:
        print("Expense Tracker Menu")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice! Try again.\n")

if __name__ == "__main__":
    main()
