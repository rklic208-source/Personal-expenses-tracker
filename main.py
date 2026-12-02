
import csv
import os
from datetime import date

from visualization import visualization_menu


# Keep the CSV file in the same folder as this Python file
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_NAME = os.path.join(BASE_DIR, "expenses.csv")

FIELDNAMES = ["ID", "Date", "Category", "Amount", "Description"]


# Create CSV file if it does not exist
def create_file():
    if not os.path.exists(FILE_NAME) or os.path.getsize(FILE_NAME) == 0:
        with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(FIELDNAMES)


# Read all expenses
def read_expenses():
    create_file()

    with open(FILE_NAME, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        expenses = list(reader)

    return expenses


# Add a new expense
def add_expense():
    print("\n--- ADD NEW EXPENSE ---")

    category = input("Enter category (Food/Travel/Shopping): ").strip()

    if not category:
        print("Category cannot be empty!")
        return

    try:
        amount = float(input("Enter amount (Rs.): "))

        if amount <= 0:
            print("Amount must be greater than zero!")
            return

    except ValueError:
        print("Please enter a valid amount!")
        return

    description = input("Enter description: ").strip()
    expense_date = str(date.today())

    expenses = read_expenses()

    # Find the next available ID
    existing_ids = []

    for expense in expenses:
        try:
            existing_ids.append(int(expense["ID"]))
        except (ValueError, KeyError, TypeError):
            continue

    expense_id = max(existing_ids, default=0) + 1

    with open(FILE_NAME, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([
            expense_id,
            expense_date,
            category,
            amount,
            description
        ])

    print("Expense added successfully!")


# View all expenses
def view_expenses():
    print("\n--- ALL EXPENSES ---")

    expenses = read_expenses()

    if not expenses:
        print("No expenses found!")
        return

    for expense in expenses:
        print("\n------------------------------")
        print("ID:", expense.get("ID", ""))
        print("Date:", expense.get("Date", ""))
        print("Category:", expense.get("Category", ""))
        print("Amount: Rs.", expense.get("Amount", ""))
        print("Description:", expense.get("Description", ""))

    print("------------------------------")


# Calculate total expenses
def total_expenses():
    expenses = read_expenses()
    total = 0

    for expense in expenses:
        try:
            total += float(expense["Amount"])
        except (ValueError, KeyError, TypeError):
            continue

    print(f"\nTotal Expenses: Rs. {total:.2f}")


# Search expenses by category
def search_expense():
    category = input("\nEnter category to search: ").strip().lower()

    expenses = read_expenses()
    found = False

    for expense in expenses:
        if expense.get("Category", "").strip().lower() == category:
            print("\n------------------------------")
            print("ID:", expense["ID"])
            print("Date:", expense["Date"])
            print("Category:", expense["Category"])
            print("Amount: Rs.", expense["Amount"])
            print("Description:", expense["Description"])
            found = True

    if not found:
        print("No expenses found in this category!")


# Delete an expense using its ID
def delete_expense():
    expenses = read_expenses()

    if not expenses:
        print("No expenses available to delete!")
        return

    view_expenses()

    expense_id = input("\nEnter expense ID to delete: ").strip()

    updated_expenses = [
        expense for expense in expenses
        if expense.get("ID", "").strip() != expense_id
    ]

    if len(updated_expenses) == len(expenses):
        print("Expense ID not found!")
        return

    with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(updated_expenses)

    print("Expense deleted successfully!")


# Main menu
def main():
    create_file()

    while True:
        print("\n================================")
        print("     PERSONAL EXPENSE TRACKER")
        print("================================")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Total Expenses")
        print("4. Search by Category")
        print("5. Delete Expense")
        print("6. Visualize Expenses")
        print("7. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            total_expenses()

        elif choice == "4":
            search_expense()

        elif choice == "5":
            delete_expense()

        elif choice == "6":
            visualization_menu()

        elif choice == "7":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice! Please try again.")


# Run the program
if __name__ == "__main__":
    main()
