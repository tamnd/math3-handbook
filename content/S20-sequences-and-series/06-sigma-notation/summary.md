---
title: Summary
---

1. In sigma notation, $\sum_{k=m}^{n} a_k = a_m + a_{m+1} + \dots + a_n$. The letter $k$ is the index of summation, $m$ is the lower limit and $n$ is the upper limit.
2. The index is a dummy letter: any letter that has no other meaning in the sum gives the same sum. The letter that changes from term to term must be the index.
3. To write a sum with the sign, find a rule for the term at the position $k$, then the first and the last position.
4. The sum $\sum_{k=m}^{n} a_k$ has $n - m + 1$ terms. A sum with no terms, the empty sum, is 0.
5. A shift puts $j + p$ for $k$ in the term and subtracts $p$ from both limits. A reversal puts $n + 1 - k$ for $k$. Neither changes the sum.
6. Sums are linear: $\sum (c\,a_k + d\,b_k) = c\sum a_k + d\sum b_k$, and $\sum_{k=1}^{n} c = nc$.
7. A range splits: $\sum_{k=p+1}^{n} a_k = \sum_{k=1}^{n} a_k - \sum_{k=1}^{p} a_k$. The second sum stops one before the start.
8. There is no rule for products, squares or quotients: $\sum a_k b_k$ is not $\left(\sum a_k\right)\left(\sum b_k\right)$.
9. The known sums are $\sum_{k=1}^{n} k = \frac{n(n + 1)}{2}$, $\sum_{k=1}^{n} (2k - 1) = n^2$ and $\sum_{k=0}^{n-1} r^k = \frac{r^n - 1}{r - 1}$ for $r \ne 1$. With the rules they give the sum of every linear term.
10. A telescoping sum folds up: $\sum_{k=1}^{n} (b_{k+1} - b_k) = b_{n+1} - b_1$. For example, $\sum_{k=1}^{n} \frac{1}{k(k + 1)} = 1 - \frac{1}{n + 1}$.
11. Sums and differences undo each other. If $F(0) = 0$ and $F(k) - F(k - 1) = a_k$ for every $k \ge 1$, then $\sum_{k=1}^{n} a_k = F(n)$.
