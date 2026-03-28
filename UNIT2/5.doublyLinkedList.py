"""
QUESTION 
Learn bidirectional links and correct pointer updates.

What To Implement
Implement DLL with insert after node(target,x) and delete at position(pos). Maintain
prev/next correctly.

Input / Output expectation
Input: target/position. Output: list after each operation.

SOLUTION :
"""
# Node class
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None


# Doubly Linked List
class DoublyLinkedList:
    def __init__(self):
        self.head = None

    # insert at end (for building list)
    def insert_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        temp = self.head
        while temp.next:
            temp = temp.next

        temp.next = new_node
        new_node.prev = temp

    # insert after target
    def insert_after(self, target, value):
        temp = self.head

        while temp:
            if temp.data == target:
                new_node = Node(value)

                new_node.next = temp.next
                new_node.prev = temp

                if temp.next:
                    temp.next.prev = new_node

                temp.next = new_node
                return

            temp = temp.next

        print("Target not found")

    # delete at position
    def delete_pos(self, pos):
        if self.head is None:
            print("List is empty")
            return

        temp = self.head

        if pos == 0:
            self.head = temp.next
            if self.head:
                self.head.prev = None
            return

        for i in range(pos):
            temp = temp.next
            if temp is None:
                print("Invalid position")
                return

        if temp.next:
            temp.next.prev = temp.prev

        if temp.prev:
            temp.prev.next = temp.next

    # display
    def display(self):
        temp = self.head
        while temp:
            print(temp.data, end=" <-> ")
            temp = temp.next
        print("None")

dll = DoublyLinkedList()

n = int(input("Enter number of operations: "))

for _ in range(n):
    op = input("Enter operation (insert_end / insert_after / delete): ").strip()

    if op == "insert_end":
        val = int(input("Enter value: "))
        dll.insert_end(val)

    elif op == "insert_after":
        target = int(input("Enter target value: "))
        val = int(input("Enter value to insert: "))
        dll.insert_after(target, val)

    elif op == "delete":
        pos = int(input("Enter position to delete: "))
        dll.delete_pos(pos)

    else:
        print("Invalid operation")

    print("Current List:")
    dll.display()