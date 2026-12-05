# print(1//2)
def base_converter(num):
    """
    Convert a non negative interger to binary numbers
    """
    if not isinstance(num, int):
        return 'Invalid Integer'
    if num < 0:
        return 'Enter Non Negative Integer'
    if num == 0:
        return str(num)

    result = ''
    while num != 0:
        rem = num % 2
        num //= 2
        result = str(rem) + result

    return result


tests = [0, 1, 2, 3, 4, 5, 6, 8, 10, 16, 32, 'f']

for test in tests:
    bbin = base_converter(test)
    print(f"decimal:{test:<6} -> binary:{bbin:6} ")