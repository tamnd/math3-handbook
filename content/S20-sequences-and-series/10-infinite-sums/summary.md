---
title: Summary
---

1. An infinite series $a_1 + a_2 + a_3 + \dots = \sum_{k=1}^{\infty} a_k$ has a term for every whole number $k$. Its $n$-th partial sum is $S_n = a_1 + \dots + a_n$, and $S_n = S_{n-1} + a_n$.
2. A number $S$ is the sum of the series if for every tolerance $\varepsilon > 0$ there is an $N$ such that $|S_n - S| < \varepsilon$ for every $n \ge N$. The partial sums then settle near $S$. A series has at most one sum.
3. Zeno's series has the sum 1: $\frac12 + \frac14 + \frac18 + \dots = 1$, since $|S_n - 1| = \frac1{2^n}$. In the same way $\sum \frac1{k(k + 1)} = 1$, $0.333\dots = \frac13$ and $0.999\dots = 1$. The time of Achilles is $1 + 0.1 + 0.01 + \dots = \frac{10}{9}$ s.
4. Sums of series obey the rules of finite sums: $\sum (a_k + b_k) = A + B$ and $\sum c\,a_k = cA$.
5. A series with no sum is divergent. If the partial sums pass every number, or go below every number, the series is divergent. Every arithmetic series except $0 + 0 + \dots$ is divergent.
6. The harmonic series $1 + \frac12 + \frac13 + \dots$ is divergent. The grouping of Oresme gives $H_{2^m} \ge 1 + \frac m2$. The partial sums grow slowly, like $\ln n + 0.5772$.
7. The series $1 - 1 + 1 - \dots$ is divergent, since its partial sums jump between 1 and 0. Brackets can change a divergent series, and a calculation that assumes a sum can give a false answer.
8. If a series has a sum, its terms settle near 0. The converse is false: the terms of the harmonic series settle near 0, and it has no sum.
9. If all terms are at least 0 and the partial sums stay below a bound $M$, the series has a sum, at most $M$. This rests on the completeness of the real numbers.
10. Comparison: if $0 \le a_k \le b_k$ and $\sum b_k$ has a sum, so does $\sum a_k$. If $\sum a_k$ is divergent, so is $\sum b_k$. So $\sum \frac1{k^2}$ has a sum below 2, which is $\frac{\pi^2}{6}$, and $\sum \frac1{\sqrt k}$ is divergent. The series $1 + 1 + \frac1{2!} + \frac1{3!} + \dots$ has the sum $e$.
