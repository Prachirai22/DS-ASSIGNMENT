"""
QUESTION
Learn recursion basics: base case, recursive case, and stack growth.

What To Implement
Implement factorial(n) recursively for n≥0 and reject invalid input. Draw call stack for
factorial(4) showing return values.

Input / Output expectation
Input: n. Output: factorial(n) + manual call stack trace (in notebook) + time/space
complexity statement.

SOLUTION :
"""

def factorial(n):
    
    if n < 0:
        return "Invalid Input! Factorial not defined for negative numbers."

    if n == 0 or n == 1:
        return 1
    
    return n * factorial(n - 1)



# Call Stack Trace Function

def factorial_trace(n):
    if n < 0:
        print("Invalid Input!")
        return
    
    print("Call Stack Trace:")
    
    # Manually showing stack calls
    for i in range(n, 0, -1):
        print(f"factorial({i}) calls factorial({i-1})")
    
    print("factorial(0) returns 1 (Base Case)")
    
    # Showing return values
    result = 1
    for i in range(1, n+1):
        result *= i
        print(f"Returning: {i}! = {result}")



# Main Execution 

n = int(input("Enter a number: "))

result = factorial(n)

print("Factorial Result:", result)

factorial_trace(n)

print("Time Complexity: O(n)")
print("Reason: Function calls itself n times")
print("Space Complexity: O(n)")
print("Reason: n recursive calls stored in call stack")
