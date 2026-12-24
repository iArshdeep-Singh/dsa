# Recursion is programming technique in which a function calls itself repeatdly to solve a problem.
# Every recursive function generally has two important components. That are 'Base Case' and 'Recursive Case'.
# Base Case: The condition that stops recursion.
# Recursive Case: The part where the function calls itself.


def count(n):
    if n == 0:
        print("Base case reached.")
        return 2   # Base Case: To termiate the recursion

    print("Entering ", n)

    returning = count(n - 1)    # Recursive Case:     

    print("Returning ", returning)

    return 2 * returning 

print(count(3))    



# WHAT HAPPENS INTERNALLY? (Call Stack)

# Call Stack is a memory structure that keeps track of function calls. It is a mechanism used to manage function calls.
# Whenever the function calls, the computer remembers the current function so it can come back to it later.

# When 'count(3)' is called, Python starts executing the function.
# Everytime function calls itself, a new function call is placed on the call stack


# STEP 1: Function calls are added (Stack grows downward)
# 'count(3)' --- remembers state and waiting for 'count(2)' to finish.
# 'count(2)' --- remembers state and waiting for 'count(1)' to finish.
# 'count(1)' --- remembers state and waiting for 'count(0)' to finish.
# 'count(0)' --- base case reached.   
# [All recursive calls have been made]
# NOTE: The operations/procedures executes while the stack is building and also while the stack is shrinking.

# STEP 2: Functions start returning or Stack Unwinding
# [The most recent function call finishes first.]
# Now count(0) finishes and returns its value. 
# Then 'count(1)' resumes execution and finishes.
# Then 'count(2)' resumes execution and finishes.
# Finally, then 'count(3)' resumes execution and finishes.


# PHASE 1: Functions are added to the Call Stack
#  ↓   ____________                 
#  ↓  |__count(0)__|<-- n=0 • Base case reached and stack frame is created for it    
#  ↓  |__count(1)__|<-- n=1 • Paused and waiting for count(0) to call, and stack frame is created for it
#  ↓  |__count(2)__|<-- n=2 • Paused and waiting for count(1) to call, and stack frame is created for it               
#  ↓  |__count(3)__|<-- n=3 • Paused and waiting for count(2) to call, and stack frame is created for it               


# PHASE 2: Functions are removed from the Call Stack 
#  ↑   ____________
#  ↑  |__count(0)__|<-- count(0) finishes first and its stack frame is remove, return value to count(1)
#  ↑  |__count(1)__|<-- count(1) resumes and gets returned value from count(0)
#  ↑  |__count(2)__|<-- count(2) resumes and gets returned value from count(1)
#  ↑  |__count(3)__|<-- Finally count(3) resumes and gets returned value from count(2)


# NOTE: Recursion is powerful but can use a lot of memory if not carefully written.