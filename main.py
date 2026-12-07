import csv
import os

from datetime import datetime
class Transaction:
    def __init__(self, amount, category):
        self.amount = amount
        self.category = category

    def show_details(self):
        print("Amount:", self.amount)
        print("Category:", self.category)
        
class Income(Transaction):
    def show_details(self):
        print("Income Transaction")
        super().show_details()
        
class Expense(Transaction):
    def show_details(self):
        print("Expense Transaction")
        super().show_details()
        
print("PERSONAL EXPENSE TRACKER")
print("=========================")

print("1. Add Income")
print("2. Add Expense")
print("3. View Transactions")
print("4. Check Balance")
print("5. Exit")
print("6. Monthly Expense Summary")

transactions = []

def save_transactions():
    with open("transactions.csv", "w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["type", "amount", "category", "date"]
        )

        writer.writeheader()
        writer.writerows(transactions)

    print("Transactions saved successfully!")
    
def load_transactions():
    if os.path.exists("transactions.csv"):
        with open("transactions.csv", "r") as file:
            reader = csv.DictReader(file)

            for row in reader:
                row["amount"] = float(row["amount"])
                transactions.append(row)

        print("Previous transactions loaded!")
    
def get_valid_amount():
    while True:
        try:
            amount = float(input("Enter amount:"))

            if amount <= 0:
                print("Amount must be positive!")
                continue

            return amount

        except ValueError:
            print("Please enter a valid number!")

def add_income():
    amount = get_valid_amount()
    category = input("Enter income source: ")

    transaction = {
        "type": "Income",
        "amount": amount,
        "category": category,
        "date": datetime.now().strftime("%Y-%m-%d")
    }

    transactions.append(transaction)
    save_transactions()

    print("Income added successfully!")

def add_expense():
    amount = get_valid_amount()
    category = input("Enter expense category: ")

    transaction = {
        "type": "Expense",
        "amount": amount,
        "category": category,
        "date": datetime.now().strftime("%Y-%m-%d")
    }

    transactions.append(transaction)
    save_transactions()

    print("Expense added successfully!")

def view_transactions():
    if len(transactions) == 0:
        print("No transactions found!")

    else:
        for t in transactions:
            print("--------------------")
            print("Type:", t["type"])
            print("Amount:", t["amount"])
            print("Category:", t["category"])

def check_balance():
    income = 0
    expense = 0

    for t in transactions:
        if t["type"] == "Income":
            income += t["amount"]
        else:
            expense += t["amount"]

    balance = income - expense

    print("Total Income:", income)
    print("Total Expenses:", expense)
    print("Remaining Balance:", balance)
def monthly_summary():
    current_month = datetime.now().strftime("%Y-%m")

    total_income = 0
    total_expense = 0

    for transaction in transactions:
        if (transaction.get("date") or"").startswith(current_month):
            if transaction["type"] == "Income":
                total_income += float(transaction["amount"])
            else:
                total_expense += float(transaction["amount"])

    print("\n--- MONTHLY SUMMARY ---")
    print("Total Income:", total_income)
    print("Total Expense:", total_expense)
    print("Remaining Balance:", total_income - total_expense)

    
load_transactions()
while True:
    choice = input("\nEnter your choice (1-6): ")

    if choice == "1":
        add_income()

    elif choice == "2":
        add_expense()

    elif choice == "3":
        view_transactions()

    elif choice == "4":
        check_balance()
        
    elif choice == "6":
        monthly_summary()

    elif choice == "5":
        print("Thank you for using Personal Expense Tracker!")
        break

    else:
        print("Invalid choice! Please try again.")


