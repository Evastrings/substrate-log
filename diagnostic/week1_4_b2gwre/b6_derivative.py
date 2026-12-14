

def f_of_x(x):
    return (4 * (x ** 3)) - (2 * (x ** 2)) + (7 * x) - 9

def compute_deriative(x_example, h=0.001):
    return (f_of_x(x_example + h) - f_of_x(x_example)) / h

def ff_of_x(x):
    return (1 / (x ** 2)) + (3 * (x ** 0.5))


def fcompute_deriative(x_example, h=0.001):
    return (ff_of_x(x_example + h) - ff_of_x(x_example)) / h

print(compute_deriative(2))

print(fcompute_deriative(4))






# def ff_of_x(x):
#     return (-2 / (x ** 3)) + (3 / (2 * (x ** 0.5)))

# x_example = 2
# h = 0.001
# f_of_x = (4 * (x ** 3)) - (2 * (x ** 2)) + (7 * x) - 9





























# derivative = (f_of_x(x_example + h) - f_of_x(x_example)) / h
# print(derivative)