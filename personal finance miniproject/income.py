# income.py
import json
def add_income(data, amount, source):
    data['income'].append({'amount': amount, 'source': source})
    return data

def get_total_income(data):
    return sum(item['amount'] for item in data['income'])
