class Tank():
    def __init__(self, capacity):
        if not isinstance(capacity, int):
            raise TypeError("Capacity must be an int")
        if capacity <= 0: #rule 9
            raise ValueError("Capacity must be greater than 0")
        self.capacity = capacity
        self.level = 0 #rule 1
        

    def fill(self, n):
        if not isinstance(n, int):
            raise TypeError("n must be an int") #rule 4
        if n <= 0:
            raise ValueError("n must be greater than 0") #rule 5
        if (self.level + n) > self.capacity:
            raise ValueError("Cannot fill past capacity") #rule 6
        self.level += n #rule 2
    


        
    def drain(self, n):
        if not isinstance(n, int):
            raise TypeError("n must be an int") #rule 4
        if n <= 0:
            raise ValueError("n must be greater than 0") #rule 5
        if (self.level - n) < 0:
            raise ValueError("Cannot drain more than current level") #rule 
        self.level -= n #rule 3


# TEST ASSERTS
my_tank = Tank(12)

# test_rule_1
assert my_tank.level == 0, 'initialization failed, level is not 0'
assert my_tank.capacity == 12, 'capacity is not 12'

# test_rule_2
my_tank.fill(7)
assert my_tank.level == 7, "fill failed, level is not 7"

# test_rule_3
my_tank.drain(3)
assert my_tank.level == 4, "draining 3 from 7 failed, level is not 4"

#test_rule_6
my_tank.fill(8)
assert my_tank.level == 12, "fill failed, level is not 12"

#test_rule_7
my_tank.drain(12)
assert my_tank.level == 0, "draining 12 from 12 failed, level is not 0"


my_tank.fill(5)
assert my_tank.level == 5, "fill 5 failed, level is not 5"


#rule_test_4
test_inputs = ['ab', 9.5]
for test in test_inputs:
    try:
        my_tank.fill(test)
    except TypeError as e:
        assert str(e) == "n must be an int"
    else:
        raise AssertionError(f"TypeError test failed for fill({test})")

    assert my_tank.level == 5, f"fill {test} failed, level is not 5" #rule 8

    try:
        my_tank.drain(test)
    except TypeError as e:
        assert str(e) == "n must be an int"
    else:
        raise AssertionError(f"TypeError test failed for drain({test})")
    assert my_tank.level == 5, f"drain {test} failed, level is not 5" #rule 8

    try:
        test_tank = Tank(test)
    except TypeError as e:
        assert str(e) == "Capacity must be an int"
    else:
        raise AssertionError(f"Tank didn't raise TypeError for {test}")

#test_rule_9
test_val = [0, -2, -7]
for test_V in test_val:
    try:
        test_tank = Tank(test_V)
    except ValueError as e:
        assert str(e) == "Capacity must be greater than 0"
    else:
        raise AssertionError(f"ValueError was not raise for Tank{test_V}")
    

#test_rule_5__zero_fill
try:
    my_tank.fill(0)
except ValueError as e:
    assert str(e) == "n must be greater than 0"
else:
    raise AssertionError("fill failed to raise ValueError for number above 0")

assert my_tank.level == 5, "level is not 5 after fill 0" #rule 8

#test_rule_zero5_drain
try:
    my_tank.drain(0)
except ValueError as e:
    assert str(e) == "n must be greater than 0"
else:
    raise AssertionError("drain failed to raise ValueError for number above 0")

assert my_tank.level == 5, "level is not 5 after drain 0" #rule 8

#test_rule_negative_5_fill
try:
    my_tank.fill(-7)
except ValueError as e:
    assert str(e) == "n must be greater than 0"
else:
    raise AssertionError("fill failed to raise ValueError for -7")

assert my_tank.level == 5, "level is not 5 after fill -7" #rule 8

#test_rule_5_negative_drain
try:
    my_tank.drain(-2)
except ValueError as e:
    assert str(e) == "n must be greater than 0"
else:
    raise AssertionError("drain failed to raise ValueError for -2")

assert my_tank.level == 5, "level is not 5 after drain -2" #rule 8


# test_rule_8
try:
    #capcity and draining more than level
    my_tank.drain(7)
except ValueError as e:
    assert str(e) == "Cannot drain more than current level"
else:
    raise AssertionError("ValueError was not raised for draining 7 from 5")


assert my_tank.level == 5, "drain 7 failed, level is not 5" #rule 8

# test_rule_6
try:
    my_tank.fill(14)
except ValueError as e:
    assert str(e) == "Cannot fill past capacity"
else:
    raise AssertionError("Value error was not raised for fill 14 for a capcity 12 tank") 

assert my_tank.level == 5, "fill 14 failed, level is not 5" #rule 8


print("ALL TEST PASS")


# start 22:19
# stop 22:55

