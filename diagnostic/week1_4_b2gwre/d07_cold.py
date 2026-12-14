#start 16:22
"""Write a BankAccount class with deposit, withdraw, and a balance."""

class BankAccount():
    def __init__(self, balance):
        self.balance = balance
        if balance < 0:
            raise ValueError("balance cannot be negative")

    def deposit(self, deposit_amount):
        """
        adds deposit to bank balance
        """
        if deposit_amount < 0:
            raise ValueError("cannot deposit negative amount")
        self.balance += deposit_amount

    def withdraw(self, withdawal_amount):
        """
        withdraws amouunt from bank balance
        """
        if withdawal_amount < 0:
            raise ValueError("cannot withdraw negative amount")
        if self.balance - withdawal_amount < 0:
            raise ValueError("cannot withdraw more than balance")
        self.balance -= withdawal_amount

me = BankAccount(2000)



assert me.balance == 2000, "assert balance of 2000 failed"
me.deposit(3000)
assert me.balance == 5000, "assert depositing 3000 failed"
me.withdraw(5000)
assert me.balance == 0, "assert withdrawing 5000 failed"

try:
    me_1 = BankAccount(-2000)
except ValueError as e:
    assert str(e) == ("balance cannot be negative")
else:
    raise AssertionError("BankAccount failed to raise ValueError for negative amount")


try:
    me.deposit(-10000)
except ValueError as e:
    assert str(e) == ("cannot deposit negative amount")
else:
    raise AssertionError("BankAccount failed to raise ValueError for depositing negative amount")

assert me.balance == 0, "assert depositing -10000 failed"

try:
    me.withdraw(-30000)
except ValueError as e:
    assert str(e) == ("cannot withdraw negative amount")
else:
    raise AssertionError("BankAccount failed to raise ValueError for withdrawing negative amount")

assert me.balance == 0, "assert me.withdraw(30000) failed"

try:
    me.withdraw(10000)
except ValueError as e:
    assert str(e) == ("cannot withdraw more than balance")
else:
    raise AssertionError("BankAccount failed to raise ValueError for withdrawing more than balance")

assert me.balance == 0, "assert me.withdraw(10000) failed"

print("ALL TEST PASS")
# stop 16:25

















# print(me.balance)
# me.deposit(3000)
# print(me.balance)

# me.withdraw(5000)
# print(me.balance)