from datetime import datetime
from .tax import calculate_tax

class Payslip:
    def __init__(self, employee, salary):
        self.employee = employee
        self.salary = salary
        self.tax = calculate_tax(salary)
        self.net_pay = salary.net() - self.tax

    def generate(self):
        return (
            f"Payslip for {self.employee.name} (ID: {self.employee.emp_id})\n"
            f"Age: {self.employee.age()}\n"
            f"Basic: {self.salary.basic}\n"
            f"Allowances: {self.salary.allowances}\n"
            f"Deductions: {self.salary.deductions}\n"
            f"Gross Pay: {self.salary.gross()}\n"
            f"Tax: {self.tax}\n"
            f"Net Pay: {self.net_pay}\n"
            f"Date: {datetime.now().strftime('%Y-%m-%d')}\n"
        )
