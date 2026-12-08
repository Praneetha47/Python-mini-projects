import csv
import os
from datetime import date

FILE = "expenses.csv"

def add_expense(category, amount):
    file_exists = os.path.exists(FILE)
    with open(FILE, "a", newline="") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["Date", "Category", "Amount"])
        writer.writerow([date.today().isoformat(), category, f"{amount:.2f}"])

def view_total():
    if not os.path.exists(FILE):
        print("No expenses recorded yet.")
        return
    total = 0.0
    with open(FILE, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            total += float(row["Amount"])
            print(f"{row['Date']} | {row['Category']} | ${row['Amount']}")
    print(f"Total Spent: ${total:.2f}")

if __name__ == "__main__":
    action = input("(A)dd expense or (V)iew summary? ").strip().lower()
    if action == "a":
        cat = input("Category (e.g., Food, Travel): ")
        amt = float(input("Amount: "))
        add_expense(cat, amt)
        print("Saved.")
    elif action == "v":
        view_total()
