class Employee_salary:
    def __init__(self, name, balance, monthly_salary):
        self.name = name
        self._balance = balance
        self.__monthly_salary = monthly_salary
        self.__transaction_history = []

    # Method to credit salary
    def credit(self, amount):
        if amount > 0:
            self._balance += amount
            self.__transaction_history.append(f"Deposited: ₹{amount}")
            print(f"Deposited ₹{amount}. New balance: ₹{self._balance}")
        else:
            print("Deposited amount must be greater than zero.")

    # Method to calculate monthly tax based on new tax slabs
    def calculate_monthly_tax(self):
        annual_salary = self.__monthly_salary * 12
        tax = 0

        # Apply tax slabs
        if annual_salary <= 250000:
            tax = 0
        elif 250000 < annual_salary <= 300000:
            tax = 0.05 * (annual_salary - 250000)
        elif 300000 < annual_salary <= 500000:
            tax = 0.05 * (300000 - 250000) + 0.05 * (annual_salary - 300000)
        elif 500000 < annual_salary <= 600000:
            tax = 0.05 * (300000 - 250000) + 0.05 * (500000 - 300000) + 0.20 * (annual_salary - 500000)
        elif 600000 < annual_salary <= 900000:
            tax = 0.05 * (300000 - 250000) + 0.05 * (500000 - 300000) + 0.20 * (600000 - 500000) + 0.20 * (annual_salary - 600000)
        elif 900000 < annual_salary <= 1000000:
            tax = (0.05 * (300000 - 250000) + 0.05 * (500000 - 300000) + 
                   0.20 * (600000 - 500000) + 0.20 * (900000 - 600000) + 
                   0.20 * (annual_salary - 900000))
        elif 1000000 < annual_salary <= 1200000:
            tax = (0.05 * (300000 - 250000) + 0.05 * (500000 - 300000) + 
                   0.20 * (600000 - 500000) + 0.20 * (900000 - 600000) + 
                   0.15 * (1200000 - 1000000) + 0.30 * (annual_salary - 1200000))
        elif 1200000 < annual_salary <= 1500000:
            tax = (0.05 * (300000 - 250000) + 0.05 * (500000 - 300000) + 
                   0.20 * (600000 - 500000) + 0.20 * (900000 - 600000) + 
                   0.15 * (1200000 - 1000000) + 0.30 * (annual_salary - 1200000))
        else:
            tax = (0.05 * (300000 - 250000) + 0.05 * (500000 - 300000) + 
                   0.20 * (600000 - 500000) + 0.20 * (900000 - 600000) + 
                   0.15 * (1200000 - 1000000) + 0.30 * (1500000 - 1200000) + 
                   0.30 * (annual_salary - 1500000))
        
        monthly_tax = tax / 12

        print(f"Employee: {self.name}")
        print(f"Monthly Salary: ₹{self.__monthly_salary}")
        print(f"Annual Salary: ₹{annual_salary}")
        print(f"Monthly Tax Deducted: ₹{monthly_tax:.2f}")
        print(f"Net Monthly Salary after Tax: ₹{self.__monthly_salary - monthly_tax:.2f}")

    # Private method to get monthly salary
    def __get_monthly_salary(self):
        return self.__monthly_salary

    # Method to get balance
    def _get_balance(self):
        return self._balance

    # Private method to show transaction history
    def __show_transaction_history(self):
        print("Transaction history:")
        for transaction in self.__transaction_history:
            print(transaction)

    # Public method to view transaction history
    def view_transaction_history(self):
        self.__show_transaction_history()

# Test the updated class
my_emp = Employee_salary("Kaushik", 15000, 1000000)  # Monthly salary: ₹90,000
my_emp.credit(1000000)
my_emp.calculate_monthly_tax()
