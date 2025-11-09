# summary.py
from income import get_total_income
from expense import get_total_expense

def show_summary(data):
    total_income = get_total_income(data)
    total_expense = get_total_expense(data)
    print(f"Total Income: {total_income}")
    print(f"Total Expense: {total_expense}")
    print(f"Savings: {total_income - total_expense}")
