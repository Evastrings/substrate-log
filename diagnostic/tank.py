class Tank():
    def __init__(self, capacity):
        if not isinstance(capacity, int):
            raise TypeError("Capacity must be an int")
        if capacity <= 0:
            raise ValueError("Capacity must be greater than 0")
        self.capacity = capacity
        self.level = 0
        

    def fill(self, n):
        if not isinstance(n, int):
            raise TypeError("n must be an int")
        if n <= 0:
            raise ValueError("n must be greater than 0")
        if (self.level + n) > self.capacity:
            raise ValueError("Cannot fill past capacity")
        self.level += n
    


        
    def drain(self, n):
        if not isinstance(n, int):
            raise TypeError("n must be an int")
        if n <= 0:
            raise ValueError("n must be greater than 0")
        if (self.level - n) < 0:
            raise ValueError("Cannot drain more than current level")
        self.level -= n
# code finish: 21:47

# TEST ASSERTS
my_tank = Tank(12)

assert my_tank.level == 0, 'initialization failed, level is not 0'
assert my_tank.capacity == 12, 'capacity is not 12'

my_tank.fill(7)
assert my_tank.level == 7, "fill failed, level is not 7"

my_tank.drain(3)
assert my_tank.level == 4, "draining 3 from 7 failed, level is not 4"

my_tank.fill(8)
assert my_tank.level == 12, "fill failed, level is not 12"

my_tank.drain(12)
assert my_tank.level == 0, "draining 12 from 12 failed, level is not 0"


my_tank.fill(5)
assert my_tank.level == 5, "fill 5 failed, level is not 5"



# test_ValueErrors = [0, -2]
# for test in test_inputs:
#     try:
#         my_tank.fill(test)
#     except ValueError as e:




try:
    my_tank.fill(0)
except ValueError as e:
    assert str(e) == "n must be greater than 0"
else:
    raise AssertionError("fill failed to raise ValueError for number above 0")

assert my_tank.level == 5, "level is not 5 after fill 0"

try:
    my_tank.drain(0)
except ValueError as e:
    assert str(e) == "n must be greater than 0"
else:
    raise AssertionError("drain failed to raise ValueError for number above 0")

assert my_tank.level == 5, "level is not 5 after drain 0"


try:
    my_tank.fill(-7)
except ValueError as e:
    assert str(e) == "n must be greater than 0"
else:
    raise AssertionError("fill failed to raise ValueError for -7")

assert my_tank.level == 5, "level is not 5 after fill -7"

try:
    my_tank.drain(-2)
except ValueError as e:
    assert str(e) == "n must be greater than 0"
else:
    raise AssertionError("drain failed to raise ValueError for -2")

assert my_tank.level == 5, "level is not 5 after drain -2"


try:
    #capcity and draining more than level
    my_tank.drain(7)
except ValueError as e:
    assert str(e) == "Cannot drain more than current level"
else:
    raise AssertionError("ValueError was not raised for draining 7 from 5")

    
assert my_tank.level == 5, "drain 7 failed, level is not 5"
print("ALL TEST PASS")




