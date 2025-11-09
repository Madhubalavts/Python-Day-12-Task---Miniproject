# expense.py
import json
def add_expense(data, amount, category):
    data['expenses'].append({'amount': amount, 'category': category})
    return data

def get_total_expense(data):
    return sum(item['amount'] for item in data['expenses'])
