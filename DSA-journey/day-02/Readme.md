Here is the Big O complexity for each snippet, along with the step-by-step breakdown of why:
A. O(n) — Linear Time
for i in range(n):
    for j in range(10):
        print(i, j)

Why: The outer loop runs n times based on the input size. However, the inner loop always runs a fixed 10 times regardless of n. This gives us 10 *n total operations. In Big O notation, we drop constant factors, leaving O(n).

B. O(\log n) — Logarithmic Time
i = n
while i > 1:
    i //= 2

Why: In each iteration of the loop, i is divided by 2 ( i //= 2 ). Instead of
decreasing by a fixed subtraction, the problem size is halved at every step. The
number of times you can divide a number n by 2 before it reaches 1 is log2 (n),
which gives a logarithmic time complexity of O (log n).


c. O(n^2) — Quadratic Time
for i in range(n):
    for j in range(i):
        print(j)

Why: The outer loop runs n times. The inner loop depends on the current value of i : when i = 0 it runs O times, when i = 1 it runs 1 time, when i = 2 it runs 2 times, all the way up to n — 1 times.
This creates a sum of steps: 0 + 1 -F 2 + 3 + • • • +(n — 1), which equals n(n—l)/2 or n^2—n/2. Dropping lower-order terms and constants leaves O(n^2).
