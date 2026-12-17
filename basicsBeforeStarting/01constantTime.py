# Constant Time Complexity
# The number of operations remains approximately the same regardless of input size.

list = [1, 3, 5, 7, 11]

print(list[2])

# Here an element is accessing from an list, so here only one operation is performed. No loops and no other operations.
# So if list has 10 elements then it takes less time and performs only one operation that is accessing element, even the list has 10 million elements then the number of operations to access an element remains same, whether there are 10 or 10 millions.

# Time and Space Compexity: O(1) [Excellent]