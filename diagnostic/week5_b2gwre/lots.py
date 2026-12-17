class Lots():
    def __init__(self, spaces):
        if not isinstance(spaces, int):
            raise TypeError("Spaces must be an int") # rule 2
        if spaces <= 0:
            raise ValueError("Spaces must be whole number above 0") # rule 1
            # pass
        self.spaces = spaces
        self.parked = 0

    def park(self, n):
        if not isinstance(n, int):
            raise TypeError("n must be an int") # rule 4
        if n <= 0:
            raise ValueError("n must be whole number above 0") # rule 3
        if (self.parked + n) > self.spaces:
            raise ValueError("parked cars cannot be more than spaces") #rule 7
        self.parked += n # rule 5

    def leave(self, n):
        if not isinstance(n, int):
            raise TypeError("n must be an int") # rule 4
        if n <= 0:
            raise ValueError("n must be whole number above 0") # rule 3
        if (self.parked - n) < 0:
            raise ValueError("cannot remove more than parked cars") #rule 8

        self.parked -= n #rule 6

p_lot = Lots(9)
assert p_lot.parked == 0, "p_lot initialization failed, parked is not 0"

# park(4), park(5), leave(2), park(3), leave(7), leave(1), park(6)
p_lot.park(4)
assert p_lot.parked == 4, "parked is not 4"

p_lot.park(5)
assert p_lot.parked == 9, "parked is not 9"

p_lot.leave(2)
assert p_lot.parked == 7, "parked is not 7"

try:
    p_lot.park(3)
except ValueError as e:
    assert str(e) == "parked cars cannot be more than spaces"
else:
    raise AssertionError("ValueError wasn't raised for adding 3 to 7 with 9 slots")
assert p_lot.parked == 7, "parked is not 7 after park(3)"


p_lot.leave(7)
assert p_lot.parked == 0, "parked is not 0"

try:
    p_lot.leave(1)
except ValueError as e:
    assert str(e) == "cannot remove more than parked cars"
else:
    raise AssertionError("ValueError was not raised for leave(1)")

assert p_lot.parked == 0, "parked is not 0 after leave(1)"


p_lot.park(6)
assert p_lot.parked == 6, "parked is not 6"

def test_edge_cases():
    p = Lots(20)
    cases = [
        # call,    input,  error,      message
        (p.park, -4,    ValueError, "n must be whole number above 0"),
        (p.park, 0,    ValueError, "n must be whole number above 0"),
        (p.leave, -99,    ValueError, "n must be whole number above 0"),
        (p.leave, 0,    ValueError, "n must be whole number above 0"),

        (p.park, 'four',    TypeError, "n must be an int"),
        (p.park, 8.5,    TypeError, "n must be an int"),
        (p.leave, 'three',    TypeError, "n must be an int"),
        (p.leave, 3.14,    TypeError, "n must be an int"),

        (p.park, 21,    ValueError, "parked cars cannot be more than spaces"),
        (p.leave, 40, ValueError, "cannot remove more than parked cars"),

        (Lots, -5,  ValueError, "Spaces must be whole number above 0"),
        (Lots, 0,   ValueError, "Spaces must be whole number above 0"),
        (Lots, 'cars',  TypeError, "Spaces must be an int"),
        (Lots, 56.77,   TypeError, "Spaces must be an int")
    ]

    for func, value, error, message in cases:
        try:
            func(value)
        except error as e:
            assert str(e) == message, f"{value!r}: wrong message {e}"
        else:
            raise AssertionError(f"{value!r}: no error raised")
        
        assert p.parked == 0, f"{value!r}: parked lots changed"

test_edge_cases()
print("ALL TEST PASS")
# start 18:02
# stop 18:22



# def test_rule5():
#     p_lot.park(4)
#     p_lot.park(4)

#     p_lot.park(3)

#     p_lot.park(6)



