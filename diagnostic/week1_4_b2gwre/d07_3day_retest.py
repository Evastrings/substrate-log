#START 19:40

# Block 1b: D07 cold re-test (20 min, no lookups)

# Write BankAccount from memory:

# The opening balance defaults to 0.
# Withdrawing exactly the balance is allowed. Withdrawing more raises an error.
# Negative deposits and negative withdrawals both raise errors.
# Error tests use try / except with an exact str(e) match, plus an else branch that fails loudly. Each error test also asserts that the balance didn't change.
# Run it before pasting, and paste the output with the code.

class BankAccount():
    def __init__(self, balance=0):
        if not isinstance(balance, (int, float)):
            raise TypeError("balance must be int or float")
        if balance < 0:
            raise ValueError("balance cannot be negative")
        self.balance = balance

    def deposit(self, amount):
        if not isinstance(amount, (int, float)):
            raise TypeError("amount must be int or float")
        if amount <= 0:
            raise ValueError("cannot deposit 0 or negative amount")
        self.balance += amount

    def withdraw(self, amount):
        if not isinstance(amount, (int, float)):
            raise TypeError("amount must be int or float")
        if amount <= 0:
            raise ValueError("cannot withdraw 0 or negative amount")
        if (self.balance - amount) < 0:
            raise ValueError("cannot withdraw more than balance")
        self.balance -= amount


acc = BankAccount()
assert acc.balance == 0, "acc bank account failed"
acc.deposit(5000)
assert acc.balance == 5000, "acc deposit failed"
acc.withdraw(5000)
assert acc.balance == 0, "acc withdrawal failed"

try:
    new_acc = BankAccount(-2000)
except ValueError as e:
    assert str(e) == "balance cannot be negative"
else:
    raise AssertionError("Bank Account failed to raise ValueError for negative balance")

try:
    acc.deposit(0)
except ValueError as e:
    assert str(e) == "cannot deposit 0 or negative amount"
else:
    raise AssertionError("deposit failed to raise ValueError for 0 amount")

assert acc.balance == 0, "acc balance changed after deposit 0 try block"

try:
    acc.deposit(-450)
except ValueError as e:
    assert str(e) == "cannot deposit 0 or negative amount"
else:
    raise AssertionError("deposit failed to raise ValueError for negative amount")

assert acc.balance == 0, "acc balance changed after deposit -450 try block"

try:
    acc.withdraw(0)
except ValueError as e:
    assert str(e) == "cannot withdraw 0 or negative amount"
else:
    raise AssertionError("withdraw failed to raise ValueError for 0 amount")

assert acc.balance == 0, "acc balance changed after withdraw 0 try block"

try:
    acc.withdraw(-2250)
except ValueError as e:
    assert str(e) == "cannot withdraw 0 or negative amount"
else:
    raise AssertionError("withdraw failed to raise ValueError for negative amount")

assert acc.balance == 0, "acc balance changed after withdraw -2250 try block"

try:
    acc.withdraw(22250)
except ValueError as e:
    assert str(e) == "cannot withdraw more than balance"
else:
    raise AssertionError("withdraw failed to raise ValueError for more than balance")

assert acc.balance == 0, "acc balance changed after withdraw 22250 try block"
    
try:
    acc.deposit("a")
except TypeError as e:
    assert str(e) == "amount must be int or float"
else:
    raise AssertionError("deposit failed to raise TypeError")

try:
    acc.withdraw("a")
except TypeError as e:
    assert str(e) == "amount must be int or float"
else:
    raise AssertionError("withdraw failed to raise TypeError")

try:
    new_acc = BankAccount("why")
except TypeError as e:
    assert str(e) == "balance must be int or float"
else:
    raise AssertionError("Bank Account failed to raise TypeError")



print("ALL TEST PASS")

# STOP 20:00