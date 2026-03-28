"""
QUESTION 
Implement dynamic insertion and deletion without shifting.

What you will implement (in lab)
Implement SLL with insert at beginning, insert at end, delete by value, traverse. Handle
missing values safely.

Input / Output expectation
Input: operation sequence. Output: list after each operation.

SOLUTION :
"""

# Node class
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


# Linked List class
class LinkedList:
    def __init__(self):
        self.head = None

    # insert at beginning
    def insert_begin(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    # insert at end
    def insert_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        temp = self.head
        while temp.next:
            temp = temp.next

        temp.next = new_node

    # delete by value
    def delete(self, value):
        temp = self.head

        # if head is to be deleted
        if temp and temp.data == value:
            self.head = temp.next
            return

        prev = None
        while temp and temp.data != value:
            prev = temp
            temp = temp.next

        if temp is None:
            print("Value not found")
            return

        prev.next = temp.next

    # display list
    def display(self):
        temp = self.head
        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("None")

ll = LinkedList()

n = int(input("Enter number of operations: "))

for _ in range(n):
    op = input("Enter operation (insert_begin / insert_end / delete): ").strip()

    if op == "insert_begin":
        val = int(input("Enter value: "))
        ll.insert_begin(val)

    elif op == "insert_end":
        val = int(input("Enter value: "))
        ll.insert_end(val)

    elif op == "delete":
        val = int(input("Enter value to delete: "))
        ll.delete(val)

    else:
        print("Invalid operation")

    print("Current List:")
    ll.display()