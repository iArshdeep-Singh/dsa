# Quadratic Time Complexity
# The number of operations grows approximately proportional to the square of the input size
# Input size is mulitiplied by itself that is why it's called Quadratic Time.

numbers = [1, 3, 5, 7, 11]

for i in numbers:
    for j in numbers:
        print("i: ", i, " j: ", j)


# Here outer loop runs 5 times and at each run the inner loop runs 5 times which becomes 5 * 5 = 25
# Bubble Sort is a good example of Quadratic notation
# If number of input is large then algorithm can become slow


# Time and Space Complexity: O(n²) [POOR]

# if there are 3 nested loops, then the time and space complexity becomes O(n³)