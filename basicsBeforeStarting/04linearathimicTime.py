# Linearathimic Time Complexity
# Combination of Linear and Logarithmic growth

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

for i in numbers:

    x = len(numbers)

    while x > i:
        x //= 2
        print(x, i)


# Here outer loop demonstrate linear time, means as input size increases, number of iterations increases.
# And inner loop is being reduced by 2 on every run. So it demonstrates Logarithmic time.
# This is combination of O(n) * O(log n) = O(n log n)
# It can slow down algorithm's performance.


# Time and Space Complexity: O(n log n) [BAD]