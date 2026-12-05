import numpy as np

# Sample 2D array (2 rows, 3 columns)
arr_2d = np.array([[1, 2, 3],
                   [4, 5, 6]])

# 1. Using ravel() - Fastest, returns a memory view if possible
arr_1d = arr_2d.ravel()

# 2. Using flatten() - Always creates a completely separate copy
arr_1d_copy = arr_2d.flatten()

# 3. Using reshape(-1) - Clean shorthand, returns a view if possible
arr_1d_reshaped = arr_2d.reshape(-1)

print(arr_1d)
# Output: [1 2 3 4 5 6]
print(len(arr_1d))