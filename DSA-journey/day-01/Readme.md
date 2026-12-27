DSA Journey — Day 01: Big O Notation (30 min)

Big O notation describes how the amount of work (time or space) grows as the input size $n$ grows.

Core Examples

def first(items):            # O(1): one step, whatever the size
    return items[0]

def total(items):            # O(n): one step per item
    s = 0
    for x in items:
        s += x
    return s

def pairs(items):            # O(n²): a loop inside a loop
    for a in items:
        for b in items:
            print(a, b)


Quick Comparison

Big O

Name

Growth Behavior

Example

$O(1)$

Constant

Takes roughly the same time regardless of $n$

Accessing items[0] or dictionary lookup by key

$O(n)$

Linear

Work grows in direct proportion to $n$

Scanning a list with a single loop

$O(n^2)$

Quadratic

Work grows with the square of $n$

Comparing every pair with nested loops

Practice Question

Question: What is the Big O of two separate loops over the same list, one after the other?

Answer: $O(n)$

Two separate loops back-to-back perform $n + n = 2n$ operations. In Big O notation, constant multipliers are dropped, so $O(2n)$ simplifies to $O(n)$.

What $O(n)$ means: Linear time (or linear space) — as the input size $n$ grows, the number of operations (or memory used) grows in direct proportion to $n$.

Example: Scanning an unsorted list of $n$ items to find a target value checks up to $n$ elements. If the list doubles from $10$ to $20$ items, the worst-case work roughly doubles too.

Contrast: $O(1)$ takes roughly the same time regardless of $n$ (such as dictionary lookup by key), while $O(n^2)$ grows with the square of $n$ (such as comparing every pair of items with nested loops).