import numpy as np

img = np.array([[1,2],[3,4],[5,6]])
img_1x1 = np.array([[5]])

M1 = np.array([[1,0],[0,-1]])
M2 = np.array([[1,1],[0,1]])




def pixel_coordinates(image):
    P = []
    xs = []
    ys = []

    for y, row in enumerate(image):
        for x, col in enumerate(row):
            xs.append(x)
            ys.append(y)

    P.append(xs)
    P.append(ys)

    return np.array(P)

def forward_map(img, M):
    if np.shape(M) != (2, 2):
        raise ValueError("M must be 2x2 matrix")

    P = pixel_coordinates(img)
    MP = M @ P

    shift = []
    for r in MP:
        if min(r) < 0:
            shift.append(abs(min(r)))
        else:
            shift.append(0)

    shifted_MP = []
    for i, rr in enumerate(MP):
        shifted_MP.append(shift[i] + rr)
    shape = []
    for rw in shifted_MP:
        shape.append(max(rw))

    x_col, y_row = shape
    output = np.zeros((y_row + 1, x_col + 1), dtype=img.dtype)

    X_vals = []
    Y_vals = []
    for i, xx in enumerate(shifted_MP):
        for yy in xx:
            if i == 0:
                X_vals.append(yy)
            if i == 1:
                Y_vals.append(yy)


    P_x_vals = []
    P_y_vals = []
    for a, x_x in enumerate(P):
        for y_y in x_x:
            if a == 0:
                P_x_vals.append(y_y)
            if a == 1:
                P_y_vals.append(y_y)
    
        
    for k in range(len(X_vals)):
        output[Y_vals[k]][X_vals[k]] = img[P_y_vals[k]][P_x_vals[k]]

    return output



assert np.array_equal(forward_map(img, M2), np.array([[1, 2, 0, 0], [0, 3, 4, 0], [0, 0, 5, 6]])), "forward_map(img, M2) failed to give [[1, 2, 0, 0], [0, 3, 4, 0], [0, 0, 5, 6]]"
assert np.array_equal(forward_map(img_1x1, M2), np.array([[5]])), "forward_map(img_1x1, M2) failed to give [[5]]"
assert np.array_equal(forward_map(img, M1), np.array([[5, 6], [3, 4], [1, 2]])), "forward_map(img, M1) failed to give [[5, 6], [3, 4], [1, 2]]"
assert np.array_equal(forward_map(img_1x1, M1), np.array([[5]])), "forward_map(img_1x1, M1) failed to give [[5]]"
assert img.dtype == (forward_map(img, M2)).dtype, "image dtype == output dtype failed"

try:
    forward_map(img, img)
except ValueError as e:
    assert str(e) == "M must be 2x2 matrix"
else:
    raise AssertionError("forward_map failed to raise Value error for img x img")
print("ALL TEST PASS")

# start 18:07
# stop 18:10

















# print(np.full((3, 4), None, dtype=img.dtype))


# img_str = np.array([['a', 'b', 'c'], ['d', 'e', 'f']])

# print(np.full((3, 4), None))
# print(pixel_coordinates(img))
# print(forward_map(img, M2))
# print(forward_map(img_1x1, M2))