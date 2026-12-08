import numpy as np


img = np.array([[3, 8, 1], [6, 2, 9]])
M1 = np.array([[-1, 0], [0, 1]])
M2 = np.array([[1, 0], [1, 1]])
img_1x1 = np.array([[7]])

t1 = np.array([[1, 3, 3], [0, 0, 2]])
str_t1 = np.array([['1', '3', '3'], ['0', '0', '2']])
M3 = np.array([[0, 1], [-2, 0]])

def pixel_coordinates(image):
    xs = []
    ys = []
    P = []
    for i, x in enumerate(image):
        for j, y in enumerate(x):
            ys.append(i)
            xs.append(j)
    P.append(xs)
    P.append(ys)

    return np.array(P)


def forward_map(image, M):
    if np.shape(M) != (2, 2):
        raise ValueError("M must be 2x2")
    P = pixel_coordinates(image)
    MP = M @ P

    shift = []
    for row in MP:
        if min(row) < 0:
            shift.append(abs(min(row)))
        else:
            shift.append(0)
    shifted_MP = []
    for a, r in enumerate(MP):
        shifted_MP.append(r + shift[a])

    shape = []
    for rw in shifted_MP:
        shape.append(max(rw))
    x_dim, y_dim = shape
    output = np.zeros((y_dim + 1, x_dim + 1), dtype=image.dtype)

    P_xval = P[0]
    P_yval = P[1]
    X_val = shifted_MP[0]
    Y_val = shifted_MP[1]

    for k in range(len(X_val)):
        output[Y_val[k]][X_val[k]] = image[P_yval[k]][P_xval[k]]

    return output


#7:54

# ASSERTS
assert np.array_equal(forward_map(img, M1), np.array([[1, 8, 3], [9, 2, 6]])), "forward_map img and M1 failed"
assert np.array_equal(forward_map(img, M2), np.array([[3, 0, 0], [6, 8, 0], [0, 2, 1], [0, 0, 9]])), "forward_map img and M2 failed"
assert np.array_equal(forward_map(str_t1, M3), np.array([['3', '2'], ['', ''], ['3', '0'], ['', ''], ['1', '0']])), "forward map failed str_t1 and M3"
assert np.array_equal(forward_map(img_1x1, M1), np.array([[7]])), "img 1x1 and M1 failed"
assert np.array_equal(forward_map(img_1x1, M2), np.array([[7]])), "img 1x1 and M2 failed"

try:
    forward_map(img, img)
except ValueError as e:
    assert str(e) == "M must be 2x2"
else:
    raise AssertionError("forward_map failed to raise ValueError for a non 2x2 matrix")

print("ALL TEST PASS")

# stop 8:22




# forward_map(img, img)

# print(forward_map(t1, M3))
# print(str_t1)