"""
QUESTION 
Practice 2D arrays for real-world tabular data and understand traversal complexity.

What To Implement
Create a matrix and implement: row sum, column sum, search for a value, and transpose
(conceptual output).

Input / Output expectation
Input: matrix. Output: computed sums + search result + transpose preview

SOLUTION :
"""
rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))

matrix = []

print("Enter matrix values:")
for i in range(rows):
    row = list(map(int, input().split()))
    matrix.append(row)

print("\nMatrix is:")
for r in matrix:
    print(r)

# Row sum
print("\nRow sums:")
for i in range(rows):
    s = 0
    for j in range(cols):
        s += matrix[i][j]
    print(f"Row {i} sum = {s}")
print("Complexity: O(rows * cols)\n")


# Column sum
print("Column sums:")
for j in range(cols):
    s = 0
    for i in range(rows):
        s += matrix[i][j]
    print(f"Column {j} sum = {s}")
print("Complexity: O(rows * cols)\n")


# Search element
key = int(input("Enter element to search: "))
found = False

for i in range(rows):
    for j in range(cols):
        if matrix[i][j] == key:
            print("Element found at position:", i, j)
            found = True

if not found:
    print("Element not found")

print("Complexity: O(rows * cols)\n")

# Transpose
print("Transpose:")
for j in range(cols):
    for i in range(rows):
        print(matrix[i][j], end=" ")
    print()

print("Complexity: O(rows * cols)")