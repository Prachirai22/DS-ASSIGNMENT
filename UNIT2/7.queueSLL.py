"""
QUESTION 
Implement queue with head+tail pointers and connect to BFS usage.

What To Implement
Implement Queue with enqueue, dequeue, front. Ensure O(1) enqueue via tail pointer.

Input / Output expectation
Input: operation sequence. Output: removed values + current front + final state

SOLUTION :
"""

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Queue:
    def __init__(self):
        self.head = None   
        self.tail = None   

    def enqueue(self, value):
        new = Node(value)
        if self.tail is None:
            self.head = self.tail = new
        else:
            self.tail.next = new
            self.tail = new

    def dequeue(self):
        if self.head is None:
            return None
        val = self.head.data
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        return val

    def front(self):
        if self.head is None:
            return None
        return self.head.data

    def display(self):
        temp = self.head
        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("None")

q = Queue()

n = int(input("Enter number of operations: "))

for _ in range(n):
    op = input("Enter operation (enqueue/dequeue/front): ")

    if op == "enqueue":
        val = int(input("Enter value: "))
        q.enqueue(val)

    elif op == "dequeue":
        print("Removed:", q.dequeue())

    elif op == "front":
        print("Front:", q.front())

    q.display()