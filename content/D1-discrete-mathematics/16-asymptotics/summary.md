---
title: Summary
---

- The running time of an algorithm is the largest number of steps on an input of size $n$ (@def:running-time). A loop invariant holds before and after each pass of a loop, and together with the stopping condition it proves the loop correct (@def:loop-invariant). Binary search makes at most $\lfloor \log_2 n \rfloor + 1$ rounds (@prop:asy-binary-search).
- $f(n) = O(g(n))$ means $|f(n)| \le C |g(n)|$ for all $n \ge n_0$ (@def:big-o). $\Omega$ gives the lower bound (@def:big-omega), and $\Theta$ gives both bounds (@def:big-theta). The rules for constants, sums, products, chains and sums of terms give most bounds without constants (@thm:big-o-rules), and a polynomial of degree $d$ with a positive leading coefficient is $\Theta(n^d)$ (@cor:asy-polynomial).
- Logarithms grow slower than powers, powers slower than exponentials, and exponentials slower than $n!$ (@prop:growth-hierarchy). The harmonic numbers satisfy $\ln(n + 1) \le H_n \le 1 + \ln n$ (@prop:harmonic-log), and $\log_2 n! = \Theta(n \log n)$ (@eq:asy-log-factorial).
- Insertion sort is correct, and it makes between $I$ and $I + n - 1$ comparisons on a list with $I$ inversions, $\binom{n}{2}$ in the worst case and about $n^2/4$ on average (@prop:asy-insertion-cost, @ex:asy-insertion-average).
- Merge sort is correct (@thm:merge-sort-correct), and it makes at most $n \lceil \log_2 n \rceil$ comparisons (@prop:asy-merge-cost). Measured times on our server grow with the exponents 2.09 and 0.98 (@fig:timing-plot).
- The master theorem solves $T(n) = a T(n/b) + c n^d$: the result is $\Theta(n^d)$, $\Theta(n^d \log n)$ or $\Theta(n^{\log_b a})$ as $a$ is less than, equal to or larger than $b^d$ (@thm:master-theorem). It gives $\Theta(n^{\log_2 3})$ for Karatsuba's multiplication.
- Dijkstra's algorithm finds the distances from one vertex in a graph with nonnegative weights (@thm:dijkstra-correct). It fails with negative weights (@pit:asy-negative-weights). With a binary heap it takes $O((n + m) \log n)$ steps.
- A sort by comparisons is a decision tree (@def:asy-decision-tree), and it needs at least $\lceil \log_2 n! \rceil$ comparisons in the worst case, so $\Omega(n \log n)$ (@thm:comparison-lower-bound).
- The class P holds the problems with algorithms of polynomial running time, and NP those whose answers yes have certificates that can be checked in polynomial time. The 3-coloring of graphs and the Hamiltonian cycle are NP-complete, and whether P equals NP is open.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $O(g(n))$ | a sequence that is at most a constant times the absolute value of g(n) for all large n | @sec:big-o |
| $\Omega(g(n))$ | a sequence that is at least a positive constant times the absolute value of g(n) for all large n | @sec:big-o |
| $\Theta(g(n))$ | a sequence that is both O(g(n)) and \Omega(g(n)) | @sec:big-o |
| $H_{n}$ | the n-th harmonic number 1 + 1/2 + ... + 1/n | @sec:comparing-growth |
