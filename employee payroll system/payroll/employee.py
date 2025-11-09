from datetime import datetime

class Employee:
    def __init__(self, emp_id, name, dob):
        self.emp_id = emp_id
        self.name = name
        self.dob = dob

    def age(self):
        birth_date = datetime.strptime(self.dob, "%Y-%m-%d")
        today = datetime.today()
        return today.year - birth_date.year - ((today.month, today.day) < (birth_date.month, birth_date.day))
