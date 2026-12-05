def vector_sum(a: list[int|float], b: list[int|float]) -> list[int|float]:
    if len(a) != len(b):
        return -1
    # result = [] 
    return [al + bl for al, bl in zip(a, b)]

    # Return the element-wise sum of vectors 'a' and 'b'.
    # If vectors have different lengths, return -1.
    

x = [1, 2, 3]
y = [4, 5, 6]
z = ["c", "t", "y"]

print(vector_sum(x, y))

# import numpy as np

# arr = np.array([[1, 2], [3, 4]])
# print(len(arr))
# arr_1d = arr.reshape(1)
# print(arr_1d)
# for i in arr:
#     print(i)

# for j in arr_1d:
#     print(j)
# print(np.ndim(arr))

# try:
#     if True:
#         raise ValueError()
# except ValueError as e:
#     print("ValueError was rasied")


mx = [3, 4, -5, 6, -110]

print(abs(max(mx, key=abs)))