# def test_rule1_0_negative():
#     try:
#         Lots(-4)
#     except ValueError as e:
#         assert str(e) == "Spaces must be whole number above 0"
#     else:
#         raise AssertionError("ValueError failed: Lots(-4)")
#     try:
#         Lots(0)
#     except ValueError as e:
#         assert str(e) == "Spaces must be whole number above 0"
#     else:
#         raise AssertionError("ValueError failed: Lots(0)")
    
# def test_rule2_float_str():
#     try:
#         Lots(8.5)
#     except TypeError as e:
#         assert str(e) == "Spaces must be an int"
#     else:
#         raise AssertionError("TypeError failed: Lots(8.5)")
#     try:
#         Lots('eight')
#     except TypeError as e:
#         assert str(e) == "Spaces must be an int"
#     else:
#         raise AssertionError("TypeError failed: Lots('eight')")



# def test_rule3_0_negative():
#     try:
#         p_lot.park(-5)
#     except ValueError as e:
#         assert str(e) == "n must be whole number above 0"
#     else:
#         raise AssertionError("ValueError failed: park(-5)")
#     try:
#         p_lot.park(0)
#     except ValueError as e:
#         assert str(e) == "n must be whole number above 0"
#     else:
#         raise AssertionError("ValueError failed: park(0)")
#     try:
#         p_lot.leave(-99)
#     except ValueError as e:
#         assert str(e) == "n must be whole number above 0"
#     else:
#         raise AssertionError("ValueError failed: leave(-99)")
#     try:
#         p_lot.leave(0)
#     except ValueError as e:
#         assert str(e) == "n must be whole number above 0"
#     else:
#         raise AssertionError("ValueError failed: leave(0)")

    
# def test_rule4_float_str():
#     try:
#         p_lot.park(3.142)
#     except TypeError as e:
#         assert str(e) == "n must be an int"
#     else:
#         raise AssertionError("TypeError failed: park(3.142)")
#     try:
#         p_lot.park('four')
#     except TypeError as e:
#         assert str(e) == "n must be an int"
#     else:
#         raise AssertionError("TypeError failed: park('four')")
#     try:
#         p_lot.leave(5.4)
#     except TypeError as e:
#         assert str(e) == "n must be an int"
#     else:
#         raise AssertionError("TypeError failed: leave(5.4)")
#     try:
#         p_lot.leave("three")
#     except TypeError as e:
#         assert str(e) == "n must be an int"
#     else:
#         raise AssertionError("TypeError failed: leave('three')")


# # park(4), park(5), leave(2), park(3), leave(7), leave(1), park(6)
# test = Lots(16)
# def test_rule5():
#     test.park(14)
#     assert test.parked == 14, "test park(14) failed"

# def test_rule6():
#     test.leave(10)
#     assert test.parked == 4, "test leave(10) failed"
    
# def test_rule7():
#     try:
#         test.park(40)
#     except ValueError as e:
#         assert str(e) == "parked cars cannot be more than spaces"
#     else:
#         raise AssertionError("ValueError Failed: test park(40)")
#     assert test.parked == 4, "park(40) failed, parked is not 4"

# def test_rule8():
#     try:
#         test.leave(6)
#     except ValueError as e:
#         assert str(e) == "cannot remove more than parked cars"
#     else:
#         raise AssertionError("ValueError Failed: test leave(6)")
    
#     assert test.parked == 4, "leave(6) failed, parked is not 4"

# def test_bad_levels():
    # s = Lots()
    # cases = [
    #     # call,        input,  error,      message
    #     (s.set_volume, 2.5,    TypeError,  "level must be an int"),
    #     (s.set_volume, "six",  TypeError,  "level must be an int"),
    #     (s.set_volume, -1,     ValueError, "level cannot be negative"),
    #     (s.set_volume, 11,     ValueError, "level cannot be above 10"),
    # ]
    # for func, value, error, message in cases:
    #     try:
    #         func(value)
    #     except error as e:
    #         assert str(e) == message, f"{value!r}: wrong message: {e}"
    #     else:
    #         raise AssertionError(f"{value!r}: no error raised")
    #     assert s.volume == 5, f"{value!r}: volume changed"