"""
QUESTION 
Develop intuition for time/space complexity using simple loop structures and case analysis.

What To Implement
Create 4 snippets: single loop, nested loop, triangular loop, and halving loop. Count operations roughly and map to Big-O. Add best/avg/worst reasoning for linear search and
binary search

Input / Output expectation
Input: n. Output: for each snippet print estimated operation count + complexity label
+ 2-line justification

SOLUTION :
"""
# 1. Single Loop - O(n)
def single_loop(n):
    count = 0
    for i in range(n):
        count += 1
    print("Single Loop Operations:", count)
    print("Complexity: O(n)")
    print("Reason: Loop runs n times.")
    print("Each iteration does constant work.\n")


# 2. Nested Loop - O(n^2)
def nested_loop(n):
    count = 0
    for i in range(n):
        for j in range(n):
            count += 1
    print("Nested Loop Operations:", count)
    print("Complexity: O(n^2)")
    print("Reason: Outer loop runs n times.")
    print("Inner loop also runs n times → total n*n.\n")


# 3. Triangular Loop - O(n^2)
def triangular_loop(n):
    count = 0
    for i in range(n):
        for j in range(i + 1):
            count += 1
    print("Triangular Loop Operations:", count)
    print("Complexity: O(n^2)")
    print("Reason: Loop runs 1 + 2 + ... + n times.")
    print("This sum is n(n+1)/2 → quadratic growth.\n")


# 4. Halving Loop - O(log n)
def halving_loop(n):
    count = 0
    x = n
    while x > 0:
        x = x // 2
        count += 1
    print("Halving Loop Operations:", count)
    print("Complexity: O(log n)")
    print("Reason: Value is divided by 2 each step.")
    print("Number of steps is log₂(n).\n")

n = int(input("Enter value of n: "))

print("\n--- Complexity Snippets ---\n")

single_loop(n)
nested_loop(n)
triangular_loop(n)
halving_loop(n)