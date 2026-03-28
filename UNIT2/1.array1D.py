"""
QUESTION 
Understand how insert/delete in arrays causes shifting and impacts complexity.

What To Implement
Perform insert at start/middle/end and delete at start/middle/end. For each case, com
pute and report approximate shift count.

Input / Output expectation
Input: list + position + value. Output: updated list + shift count + complexity statement

SOLUTION :
"""

def insert(arr, pos, value):
    shifts = 0
    
    arr.append(0) 
    
    for i in range(len(arr)-1, pos, -1):
        arr[i] = arr[i-1]
        shifts += 1
    
    arr[pos] = value
    return shifts

def delete(arr, pos):
    shifts = 0
    
    for i in range(pos, len(arr)-1):
        arr[i] = arr[i+1]
        shifts += 1
    
    arr.pop()
    return shifts

arr = list(map(int, input("Enter elements: ").split()))
print("Original Array:", arr)

print("\n INSERT OPERATIONS ")

# Start
a = arr.copy()
s = insert(a, 0, 99)
print("Insert at start:", a)
print("Shifts:", s)
print("Complexity: O(n)\n")

# Middle
a = arr.copy()
mid = len(a)//2
s = insert(a, mid, 99)
print("Insert at middle:", a)
print("Shifts:", s)
print("Complexity: O(n)\n")

# End
a = arr.copy()
s = insert(a, len(a), 99)
print("Insert at end:", a)
print("Shifts:", s)
print("Complexity: O(1)\n")

#DELETE CASES
print("DELETE OPERATIONS")

# Start
a = arr.copy()
s = delete(a, 0)
print("Delete from start:", a)
print("Shifts:", s)
print("Complexity: O(n)\n")

# Middle
a = arr.copy()
mid = len(a)//2
s = delete(a, mid)
print("Delete from middle:", a)
print("Shifts:", s)
print("Complexity: O(n)\n")

# End
a = arr.copy()
s = delete(a, len(a)-1)
print("Delete from end:", a)
print("Shifts:", s)
print("Complexity: O(1)\n")