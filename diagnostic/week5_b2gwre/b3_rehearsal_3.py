import numpy as np

img = np.array([[7, 2, 9], [4, 8, 1]])
M1 = [[-1, 0], [0, 2]]
M2 = [[1, 1], [0, 1]]

def pixel_coordinate(image):
    P = []
    xs = []
    ys = []
    for i, row in enumerate(image):
        for j, col in enumerate(row):
            xs.append(j)
            ys.append(i)
    P.append(xs)
    P.append(ys)

    return np.array(P)


def forward_map(image, M):
    if np.shape(M) != (2, 2):
        raise ValueError("M must be 2x2")

    P = pixel_coordinate(image)
    MP = M @ P

    shift = []
    for r in MP:
        if min(r) < 0:
            shift.append(abs(min(r)))
        else:
            shift.append(0)
    shifted_MP = []
    for i, rw in enumerate(MP):
        shifted_MP.append(rw + shift[i])

    shape = []
    for rww in shifted_MP:
        shape.append(max(rww))

    x_dim, y_dim = shape

    output = np.zeros((y_dim + 1, x_dim + 1), dtype=image.dtype)

    X_vals = shifted_MP[0]
    Y_vals = shifted_MP[1]

    P_xvals = P[0]
    P_yvals = P[1]

    for i in range(len(X_vals)):
        output[Y_vals[i]][X_vals[i]] = image[P_yvals[i]][P_xvals[i]]

    return output

# print(pixel_coordinate(img))

assert np.array_equal(forward_map(img, M1), np.array([[9, 2, 7], [0, 0, 0], [1, 8, 4]]))

print("ALL TEST PASS")