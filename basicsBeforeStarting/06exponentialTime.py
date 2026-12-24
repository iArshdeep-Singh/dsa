# Exponential Time Complexity
# The running time of an algorithm doubles with each addition to the input data set.
# In simple words, when the input size is increased by 1, the number of operations can approximately double.
# Common in recursive algorithms solving combinational problems

# Example: 

<<<<<<< HEAD
<<<<<<< HEAD
def generate_subset(arr):
    print("->")
    if len(arr) == 0:
        return [[]]
    
    print("-->", arr[1:])
    smaller_subset = generate_subset(arr[1:])

    print("--->", smaller_subset, " smaller_subset")

    result = []
    print("---0-->", result, " result")

    for subset in smaller_subset:
        print("---->", subset, " subset")
        result.append(subset)
        print("---1-->", result, " result", arr)
        result.append([arr[0]] + subset)
        print("---2-->", result, " result\n")
=======
=======
>>>>>>> fffcdf50ea01ea169fad5160f66013384cf69c27

def generate_subset(arr):
    print("o1")
    if len(arr) == 0:
        return [[]]
    
    print("o2", arr[1:])
    smaller_subset = generate_subset(arr[1:])

    print("o3", smaller_subset)

    result = []

    for subset in smaller_subset:
        print("o4", subset)
        result.append(subset)
        result.append([arr[0]] + subset)
        print("result", result)
<<<<<<< HEAD
>>>>>>> fffcdf50ea01ea169fad5160f66013384cf69c27
=======
>>>>>>> fffcdf50ea01ea169fad5160f66013384cf69c27
    return result

print(generate_subset([1, 2, 3]))

<<<<<<< HEAD
<<<<<<< HEAD
# def generate_combinations(n):
#     if n == 0:
#         return 1
#     print("-|-", n)
#     return 2 * generate_combinations(n - 1)

# print(generate_combinations(3))

=======
>>>>>>> fffcdf50ea01ea169fad5160f66013384cf69c27
=======
>>>>>>> fffcdf50ea01ea169fad5160f66013384cf69c27

# Here generate_subset function calls itself, creating many overlapping calculations.



# Time and Space Complexity: O(2ⁿ) [TERRIBLE]


# VISUAL REPRESENTATION OF O(2ⁿ)
# IF n = 5, IT WILL LOOK LIKE THIS

#   2⁰⁺⁰⁼⁰  =  2⁰  = 1
#   2⁰⁺¹⁼¹  =  2¹  = 2     [ 2                 ]
#   2¹⁺¹⁼²  =  2²  = 4     [ 2 * 2             ]
#   2²⁺¹⁼³  =  2³  = 8     [ 2 * 2 * 2         ]
#   2³⁺¹⁼⁴  =  2⁴  = 16    [ 2 * 2 * 2 * 2     ]
#   2⁴⁺¹⁼⁵  =  2⁵  = 32    [ 2 * 2 * 2 * 2 * 2 ]
# 
# EVERY TIME 'n' INCREASES BY 1, THE NUMBER OF OPERATIONS DOUBLES.
# 2ⁿ⁺¹ = 2 x 2ⁿ