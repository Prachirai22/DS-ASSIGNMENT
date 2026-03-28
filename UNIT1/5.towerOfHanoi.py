"""
QUESTION 
Use recursion to generate step-by-step solution and observe exponential growth.

What To Implement 
Implement Hanoi(n, src, aux, dst) and print exact move sequence for n=3. Show move
count for n=4 and infer complexity.

Input / Output expectation
Input: n. Output: move sequence for n=3 + move count for n=4 + complexity statement.

SOLUTION :
"""
def hanoi(n, source, auxiliary, destination):
    global move_count
    
    if n == 1:
        print("Move disk 1 from", source, "to", destination)
        move_count += 1
        return
    
    hanoi(n-1, source, destination, auxiliary)
    
    print("Move disk", n, "from", source, "to", destination)
    move_count += 1
    
    hanoi(n-1, auxiliary, source, destination)

print("Move sequence for n = 3:\n")
move_count = 0
hanoi(3, "A", "B", "C")

move_count = 0
hanoi(4, "A", "B", "C")
print("\nMove count for n = 4:", move_count)

print("\nFormula: 2^n - 1")
print("Time Complexity: O(2^n)")
print("Reason: Each step creates 2 recursive calls → exponential growth")