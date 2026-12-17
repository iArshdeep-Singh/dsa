# Exponential Time Complexity
# The running time of an algorithm doubles with each addition to the input data set.
# Common in recursive algorithms solving combinational problems

# Example: Recursive Fibonacci

def fibonacci(n):
    if n <= 1:
        return n

    return fibonacci(n - 1) + fibonacci(n - 2)

print(fibonacci(5))


# Here fibonacci function calls itself, creating many overlapping calculations.
# This function continues calling itself until 'n' becomes 1 or less than 1
# So here, 