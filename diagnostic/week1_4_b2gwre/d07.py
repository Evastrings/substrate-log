"""Bank Account Class"""


class BankAccount():
    def __init__(self, balance):
        if balance < 0:
            raise ValueError("Balance cannot be negative")
        self.balance = balance

    def withdraw(self, amount):
        if (amount < 0):
            raise ValueError("Cannot withdraw negative amount")
        
        if (self.balance - amount) < 0:
            raise ValueError("Cannot withdraw more than balance")
        self.balance -= amount

    def deposit(self, amount):
        if amount < 0:
            raise ValueError("Cannot deposit negative amount")
        self.balance += amount


try:
    my_fund = BankAccount(5000)
except ValueError as e:
    print(f"Transaction Failed: {e}")

print(my_fund.balance)

try:
    my_fund.withdraw(6000)
except ValueError as e:
    print(f"Transaction Failed: {e}")

print(my_fund.balance)

try:
    my_fund.deposit(10000)
except ValueError as e:
    print(f"Transaction Failed: {e}")

print(my_fund.balance)

try:
    my_fund.deposit(-100)
except ValueError as e:
    print(f"Transaction Failed: {e}")

print(my_fund.balance)

try:
    ng_funds = BankAccount(-500)
except ValueError as e:
    print(f"Transaction Failed: {e}")
