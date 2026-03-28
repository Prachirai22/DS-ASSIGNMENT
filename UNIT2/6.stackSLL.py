"""
QUESTION 
Build stack using linked list and apply to bracket validation.

What To Implement
Implement Stack (push/pop/peek) using SLL head as top. Use it to validate (), , [] in
strings.

Input / Output expectation
Input: strings. Output: True/False for each test string

SOLUTION :
"""

# Node class
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

# Stack using Linked List
class Stack:
    def __init__(self):
        self.top = None

    def push(self, value):
        new_node = Node(value)
        new_node.next = self.top
        self.top = new_node

    def pop(self):
        if self.top is None:
            return None
        removed = self.top.data
        self.top = self.top.next
        return removed

    def peek(self):
        if self.top is None:
            return None
        return self.top.data

    def is_empty(self):
        return self.top is None


# Bracket Validation Function
def is_valid(s):
    st = Stack()

    for ch in s:
        # opening brackets
        if ch in "({[":
            st.push(ch)

        # closing brackets
        elif ch in ")}]":
            if st.is_empty():
                return False

            top = st.pop()

            if (ch == ')' and top != '(') or \
               (ch == '}' and top != '{') or \
               (ch == ']' and top != '['):
                return False

    return st.is_empty()

n = int(input("Enter number of test strings: "))

for _ in range(n):
    s = input("Enter string: ")
    print(is_valid(s))