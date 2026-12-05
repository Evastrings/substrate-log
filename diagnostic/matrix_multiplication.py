import numpy as np




unit_square = np.array([[0, 1, 1, 0], [0, 0, 1, 1]])
H = np.array([[1, 1], [0, 1]])


R_90_clockwise = np.array([[0, 1],[-1, 0]])

S_2_3 = np.array([[2,0],[0,3]])
R_90_anticlockwise = np.array([[0, -1], [1, 0]])

triangle = np.array([[1, 3, 1], [0, 0, 2]])



def apply(M, P):
    if len(P) != 2:
        raise ValueError("P doesn't have 2 rows")
    return M @ P

assert np.allclose(apply(H, unit_square), np.array([[0, 1, 2, 1], [0, 0, 1, 1]])), "apply function failed to multply Shear H and unit square"
assert np.allclose(apply(S_2_3, apply(R_90_anticlockwise, unit_square)), np.array([[0, 0, -2, -2], [0, 3, 3, 0]])), "apply function failed to multiply S23, rotate 90 anitclockwise and unitsquare"
assert np.allclose(apply(R_90_clockwise, triangle), np.array([[0, 0, 2], [-1, -3, -1]])), "apply function failed to rotate triangle 90 degrees clockwise"

try:
    apply(H, np.array([[3, 4], [4, 5], [5, 6]]))
except ValueError as e:
    assert str(e) == "P doesn't have 2 rows"
else:
    raise AssertionError("apply function failed to raise ValueError for matrix with more than 2 rows")
print("ALL TEST PASS")




# print(np.multiply(R_90_clockwise, S_2_3))

# print(R_90_clockwise @ S_2_3)

# print(np.allclose(H, H))