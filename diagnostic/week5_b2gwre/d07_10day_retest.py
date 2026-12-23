class Shelf:
    def __init__(self, capacity):
        self.capacity = capacity
        self.count = 0

    def add(self, n):
        if not isinstance(n, int):
            raise TypeError("n must be an int")
        if n <= 0:
            raise ValueError("n is a whole number above 0")
        
        if (self.count + n) > self.capacity:
            raise ValueError("Shelf is full; cannot add more items")
        self.count += n
        
    

    def take(self, n):
        if not isinstance(n, int):
            raise TypeError("n must be an int")
        if n <= 0:
            raise ValueError("n is a whole number above 0")
        
        if (self.count - n) < 0:
            raise ValueError("cannot take more than items on shelf")
        self.count -= n





my_shelf = Shelf(10)
assert my_shelf.capacity == 10, "my_shelf initialization failed"
assert my_shelf.count == 0, "my_shelf count is not 0"

my_shelf.add(6)
assert my_shelf.count == 6, "my_shelf didn't add 6"

my_shelf.take(2)
assert my_shelf.count == 4, "my_shelf didn't take 2"


try:
    my_shelf.take(5)
except ValueError as e:
    assert str(e) == "cannot take more than items on shelf"
else:
    raise AssertionError("Shelf failed to raise ValueError for taking 5 out of 4 items")

assert my_shelf.count == 4, "my_shelf took 5 from 4 items"

my_shelf.add(6)
assert my_shelf.count == 10, "my_shelf didn't add 6 to existing shelf to result in 10"

my_shelf.take(10)
assert my_shelf.count == 0, "my_shelf didn't take 4 to result in empty shelf"

# rule 3, adding more than capacity
try:
    my_shelf.add(11)
except ValueError as e:
    assert str(e) == "Shelf is full; cannot add more items"
else:
    raise AssertionError("Shelf failed to raise ValueError for adding more than capacity")

assert my_shelf.count == 0, "my_shelf added something else, probably 11"

# rule 3, taking more than capacity
try:
    my_shelf.take(10)
except ValueError as e:
    assert str(e) == "cannot take more than items on shelf"
else:
    raise AssertionError("Shelf failed to raise ValueError for taking more than available shelf times")

assert my_shelf.count == 0, "my_shelf added something else, probably 11"

# rule 1 test for negative numbers
try:
    my_shelf.add(-3)
except ValueError as e:
    assert str(e) == "n is a whole number above 0"
else:
    raise AssertionError("Shelf failed to raise ValueError for adding negative numbers")

assert my_shelf.count == 0, "my_shelf added something else, probably -3"

try:
    my_shelf.take(-1)
except ValueError as e:
    assert str(e) == "n is a whole number above 0"
else:
    raise AssertionError("Shelf failed to raise ValueError for taking negative numbers")

assert my_shelf.count == 0, "my_shelf added something else, probably -1"

try:
    my_shelf.add(0)
except ValueError as e:
    assert str(e) == "n is a whole number above 0"
else:
    raise AssertionError("Shelf failed to raise ValueError for adding 0")


try:
    my_shelf.take(0)
except ValueError as e:
    assert str(e) == "n is a whole number above 0"
else:
    raise AssertionError("Shelf failed to raise ValueError for taking 0")




#rule 2 test for floats or strings
try:
    my_shelf.add(2.3)
except TypeError as e:
    assert str(e) == "n must be an int"
else:
    raise AssertionError("add() failed to raise error for adding float")

try:
    my_shelf.take(5.6)
except TypeError as e:
    assert str(e) == "n must be an int"
else:
    raise AssertionError("add() failed to raise error for taking float")

try:
    my_shelf.add('a')
except TypeError as e:
    assert str(e) == "n must be an int"
else:
    raise AssertionError("add() failed to raise error for adding string")

try:
    my_shelf.take('10')
except TypeError as e:
    assert str(e) == "n must be an int"
else:
    raise AssertionError("add() failed to raise error for taking string")




print("ALL TEST PASS")
        
# start 13:23
# stop 13:33

#prev start and stop time was 8:45-9:00