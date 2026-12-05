import math

def dot(a, b):
    if len(a) != len(b):
        raise ValueError("a and b must be the same length")
    count = 0
    for i in range(len(a)):
        count += a[i] * b[i]

    return count

def norm(a):
    """
    returns the magnitude of a
    """
    count = 0
    for i in range(len(a)):
        count += a[i] ** 2

    return count ** 0.5

def normalize(a):
    """
    returns the unit vector of a
    """
    if is_zero_vector(a):
        raise ValueError("Zero vector cannot be normalized")

    magnitude = norm(a)
    unit_vector = []

    for i in a:
        unit_vector.append(i / magnitude)

    return unit_vector

def is_zero_vector(a):
    return all(v == 0 for v in a)


def angle(a, b):
    if is_zero_vector(a) or is_zero_vector(b):
        raise ValueError("One of these is the Zero Vector")
    
    if len(a) != len(b):
        raise ValueError("a and b must be the same length")

    numerator = dot(a, b)
    denominator = norm(a) * norm(b)

    angle_fraction = numerator / denominator

    angle = math.degrees(math.acos(max(-1.0, min(1.0, angle_fraction))))

    return angle

def vec_close(a, b):
    if len(a) != len(b):
        raise ValueError("a and b must be the same length")
    return all(math.isclose(v_a, v_b, abs_tol=1e-6) for v_a, v_b in zip(a, b))

def scalar_projection(a, b):
    if is_zero_vector(b):
        raise ValueError("b is the Zero Vector")
    
    dot_ab = dot(a, b)
    return dot_ab / norm(b)

def projection(a, b):
    if is_zero_vector(b):
        raise ValueError("b is the Zero Vector")
    proj_a_to_b = []
    for member in b:
        proj_a_to_b.append((dot(a, b) / dot(b, b)) * member)
    return proj_a_to_b

def vector_subtraction(a, b):
    if len(a) != len(b):
        raise ValueError("a and b must be the same length")
    result = []
    for aa, bb in zip(a, b):
        result.append(aa - bb)
    return result


if __name__ == '__main__':
    v = [2, 2, 2]
    f = [-2, -2, -2]


    u = [2, -1, 2]
    u_norm = [2/3, -1/3, 2/3]
    k = [-2/3, 2, 1]
    pp = [3, -1, 4]
    a = [3, 4]
    b = [1, 0]
    a_0 = [0, 0]
    bb = [2, 0]
    a_to_b = [3, 0]
    z = [0, 0, 0]
    ra_vec = [3, 0, 9, 8, 7]
    a_minus_proj = [0, 4]

    # assert dot([1, 2], [3, 4]) == 11, "dot product failed"

    d = [0, 0, 0, 0]


    assert math.isclose(dot(k, pp), 0, abs_tol=1e-6), "orthogonality between k and pp failed"
    assert math.isclose(angle(v, f), 180), "angle func failed"
    assert math.isclose(angle(v, v), 0, abs_tol=1e-6), " angle func failed on v"
    assert math.isclose(angle(f, f), 0, abs_tol=1e-6), "angle func failed on f"
    assert vec_close(normalize(u), u_norm), "assertion failed on vec_close u_norm"
    assert vec_close(projection(a, b), a_to_b), "assertion failed on func project a to b"
    assert vec_close(projection(a_0, b), a_0), "assertion failed on func project a to b"
    assert math.isclose(scalar_projection(a, b), 3, abs_tol=1e-6), "assertion failed on scalar projection function"
    assert math.isclose(scalar_projection(a_0, b), 0, abs_tol=1e-6), "assertion failed on scalar projection function"
    assert math.isclose(scalar_projection(a, b), scalar_projection(a, bb)), "assertion failed: scalar projection wasn't equal"
    assert vec_close(projection(a, b), projection(a, bb)), "assertion failed: projection a to b wasn't equal to projection a to bb"
    assert math.isclose(dot(vector_subtraction(a, projection(a, b)), b), 0, abs_tol=1e-6), "a - projection perpendicular to b failed"
    assert math.isclose(dot(vector_subtraction(u, projection(u, v)), v), 0, abs_tol=1e-6), "u - projection perpendicular to v failed"


    
    try:
        normalize(d)
    except ValueError as e:
        assert str(e) == "Zero vector cannot be normalized"
    else:
        raise AssertionError("normalize(d) should have raise ValueError")

    try:
        angle(k, z)
    except ValueError as e:
        assert str(e) == "One of these is the Zero Vector", "str(e) -> FAILED"
    else:
        raise AssertionError(" angle func failed to raise ValueError for zero vector")

    try:
        angle(ra_vec, u)
    except ValueError as e:
        assert str(e) == "a and b must be the same length", "str(e) for ra_vec & u FAILEd"
    else:
        raise AssertionError("angle function failed to raise ValueError for multiply vectors of different length")

    try:
        projection(a, a_0)
    except ValueError as e:
        assert str(e) == "b is the Zero Vector", "str(e) failed for projection function message"
    else:
        raise AssertionError("Projection function failed to raise ValueError")

    try:
        scalar_projection(a, a_0)
    except ValueError as e:
        assert str(e) == "b is the Zero Vector", "str(e) failed for scalar projection function message"
    else:
        raise AssertionError("Scalar projection function failed to raise ValueError")

    try:
        vec_close(a, ra_vec)
    except ValueError as e:
        assert str(e) == "a and b must be the same length", "str(e) failed for vec_close function"
    else:
        raise AssertionError("Vec_close function failed to raise ValueError")


# print(projection(a, b))
#     print(scalar_projection(a, b))
#     print(scalar_projection(a, bb))

# except AssertionError as e:
    #     print(e)

    # print(normalize(d))
# zz = zip(all(math.isclose(normalize(u[i]), u_norm[i])) for i in range(len(u)))

# print(zz)
# for zzz in zz:
#     print(zzz)
# zip_u = zip(normalize(u), u_norm)
# # print(zip_u)
# # print(list(zip_u))
# print("===YOU ARE hERE===")
# list_zip_u = list(zip_u)
# print(list_zip_u)
# # print(math.isclose(list_zip_u[0]))

# print(all(math.isclose(u_index, u_norm_index) for u_index, u_norm_index in zip(normalize(u), u_norm)))

# print(math.isclose(angle(v, v), 0, abs_tol=1e-6))













# assert dot([1, 2], [3, 4]) == 12, "dot product failed" 
# vw = dot(v, w)

# vl = norm(v)

# unit_v = normalize(v)

# print(vw)
# print(vl)

# print(unit_v)