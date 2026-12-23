class Bus():
    def __init__(self, seats):
        if not isinstance(seats, int): # rule 2
            raise TypeError("seats must be an int")
        if seats <= 0: # rule 1
            raise ValueError("seats must be wholenumber above 0")

        self.seats = seats
        self.riders = 0

    def board(self, n):
        if not isinstance(n, int): # rule 4
            raise TypeError("n must be an int")
        if n <= 0: # rule 3
            raise ValueError("n must be wholenumber above 0")
        if n + self.riders > self.seats: # rule 7
            raise ValueError("riders cannot be more than seats")
        
        self.riders += n # rule 6

    def alight(self, n):
        if not isinstance(n, int): # rule 4
            raise TypeError("n must be an int")
        if n <= 0: # rule 3
            raise ValueError("n must be wholenumber above 0")
        if self.riders - n < 0: # rule 8
            raise ValueError("cannot alight more than available riders")

        self.riders -= n # rule 5


def test_edge_cases():
    b = Bus(20)
    cases = [
        # call,    input,  error,      message
        (b.board, -4,    ValueError, "n must be wholenumber above 0"),
        (b.board, 0,    ValueError, "n must be wholenumber above 0"),
        (b.alight, -99,    ValueError, "n must be wholenumber above 0"),
        (b.alight, 0,    ValueError, "n must be wholenumber above 0"),

        (b.board, 'seven',    TypeError, "n must be an int"),
        (b.board, 5.65,    TypeError, "n must be an int"),
        (b.alight, 'thirty',    TypeError, "n must be an int"),
        (b.alight, 5.61,    TypeError, "n must be an int"),

        (b.board, 87,    ValueError, "riders cannot be more than seats"),
        (b.alight, 49, ValueError, "cannot alight more than available riders"),

        (Bus, -5,  ValueError, "seats must be wholenumber above 0"),
        (Bus, 0,   ValueError, "seats must be wholenumber above 0"),
        (Bus, 'cars',  TypeError, "seats must be an int"),
        (Bus, 56.77,   TypeError, "seats must be an int")
    ]

    for func, value, error, message in cases:
        try:
            func(value)
        except error as e:
            assert str(e) == message, f"{value!r}: wrong message {e}"
        else:
            raise AssertionError(f"{value!r}: no error raised")
        
        assert b.riders == 0, f"{value!r}: Bus riders changed"


test_edge_cases()

mybus = Bus(14)
assert mybus.riders == 0, "mybus initialization failed"
# board(9), alight(3), board(8), alight(14). Write riders after each of the four calls.

mybus.board(9)
assert mybus.riders == 9, "riders is not 9 after board(9)"

mybus.alight(3)
assert mybus.riders == 6, "riders is not 6 after alight(3)"

try:
    mybus.board(10)
except ValueError as e:
    assert str(e) == "riders cannot be more than seats"
else:
    raise AssertionError("ValueError not raised for boarding 10")
assert mybus.riders == 6, "riders is not 6 after board(10)"

try:
    mybus.alight(20)
except ValueError as e:
    assert str(e) == "cannot alight more than available riders"
else:
    raise AssertionError("ValueError not raised for alighting 20")
assert mybus.riders == 6, "riders is not 6 after alight(20)"

mybus.board(8)
assert mybus.riders == 14, "riders is not 8 after board(8)"

mybus.alight(14)
assert mybus.riders == 0, "riders is not 0 after alight(14)"



print("ALL TEST PASSED")
