import math

def calculate_tax(salary):
    # Simple example: 10% tax on gross if gross > 50000
    tax = 0
    if salary.gross() > 50000:
        tax = math.ceil(0.10 * salary.gross())
    return tax
