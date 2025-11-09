import json
from datetime import datetime
import os

DATA_FILE = "finance_data.json"

# ------------------------------
# Load existing data or start fresh
# ------------------------------
def load_from_file():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return {"transactions": []}

# ------------------------------
# Save data to JSON file
# ------------------------------
def save_to_file(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)
    print("Data saved successfully!")

# ------------------------------
# Add Income
# ------------------------------
def add_income(amount, description):
    data = load_from_file()
    transaction = {
        "type": "income",
        "amount": amount,
        "description": description,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    data["transactions"].append(transaction)
    save_to_file(data)
    print(f"Income of ${amount:.2f} added!")

# ------------------------------
# Add Expense
# ------------------------------
def add_expense(amount, description):
    data = load_from_file()
    transaction = {
        "type": "expense",
        "amount": amount,
        "description": description,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    data["transactions"].append(transaction)
    save_to_file(data)
    print(f"Expense of ${amount:.2f} added!")

# ------------------------------
# Get Current Balance
# ------------------------------
def get_balance():
    data = load_from_file()
    income = sum(t["amount"] for t in data["transactions"] if t["type"] == "income")
    expenses = sum(t["amount"] for t in data["transactions"] if t["type"] == "expense")
    balance = income - expenses
    return balance

# ------------------------------
# Display Transaction History
# ------------------------------
def show_transactions():
    data = load_from_file()
    if not data["transactions"]:
        print("No transactions found.")
        return
    print("\n=== Transaction History ===")
    for t in data["transactions"]:
        print(f"{t['date']} | {t['type'].capitalize()} | ${t['amount']:.2f} | {t['description']}")
    print("============================")
