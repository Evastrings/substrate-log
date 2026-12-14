import numpy as np


P_hand = np.array([[0, 1, 2, 0, 1, 2], [0, 0, 0, 1, 1, 1]])
S = np.array([[2, 0], [0, 2]])

R_90_ccw = np.array([[0, -1], [1, 0]])
img = np.arange(1, 7).reshape(2, 3)
img2 = np.array([[4]])

def pixel_coords(h, w):
    P = []
    xs = []
    ys = []

    for i in range(h):
        for j in range(w):
            xs.append(j)
            ys.append(i)

    P.append(xs)
    P.append(ys)
    P = np.array(P)
    return P

def forward_map(img, M):
    if np.shape(M) != (2, 2):
        raise ValueError("M must be 2 X 2")
    P = pixel_coords(*img.shape)
    MP = M @ P
    shift = []
    shape = []

    for row in MP:
        if min(row) < 0:
            shift.append(min(row) * -1)
        else:
            shift.append(0)
    shifted_MP = []

    for i, rw in enumerate(MP):
        shifted_MP.append(rw + shift[i])
    for row_shape in shifted_MP:
        shape.append(max(row_shape))

    x_cols, y_rows = shape
    output = np.zeros((y_rows + 1, x_cols + 1), dtype=img.dtype)

    X_vals = []
    Y_vals = []

    P_col_x = []
    P_col_y = []

    for i, rows in enumerate(shifted_MP):
        for c in rows:
            if i == 0:
                X_vals.append(c)
            if i == 1:
                Y_vals.append(c)
    for j, rrow in enumerate(P):
        for ccol in rrow:
            if j == 0:
                P_col_x.append(ccol)
            if j == 1:
                P_col_y.append(ccol)

    for z in range(len(Y_vals)):
        output[Y_vals[z]][X_vals[z]] = img[P_col_y[z]][P_col_x[z]]


    return output


def num_zero(img_output):
    nom_z = 0
    for rr in img_output:
        for cccol in rr:
            if cccol == 0:
                nom_z += 1
    return nom_z



assert np.array_equal(pixel_coords(2, 3), P_hand), "pixel_coords failed to give P_hand for 2, 3"
assert np.array_equal(pixel_coords(1, 1), np.array([[0], [0]])), "pixel_coords failed to give [[0], [0]]"
assert np.array_equal(forward_map(img, R_90_ccw), np.array([[4, 1], [5, 2], [6, 3]])), "forward_map failed to give np.array([[4, 1], [5, 2], [6, 3]])) for R_90CCW image transformation"
assert np.array_equal(pixel_coords(*(np.shape(img))), P_hand), "pixel_coords failed to give P_hand for img"
assert np.array_equal(forward_map(img, S), np.array([[1, 0, 2, 0, 3], [0, 0, 0, 0, 0], [4, 0, 5, 0, 6]])), "forward_map failed to give np.array([[1, 0, 2, 0, 3], [0, 0, 0, 0, 0], [4, 0, 5, 0, 6]])) for S scaling transformation img"

assert np.array_equal(forward_map(img2, S), np.array([[4]]))
assert num_zero(forward_map(img, S)) == 9, "num_zero failed to count num of zeros in output"
# 15 slots, 6 pixels, 9 holes which is the same as P1
try:
    forward_map(S, P_hand)
except ValueError as e:
    assert str(e) == "M must be 2 X 2"
else:
    raise AssertionError("forward map failed to raise ValueError for a non 2x2 matrix")


# Holes appear when scaling by 2 because scaling increases the number of pixel slot. The image has 6 pixels, the output has 15 slots
# each of the pixels land in exactly one slot in the output, that then leave us with 9 empty slots.
#P5

print("ALL TEST PASS")

#start 12:35
#stop 12:45


test = np.array([['a', 'b', 'c'], ['d', 'e', 'f']])
tt = np.array([['a', 'b']])
print(test.dtype)
print(forward_map(tt, S))





#dead code, remove later

# assert np.array_equal(forward_map(P_hand, S), np.array([[0, 0, 0, 0, 0], [0, 0, 0, 0, 0], [0, 0, 0, 0, 0]])), "forward_map failed to give np.zeros((3, 5)) for S scaling"

# test = np.array([['a', 'b', 'c'], ['d', 'e', 'f']])



# out = np.zeros((3, 5))
# for i, row in enumerate(P_hand):
#     for col in row:
#         if i == 0:
#             x = col
#             print(f" This is x -> {x}")
#         if i == 1:
#             y = col
#             print(f" This is y -> {y}")
#             print(f"{x}, {y}") 

        # print(col)

# print(forward_map(P_hand, S))
# print(forward_map(P_hand, R_90_ccw))

# print(forward_map(img, S))
# print(forward_map(test, R_90_ccw))
# img = np.array([[7, 8],
#        [9, 5]])
# print(np.shape(img) == (2, 2))

# print(img + 1)
# v8 = img[1, 0]

# print(v8)



# print(2 * img)

# r = []
# c = []
# P = []
# for i in range(2):
#     for j in range(3):
#         r.append(j)
#         c.append(i)

# # print(r)
# # print(c)
# # P.append(r)
# # P.append(c)

# # print(P)

# np.array([[0, 2, 4, 0, 2, 4], [0, 0, 0, 2, 2, 2]])

# shape.append(max(row))

# if shift == []:
        #     shifted_MP.append(rw)
        # else:


  # for i in Y_vals:
    #     for j in X_vals:
    #         if i == j:
    #             output[][] = P[][]