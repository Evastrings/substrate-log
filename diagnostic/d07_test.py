# D07: BankAccount. Write a BankAccount class with deposit, withdraw and a balance. It starts at 0 unless an opening balance is given.

# Rules:

# Withdrawing more than the balance raises ValueError with a message.
# A deposit or withdrawal of zero or a negative amount raises ValueError with a message.
# A non-number amount raises TypeError with a message.
# After every failed operation, the balance is unchanged.

# Tests (asserts, no pytest):

# One passing deposit and one passing withdrawal.
# One test for each error type above, using try/except/else so a missing error fails loudly. Assert the message with str(e).
# After each failed call, assert the balance is unchanged.
# Write the expected values by hand before you run.

# Start: 20:12

class BankAccount():
    def __init__(self, balance=0):
        if balance < 0:
            raise ValueError("balance cannot be negative")
        self.balance = balance

    def deposit(self, amount):
        if not isinstance(amount, (int, float)):
            raise TypeError("Invalid Integer or Float")
        if amount <= 0:
            raise ValueError("cannot deposit 0 or negative balance")
        self.balance += amount

    def withdraw(self, amount):
        if not isinstance(amount, (int, float)):
            raise TypeError("Invalid Integer or Float")
        if amount <= 0:
            raise ValueError("cannot withdraw 0 or negative balance")
        if (self.balance - amount) < 0:
            raise ValueError("cannot withdraw more than balance")
        self.balance -= amount


            
test_acc = BankAccount()

assert test_acc.balance == 0, "test_acc failed"
test_acc.deposit(3000)
assert test_acc.balance == 3000, "test_acc deposit failed"
test_acc.withdraw(3000)
assert test_acc.balance == 0, "test_acc withdrawal failed"

try:
    test_acc.deposit(-3000)
except ValueError as e:
    assert str(e) == "cannot deposit 0 or negative balance"
else:
    raise AssertionError("test_acc.deposit failed to raise ValueError for depositing negative amount")
assert test_acc.balance == 0, "test_acc withdrawal failed"

try:
    test_acc.deposit(0)
except ValueError as e:
    assert str(e) == "cannot deposit 0 or negative balance"
else:
    raise AssertionError("test_acc.deposit failed to raise ValueError for depositing 0 amount")
assert test_acc.balance == 0, "test_acc withdrawal failed"
try:
    test_acc.withdraw(-20)
except ValueError as e:
    assert str(e) == "cannot withdraw 0 or negative balance"
else:
    raise AssertionError("test_acc.withdraw failed to raise ValueError for withdrawing negative amount")
assert test_acc.balance == 0, "test_acc withdrawal failed"
try:
    test_acc.withdraw(0)
except ValueError as e:
    assert str(e) == "cannot withdraw 0 or negative balance"
else:
    raise AssertionError("test_acc.withdraw failed to raise ValueError for withdrawing 0 amount")
assert test_acc.balance == 0, "test_acc withdrawal failed"
try:
    test_acc.withdraw(2000)
except ValueError as e:
    assert str(e) == "cannot withdraw more than balance"
else:
    raise AssertionError("test_acc.withdraw failed to raise ValueError for dwithdrawing more than balance")
assert test_acc.balance == 0, "test_acc withdrawal failed"
try:
    wrong_b = BankAccount(-400)
except ValueError as e:
    assert str(e) == "balance cannot be negative"
else:
    raise AssertionError("Bank Account class fiailed to raise value error for negatove amount")

try:
    test_acc.deposit("file")
except TypeError as e:
    assert str(e) == "Invalid Integer or Float"
else:
    raise AssertionError("deposit failed to raise assertion error for invslid type")
assert test_acc.balance == 0, "test_acc withdrawal failed"
try:
    test_acc.withdraw("file")
except TypeError as e:
    assert str(e) == "Invalid Integer or Float"
else:
    raise AssertionError("withdraw failed to raise assertion error for invslid type")

assert test_acc.balance == 0, "test_acc withdrawal failed"

print("ALL TEST PASS")
# Stop 20:17

# The file fails as pasted, so there's no clean run yet. That one expected string is the cause.
# There is no TypeError test, for deposit or for withdraw, with a non-number amount.
# There are no balance-unchanged asserts after the failed calls, which the spec asked for. The balance was 0 after all of them in my run, but your file never asserts it.
# Copy-paste carried two wrong strings: the one above, and the last else message says "deposit" and has a typo. Update every string when you copy a test block.

# 5-minute final fix:

# Fix the expected string.
# Add a TypeError test for each method, using try/except/else and str(e).
# Assert the balance is unchanged after the failed calls.
# Paste the file with "ALL TEST PASS" at the end, plus your stop time and any lookups.