import csv
import os
from datetime import datetime
from collections import defaultdict

FILE_NAME = "expenses.csv"

def init_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, 'w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Type", "Category", "Amount"])

def add_entry():
    date = input("Enter date (YYYY-MM-DD): ")
    entry_type = input("Type (income/expense): ").lower()
    category = input("Category: ")
    amount = float(input("Amount: "))

    with open(FILE_NAME, 'a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([date, entry_type, category, amount])

    print("Entry added successfully!")

def monthly_summary():
    month = input("Enter month (YYYY-MM): ")
    income = 0
    expense = 0

    with open(FILE_NAME, 'r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row["Date"].startswith(month):
                if row["Type"] == "income":
                    income += float(row["Amount"])
                else:
                    expense += float(row["Amount"])

    print(f"\nSummary for {month}:")
    print(f"Total Income: {income}")
    print(f"Total Expense: {expense}")
    print(f"Net Savings: {income - expense}")

def export_summary():
    summary = defaultdict(float)

    with open(FILE_NAME, 'r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            key = row["Category"]
            summary[key] += float(row["Amount"])

    with open("summary.csv", 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["Category", "Total"])
        for k, v in summary.items():
            writer.writerow([k, v])

    print("Summary exported to summary.csv")

def menu():
    init_file()
    while True:
        print("\n1. Add Entry")
        print("2. Monthly Summary")
        print("3. Export Summary")
        print("4. Exit")

        choice = input("Choose option: ")

        if choice == '1':
            add_entry()
        elif choice == '2':
            monthly_summary()
        elif choice == '3':
            export_summary()
        elif choice == '4':
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    menu()