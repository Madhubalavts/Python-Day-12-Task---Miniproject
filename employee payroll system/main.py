# main.py (outside the package)

from payroll.employee import Employee
from payroll.salary import Salary
from payroll.payslip import Payslip

emp = Employee(1, "Alice", "1990-05-15")
sal = Salary(60000, allowances=5000, deductions=2000)
payslip = Payslip(emp, sal)

print(payslip.generate())
