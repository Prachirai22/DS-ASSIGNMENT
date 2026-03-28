"""
QUESTION 
Understand how dynamic arrays grow and why append is amortized O(1).

What To Implement
Implement capacity/size based DynamicArray with append (doubling resize) and pop
from end. Print (size, capacity) after each append.

Input / Output expectation
Input: sequence of appends and pops. Output: state print showing resize event(s)

SOLUTION :
"""

class DynamicArray:
    def __init__(self):
        self.data = [0] * 1
        self.size = 0
        self.capacity = 1

    def append(self, value):
        if self.size == self.capacity:
            self.resize()

        self.data[self.size] = value
        self.size += 1
        print("Added:", value, "| Size:", self.size, "| Capacity:", self.capacity)

    def resize(self):
        new_capacity = self.capacity * 2
        new_data = [0] * new_capacity

        for i in range(self.size):
            new_data[i] = self.data[i]

        self.data = new_data
        self.capacity = new_capacity
        print("Resized → New Capacity:", self.capacity)

    def pop(self):
        if self.size == 0:
            print("Array is empty")
            return

        removed = self.data[self.size - 1]
        self.size -= 1
        print("Removed:", removed, "| Size:", self.size, "| Capacity:", self.capacity)

arr = DynamicArray()

n = int(input("Enter number of operations: "))

for _ in range(n):
    op = input("Enter operation (append/pop): ").strip().lower()

    if op == "append":
        val = int(input("Enter value: "))
        arr.append(val)

    elif op == "pop":
        arr.pop()

    else:
        print("Invalid operation")

print("\nExplanation:")
print("Append is O(1) most of the time.")
print("Resize takes O(n) but happens rarely.")
print("So average (amortized) time per append = O(1).")