def fibonacci_nth_term(n):
    """
    Returns the nth term of a fibonacci sequence
    """
    if not isinstance(n, int):
        return 'Invalid Integer'
    if (n < 1):
        return 'n must be at least 1'
    last_term = 1
    prev_last_term = 0

    if n == 1:
        return prev_last_term
    if n == 2:
        return last_term

    for i in range(2, n):
        current_term = last_term + prev_last_term
        prev_last_term = last_term
        last_term = current_term
        

    return current_term

# for j in range(-3, 10):
#     print(f" fibnonacci {j}th term is -> {fibonacci_nth_term(j)}")


def fibonacci_recursion_nth_term(n):
    """
    Uses recursion to return the nth term of a fibonacci 
    """
    if not isinstance(n, int):
        return 'Invalid Integer'
    if (n < 1):
        return 'n must be at least 1'
    # last_term = 1
    # prev_last_term = 0
    if n == 1:
        return 0
    if n == 2:
        return 1

    current_term = fibonacci_recursion_nth_term(n - 1) + fibonacci_recursion_nth_term(n - 2)
    return current_term

for j in range(-3, 10):
    print(f" fibnonacci {j}th term is -> {fibonacci_recursion_nth_term(j)}")
