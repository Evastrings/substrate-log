class Shelf:
    def __init__(self, capacity):
        self.capacity = capacity
        self.count = 0

    def add(self, n):
        if not isinstance(n, int):
            raise TypeError("n must be an int")
        if (self.count + n) > self.capacity:
            raise ValueError("Shelf is full; cannot add more items")
        self.count += n
        
    

    def take(self, n):
        if not isinstance(n, int):
            raise TypeError("n must be an int")
        if (self.count - n) < 0:
            raise ValueError("Shelf is empty; add items")
        self.count -= n


my_shelf = Shelf(10)
assert my_shelf.capacity == 10, "my_shelf initialization failed"
assert my_shelf.count == 0, "my_shelf count is not 0"

my_shelf.add(6)
assert my_shelf.count == 6, "my_shelf didn't add 6"

my_shelf.take(2)
assert my_shelf.count == 4, "my_shelf didn't take 2"

my_shelf.add(6)
assert my_shelf.count == 10, "my_shelf didn't add 6 to existing shelf to result in 10"

my_shelf.take(10)
assert my_shelf.count == 0, "my_shelf didn't take 4 to result in empty shelf"

try:
    my_shelf.add(11)
except ValueError as e:
    assert str(e) == "Shelf is full; cannot add more items"
else:
    raise AssertionError("Shelf failed to raise ValueError for adding more than capacity")

assert my_shelf.count == 0, "my_shelf added something else, probably 11"


print("ALL TEST PASS")
        
