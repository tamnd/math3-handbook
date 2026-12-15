---
title: Summary
---

1. A recursive rule gives the first term of a sequence and a step that computes each term from the terms before it. An explicit formula gives the term $a_n$ from $n$ directly.
2. Two sequences with the same first term and the same step rule are equal (@prop:rcs-same-start). So to prove an explicit formula, check the first term and check that the formula follows the rule.
3. The towers of Hanoi need $M_n = 2^n - 1$ moves, from the rule $M_{n+1} = 2M_n + 1$.
4. The rule $a_{n+1} = ra_n + c$ with $r \ne 1$ has the fixed point $p = \frac{c}{1 - r}$, and $a_n = p + r^{n-1}(a_1 - p)$.
5. The Fibonacci sequence has $F_1 = F_2 = 1$ and $F_{n+2} = F_{n+1} + F_n$. It starts 1, 1, 2, 3, 5, 8, 13, 21, 34, 55. A rule that looks two steps back needs two first terms.
6. Leonardo of Pisa posed the problem of the rabbits in the Liber Abaci of 1202. Indian scholars counted the same numbers earlier, as rhythms of short and long syllables.
7. The number of ways to climb $n$ steps with strides of 1 and 2, or to tile a strip of length $n$ with squares and dominoes, is $F_{n+1}$. To find such a count, look at the first stride or the first tile.
8. Telescoping sums give $F_1 + \dots + F_n = F_{n+2} - 1$ and $F_1^2 + \dots + F_n^2 = F_n F_{n+1}$. Every third Fibonacci number is even.
9. Cassini's identity $F_{n+1}F_{n-1} - F_n^2 = (-1)^n$ explains the puzzle of the square of 64 and the rectangle of 65. Chapter 8 proves it.
10. The ratios $F_{n+1} / F_n$ settle near the golden ratio $\phi = \frac{1 + \sqrt5}{2} \approx 1.618$, the positive root of $x^2 = x + 1$. They are in turn above and below $\phi$.
11. Binet's formula is $F_n = \frac{\phi^n - \psi^n}{\sqrt5}$ with $\psi = \frac{1 - \sqrt5}{2}$. So $F_n$ is the whole number nearest to $\frac{\phi^n}{\sqrt5}$.
