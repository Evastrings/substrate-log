""" re-implementing function from vector.p --dot, norm, angle in Numpy"""
import math
import numpy as np
from vector import angle, is_zero_vector, dot, normalize, norm, vec_close


u = [2, -1, 2]
p = [1, 4, 1]
v = [2, 2, 2]
f = [-2, -2, -2]

def angle_np(a, b):
    """
    returns the angle between vector a and vector b
    """
    if is_zero_vector(a) or is_zero_vector(b):
        raise ValueError("One of this is the Zero Vector")

    angle_cos = np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

    return math.degrees(math.acos(np.clip(angle_cos, -1, 1)))



#ASSERTION BLOCK
assert math.isclose(angle(u, p), angle_np(u, p), abs_tol=1e-06), "assertion failed for angle function"
assert math.isclose(angle_np(u, p), 90, abs_tol=1e-06), "assertion failed for angle [90] function"
assert math.isclose(angle_np(v, f), 180, abs_tol=1e-06), "assertion failed for angle_np [180] function"
assert math.isclose(angle_np(v, v), 0, abs_tol=1e-06), "assertion failed for angle_np [0] function"
assert math.isclose(dot(u, p), np.dot(u, p), abs_tol=1e-6), "assertion failed for dot product function"
assert vec_close(normalize(u), np.array(u) / np.linalg.norm(u)), "assertion failed for vec close normalized function"
assert math.isclose(norm(u), np.linalg.norm(u), abs_tol=1e-6), "assertion failed for norm function"

# k = [-2/3, 2, 1]
# pp = [3, -1, 4]
# a = [3, 4]
# b = [1, 0]

# v = [2, 2, 2]
# w = [1, 4, 1]
# f = [-2, -2, -2]

# dot_u_p = np.dot(u, p)

# norm_u = np.linalg.norm(u)