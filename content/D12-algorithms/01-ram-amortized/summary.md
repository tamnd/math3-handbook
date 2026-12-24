---
title: Summary
---

- The word RAM has a memory of words of $w \geq \log_2 n$ bits, and reads, writes, arithmetic, comparisons and jumps cost one step each (@def:amz-word-ram). Large numbers are counted in the bit model. Constant factors depend on details of the model, so costs are stated with $O$, $\Omega$ and $\Theta$.
- A loop is correct when an invariant holds at the start, survives each pass and gives the result at the end. It stops when a loop variant, a natural number, falls at each pass (@def:amz-variant). Euclid's algorithm makes at most $2 \lfloor \log_2 b \rfloor + 2$ passes (@prop:amz-euclid-variant), and the flag algorithm sorts three colours in $n$ passes (@alg:amz-dutch-flag). Recursive algorithms are proved by strong induction.
- The worst-case cost is the largest cost over the inputs of a size (@def:amz-worst-case), and the average-case cost is the mean over a law on them (@def:amz-average-case).
- Integrals bound sums of monotone functions from both sides (@prop:amz-sum-integral). They give $\ln(n+1) \le H_n \le 1 + \ln n$ and $\log_2 n! = n \log_2 n - n \log_2 e + O(\log n)$ (@prop:amz-log-factorial). Recurrences are solved by a guess and an induction with a fixed constant.
- Amortized costs bound the total cost of every sequence of operations (@def:amz-amortized-cost). Aggregate analysis bounds the total directly: $n$ increments of a binary counter flip $2n - s(n)$ bits (@thm:amz-counter), and $n$ appends to a doubling array cost fewer than $3n$ steps (@thm:amz-dynamic-array).
- The accounting method stores credits on the data and keeps them at least 0. Three credits for each append pay for the doubling array, and a queue made of two stacks costs at most $3e + d$ for $e$ enqueues and $d$ dequeues (@prop:amz-two-stack-queue).
- The potential method uses a function $\Phi \geq 0$ with $\Phi(D_0) = 0$ and the amortized cost $c_i + \Phi(D_i) - \Phi(D_{i-1})$ (@def:amz-potential, @thm:amz-potential-method). With $\Phi = \max(2n - c, c/2 - n)$, an array that doubles when full and halves at a load below one quarter costs at most 3 steps for each operation (@prop:amz-shrinking-array).
- Expected costs come from a random input or from random choices of the algorithm. A random permutation has $H_n$ records on average (@thm:amz-records), and so the hiring problem with a random order hires $H_n$ times on average, on every input.
- In Lean, a cost is a function written next to the algorithm. Termination of Euclid's algorithm is its variant, the flips of the counter are checked by `decide`, and `Nat.log` and `Nat.clog` are the floor and the ceiling of $\log_2$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\Phi(D)$ | the potential of a data structure $D$, a number that is at least 0 and is 0 for the start state | @sec:amz-potential |
