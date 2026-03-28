"""
QUESTION 
Understand inefficiency of naive recursion and benefit of memoization.

What To Implement
Implement fib naive(n) and fib memo(n) with call counters. Compare call counts for
n=10,20,30 to show performance difference clearly.

Input / Output expectation
Input: n values. Output: fib(n) + calls naive + calls memo + short explanation (3 to 4 lines).

SOLUTION:
"""
naive_calls = 0

def fib_naive(n):
    global naive_calls
    naive_calls += 1

    if n <= 1:
        return n
    
    return fib_naive(n-1) + fib_naive(n-2)


memo_calls = 0

def fib_memo(n, memo):
    global memo_calls
    memo_calls += 1

    if n in memo:
        return memo[n]

    if n <= 1:
        memo[n] = n
        return n

    memo[n] = fib_memo(n-1, memo) + fib_memo(n-2, memo)
    return memo[n]


# Compare for n = 10, 20, 30
for n in [10, 20, 30]:

    naive_calls = 0
    memo_calls = 0

    result_naive = fib_naive(n)
    result_memo = fib_memo(n, {})

    print("\nFor n =", n)
    print("Fibonacci Value:", result_naive)
    print("Naive Calls:", naive_calls)
    print("Memo Calls:", memo_calls)


print("\nExplanation:")
print("Naive recursion repeats same calculations many times → very slow.")
print("Memoization stores results → avoids repetition.")
print("Thus memoization is much faster than naive recursion.") 