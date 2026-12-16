---
title: Summary
---

1. The sum of the first $n$ squares is the square pyramidal number $P_n = 1^2 + 2^2 + \dots + n^2 = \frac{n(n + 1)(2n + 1)}{6}$. It counts the balls of a pyramid with $n$ square layers.
2. A table suggests the formula in two ways: the ratios $\frac{P_n}{T_n}$ are $\frac{2n + 1}{3}$, and the third differences of $(P_n)$ are all 2. A table is not a proof.
3. Proof by induction checks the formula: the step adds $(n + 1)^2$ and takes out the common factor $n + 1$. Three turned triangles of numbers give $3P_n = (2n + 1)T_n$ and explain the factor $2n + 1$.
4. The telescoping sum of $(k + 1)^3 - k^3 = 3k^2 + 3k + 1$ gives $(n + 1)^3 - 1 = 3P_n + 3T_n + n$, and so the formula with no guess. The same method gives the sum of every power.
5. The sum of squares lies between two pyramids: $\frac{n^3}{3} < P_n < \frac{(n + 1)^3}{3}$.
6. The sum of the first $n$ cubes is the square of the triangle number: $1^3 + 2^3 + \dots + n^3 = T_n^2 = \left(\frac{n(n + 1)}{2}\right)^2$. The odd numbers in rows of $1, 2, 3, \dots$ numbers have the row sums $1^3, 2^3, 3^3, \dots$, and a square of side $T_n$ cuts into L-shapes of areas $k^3$.
7. The rule $\sum k^3 = \left(\sum k\right)^2$ holds for the numbers $1, 2, \dots, n$ only. It is not a rule for other sums.
8. With the sum rules, the three formulas give every sum of a polynomial term of degree at most 3. For example, $\sum_{k=1}^{n} k(k + 1) = \frac{n(n + 1)(n + 2)}{3}$.
9. The tetrahedral number $\mathrm{Te}_n = T_1 + \dots + T_n = \frac{n(n + 1)(n + 2)}{6}$ counts a pile of $n$ triangle layers. A square pyramid is two triangle piles: $P_n = \mathrm{Te}_n + \mathrm{Te}_{n-1}$.
