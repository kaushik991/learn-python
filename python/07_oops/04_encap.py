class Employee_salary:
    def __init__(self,name,blance,monthly_salary):
        self.name=name
        self._blance=blance
        self.__monthly_salary=monthly_salary 
        self.__transaction_history=[]

        # method to creadit salary...

    def credit(self,amount):
        if amount>0:
            self._blance+=amount
            self.__transaction_history.append(f"deposited:{amount}")
            print(f"deposited{amount}.new balance:{self._blance}")
        else:
            print("deposited amount must be greater than zero")

        # method to tax dudction
    def calculate_monthly_tax(self):
        annual_salary = self.__monthly_salary * 12
        if annual_salary > 1000000:  # If annual salary exceeds ₹10,00,000
            tax = 0.30 * (annual_salary - 1000000)  # 30% on the excess amount
            monthly_tax = tax / 12  # Tax deduction on a monthly basis
            print(f"Employee: {self.name}")
            print(f"Monthly Salary: ₹{self.__monthly_salary}")
            print(f"Annual Salary: ₹{annual_salary}")
            print(f"Monthly Tax Deducted (30% on excess): ₹{monthly_tax:.2f}")
            print(f"Net Monthly Salary after Tax: ₹{self.__monthly_salary - monthly_tax:.2f}")
        else:
            print(f"Employee: {self.name}")
            print(f"Monthly Salary: ₹{self.__monthly_salary}")
            print("No tax deduction (salary less than ₹85,000 per month).")

    # Private method to get monthly salary (if needed)
    def __get_monthly_salary(self):
        return self.__monthly_salary
    def _get_blance(self):
        return self._blance
    def __show_transaction_history(self):
        print("transaction history:")
        for transaction in self.__transaction_history:
            print(transaction)
    def view_transation_history(self):
        self.__show_transaction_history


my_emp=Employee_salary("kaushik",15000,90000)
my_emp.credit(90000)
my_emp.calculate_monthly_tax()