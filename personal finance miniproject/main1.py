# __main__.py
from income import add_income
from expense import add_expense
from summary import show_summary

if __name__ == "__main__":
    # Example data structure
    data = {'income': [], 'expenses': []}
    # Add values for demo
    add_income(data, 1000, 'Job')
    add_expense(data, 200, 'Food')
    show_summary(data)
