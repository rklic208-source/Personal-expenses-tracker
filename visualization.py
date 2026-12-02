
import csv
import os
import matplotlib.pyplot as plt


# Use the same CSV file as main.py
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_NAME = os.path.join(BASE_DIR, "expenses.csv")


# Calculate category-wise expenses
def get_category_totals():
    category_totals = {}

    if not os.path.exists(FILE_NAME):
        print("Expense file not found!")
        return {}

    with open(FILE_NAME, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        for expense in reader:
            try:
                category = expense["Category"].strip()
                amount = float(expense["Amount"])

                category_totals[category] = (
                    category_totals.get(category, 0) + amount
                )

            except (ValueError, KeyError, TypeError):
                continue

    return category_totals


# Show pie chart
def show_pie_chart():
    data = get_category_totals()

    if not data:
        print("No expenses available to create a chart!")
        return

    categories = list(data.keys())
    amounts = list(data.values())

    plt.figure(figsize=(8, 6))

    plt.pie(
        amounts,
        labels=categories,
        autopct="%1.1f%%",
        startangle=90
    )

    plt.title("Expenses by Category")
    plt.axis("equal")
    plt.tight_layout()
    plt.show()


# Show bar chart
def show_bar_chart():
    data = get_category_totals()

    if not data:
        print("No expenses available to create a chart!")
        return

    categories = list(data.keys())
    amounts = list(data.values())

    plt.figure(figsize=(8, 5))

    plt.bar(categories, amounts)

    plt.title("Category-wise Expenses")
    plt.xlabel("Categories")
    plt.ylabel("Amount (Rs.)")

    plt.xticks(rotation=30)
    plt.tight_layout()
    plt.show()


# Visualization menu
def visualization_menu():
    while True:
        print("\n--- EXPENSE VISUALIZATION ---")
        print("1. Pie Chart")
        print("2. Bar Chart")
        print("3. Back to Main Menu")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            show_pie_chart()

        elif choice == "2":
            show_bar_chart()

        elif choice == "3":
            break

        else:
            print("Invalid choice! Please try again.")
