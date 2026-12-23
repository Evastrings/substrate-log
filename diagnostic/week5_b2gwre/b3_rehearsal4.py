import numpy as np

img = np.array([[3,8,1],[6,2,9]], dtype=np.uint8)

img_str = np.array([['3', '8', '1'], ['6', '2', '9']])
img_1x1 = np.array([[7]])
M1 = np.array([[0,-1],[1,0]])
M2 = np.array([[1,0],[0,3]])

def pixel_coordinates(h, w):
    P = []
    xs = []
    ys = []

    for i in range(h):
        for j in range(w):
            xs.append(j)
            ys.append(i)

    P.append(xs)
    P.append(ys)

    return np.array(P)

# @11:44
def forward_map(img, M):
    if np.shape(M) != (2, 2):
        raise ValueError("M must be 2x2")
    h, w = np.shape(img)
    P = pixel_coordinates(h, w)

    MP = M @ P

    shift = []
    for r in MP:
        if min(r) < 0:
            shift.append(abs(min(r)))
        else:
            shift.append(0)

    shifted_MP = []
    for i, r in enumerate(shift):
        shifted_MP.append(MP[i] + r)

    shape = []
    for row in shifted_MP:
        shape.append(max(row))

    x_dim, y_dim = shape

    output = np.zeros((y_dim + 1, x_dim + 1), dtype=img.dtype)

    Px = P[0]
    Py = P[1] 
    X = shifted_MP[0]
    Y = shifted_MP[1]

    for k in range(len(X)):
        output[Y[k]][X[k]] = img[Py[k]][Px[k]]

    return output




assert np.array_equal(forward_map(img, M1), np.array([[6, 3], [2, 8], [9, 1]], dtype=np.uint8)), "forward map(img, M1) failed"
assert np.array_equal(forward_map(img, M2), np.array([[3, 8, 1], [0, 0, 0], [0, 0, 0], [6, 2, 9]], dtype=np.uint8)), "forward map(img, M2) failed"
assert forward_map(img, M1).dtype == img.dtype, "img, M1 dtype is not the same"
assert forward_map(img, M2).dtype == img.dtype, "img, M2 dtype is not the same"

assert np.array_equal(forward_map(img_1x1, M1), np.array([[7]])), "forward map(img1x1, M1) failed"
assert np.array_equal(forward_map(img_1x1, M2), np.array([[7]])), "forward map(img1x1, M2) failed"

assert np.array_equal(forward_map(img_str, M2), np.array([['3', '8', '1'], ['', '', ''], ['', '', ''], ['6', '2', '9']])), "forward map(img, M2) failed"

try:
    forward_map(img, img)
except ValueError as e:
    assert str(e) == "M must be 2x2"
else:
    raise AssertionError("forward map failed to raise ValueError for img, img")



print("ALL TEST PASS")
#11:50  







# print(pixel_coordinates(2, 3))
# print(forward_map(img, M2))
# assert