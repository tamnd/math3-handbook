---
title: Summary
---

1. At the start of the chapter, we built rows of numbers by sums: each row starts and ends with 1, and each other number is the sum of the two numbers above it. These rows hold the binomial coefficients (@cor:pas-sums).
2. Pascal's triangle has $\binom{n}{k}$ in place $k$ of row $n$. The rows and the places start at 0. The rows are symmetric, and the sum of row $n$ is $2^n$.
3. Pascal's rule: $\binom{n}{k} = \binom{n - 1}{k - 1} + \binom{n - 1}{k}$ for $1 \le k \le n - 1$ (@thm:pas-rule). To prove it by counting, fix one object and sort the selections by whether they contain it.
4. A lattice path goes right (R) or up (U) at each step. The paths from $(0, 0)$ to $(a, b)$ match the strings of $a$ letters R and $b$ letters U, so there are $\binom{a + b}{a}$ of them (@thm:pas-paths).
5. The number of paths to a point is the sum of the numbers of paths to the point on its left and to the point below it. So the grid of path numbers is Pascal's triangle turned.
6. The hockey stick identity: $\binom{k}{k} + \binom{k + 1}{k} + \dots + \binom{n}{k} = \binom{n + 1}{k + 1}$ (@thm:pas-hockey). For $k = 1$ it gives $1 + 2 + \dots + n = \binom{n + 1}{2}$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\binom{n}{k}$ | the number in place $k$ of row $n$ of Pascal's triangle | @sec:pas-rows |
| $(a, b)$ | the point of the grid with $x = a$ and $y = b$ | @sec:pas-paths |
