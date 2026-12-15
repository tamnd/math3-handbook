---
title: Summary
---

1. At the start of the chapter, the powers $11^2 = 121$, $11^3 = 1331$ and $11^4 = 14641$ showed rows of Pascal's triangle. The reason is $11^n = (1 + 10)^n$, and in $11^5 = 161\,051$ the pattern is only hidden by carries.
2. To multiply out $(a + b)^n$, take one letter from each bracket in each possible way. Each way is a string of $n$ letters a and b, and a string with $k$ letters b gives $a^{n-k} b^k$.
3. The binomial theorem: $(a + b)^n = \sum_{k=0}^{n} \binom{n}{k} a^{n-k} b^k$. The coefficients are row $n$ of Pascal's triangle. One proof counts the strings, and another uses induction and Pascal's rule.
4. Special cases: $(1 + x)^n = \sum_{k} \binom{n}{k} x^k$, and in $(a - b)^n$ the terms with an odd $k$ are negative.
5. The general term $\binom{n}{k} a^{n-k} b^k$ gives one term without the others. The first term has $k = 0$, so the term number $k + 1$ has the index $k$.
6. Put each part of the binomial in brackets with its number and its sign, as in $(2x)^3 = 8x^3$ and $(-3)^3 = -27$. Test an expansion with $x = 1$.
7. When $b$ is small, the first terms give a good estimate, as in $1.02^{10} \approx 1 + 0.2 + 0.018 + 0.00096$.
8. $\binom{n}{k+1} = \binom{n}{k} \frac{n - k}{k + 1}$. The numbers of a row rise to the middle and fall again.
9. $\sum_k \binom{n}{k} = 2^n$, the sum with alternating signs is 0 for $n \ge 1$, and $\sum_k k \binom{n}{k} = n 2^{n-1}$. Each sum has a proof with the theorem and a proof by counting.
10. For $x \ge 0$ and $n \ge 2$, $(1 + x)^n \ge 1 + nx + \frac{n(n - 1)}{2} x^2$. So $2^n > \frac{n^2}{2}$.

## Symbols

This chapter introduces no new symbols.
