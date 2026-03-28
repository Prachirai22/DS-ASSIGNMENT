"""
QUESTION
Implement binary search recursively and explain why it is O(log n).

What To Implement
Implement binarySearch(arr, key, low, high) returning index or-1. Explain recurrence
intuition: T(n)=T(n/2)+O(1).

Input / Output expectation
Input: sorted list + key. Output: index or-1, including empty list and missing key cases.

SOLUTION : 
"""

def binary_search(arr, key, low, high):

    # Base Case: element not found
    if low > high:
        return -1

    # Find middle index
    mid = (low + high) // 2

    # If element found
    if arr[mid] == key:
        return mid

    # Search left half
    elif key < arr[mid]:
        return binary_search(arr, key, low, mid - 1)

    # Search right half
    else:
        return binary_search(arr, key, mid + 1, high)

n = int(input("Enter number of elements: "))

arr = []
print("Enter elements in sorted order:")
for i in range(n):
    arr.append(int(input()))

key = int(input("Enter element to search: "))

result = binary_search(arr, key, 0, n - 1)

if result != -1:
    print("Element found at index:", result)
else:
    print("Element not found (returns -1)")

print("\nRecurrence Relation:")
print("T(n) = T(n/2) + O(1)")

print("\nExplanation:")
print("At each step, the array is divided into two halves.")
print("Only one half is processed further.")
print("So problem size reduces from n → n/2 → n/4 → ...")
print("This continues until 1 element remains.")

print("\nTime Complexity: O(log n)")
print("Space Complexity: O(log n) (due to recursion stack)")