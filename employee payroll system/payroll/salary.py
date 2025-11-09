class Salary:
    def __init__(self, basic, allowances=0, deductions=0):
        self.basic = basic
        self.allowances = allowances
        self.deductions = deductions

    def gross(self):
        return self.basic + self.allowances

    def net(self):
        return self.gross() - self.deductions
