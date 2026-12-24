# Logarithmic Time Complexity
# The input size is reduced by a constant factor at each step.

def count_digits(n):
    count = 0

    while n > 0:
        n = n // 10
        count += 1
    
    return count

print(count_digits(1000))

# Here each iteration removes one digit. As number of digits increases, iterations increase.
# Another good and classic example of Logarithmic Time is 'Binary Search'


# Time and Space Complexity: O(log n) [VERY EFFICIENT]