---
title: Many sums at the same time
---

Let $M$ be an integer, $N \ge 1$, and let $a_n$ be complex numbers for $M < n \le M + N$. In this chapter
$$ S(\alpha) = \sum_{n = M + 1}^{M + N} a_n \, e(n\alpha) . $$ {#eq:anls-sum}
The function $S$ has the period 1. So a point $\alpha$ is a point on a circle of length 1.

## One point, all points, some points

For one point the inequality of Cauchy and Schwarz (@thm:cauchy-schwarz) gives
$$ |S(\alpha)|^2 \le N \sum_n |a_n|^2 , $$ {#eq:anls-trivial}
with equality for $a_n = e(-n\alpha)$. For the mean over all points we multiply out. The integral of $e((n - m)\alpha)$ over $[0, 1]$ is 1 for $n = m$ and 0 otherwise, so
$$ \int_0^1 |S(\alpha)|^2 \, d\alpha = \sum_n |a_n|^2 . $$ {#eq:anls-parseval}
The mean is smaller than the largest possible value by the factor $N$. Now take $R$ points $\alpha_1, \dots, \alpha_R$. We look for the smallest number $\Delta$ such that
$$ \sum_{r = 1}^R |S(\alpha_r)|^2 \le \Delta \sum_{n = M + 1}^{M + N} |a_n|^2 \quad\text{for all } a_n . $$ {#eq:anls-ls}
An inequality of this form is a **large sieve inequality**. The trivial bound is $\Delta \le RN$.

::: example
Take $N = 4$ and the points $0$ and $\frac12$. Put $u = a_2 + a_4$ and $v = a_1 + a_3$. Then $S(0) = u + v$ and $S(\frac12) = u - v$, and
$$ |S(0)|^2 + |S(\tfrac12)|^2 = 2|u|^2 + 2|v|^2 \le 4 \sum_n |a_n|^2 . $$
The best constant is 4, and the trivial one is 8. The two sums cannot both be large: $S(0)$ is largest for equal coefficients, and then $S(\frac12) = 0$.
:::

## A hundred terms and 32 points

The next table takes the 32 fractions of @fig:anls-opening and five sequences with $N = 100$. The last column is the quotient of $\sum_r |S(\alpha_r)|^2$ by $\sum_n |a_n|^2$.

| Coefficients $a_n$ for $1 \le n \le 100$ | $\sum_n \lvert a_n \rvert^2$ | Quotient |
| --- | --- | --- |
| $a_n = 1$ | 100 | 100.40 |
| $a_n = \Lambda(n)$ | 321.49 | 82.68 |
| $a_n = 1$ for a prime $n$, 0 otherwise | 25 | 78.32 |
| $a_n = 1$ for a square $n$, 0 otherwise | 10 | 62.00 |
| random signs $a_n = \pm 1$ | 100 | 33.92 |

The trivial bound for the quotient is $32 \cdot 100 = 3200$. The best constant for these points is 137.05 (Section 10.9), and the theorem of Section 10.3 gives 189.

Here is a reason for a bound of this size. A sum with $N$ terms changes little when $\alpha$ moves by much less than $\frac1N$. So a large value at $\alpha_r$ makes $|S|^2$ large on an interval of length about $\frac1N$ around $\alpha_r$. If the points are further apart than $\frac1N$, then these intervals are disjoint, and their total share is bounded by @eq:anls-parseval. This suggests $\Delta$ about $N$. If the points are at the distance $\delta < \frac1N$, then only intervals of length $\delta$ are disjoint, and this suggests $\Delta$ about $\frac1\delta$. The result is that $\Delta = N + \frac1\delta$ is always enough.

## Why is it a sieve?

Let $\mathcal Z$ be a set of integers in the interval $(M, M + N]$, and let $a_n = 1$ for $n \in \mathcal Z$ and $a_n = 0$ otherwise. Then $S(0)$ and $\sum |a_n|^2$ are both the number $Z$ of elements. Suppose that all elements of $\mathcal Z$ are odd. Then $S(\frac12) = -Z$. A set that misses a class modulo $p$ is not spread evenly over the classes, and this makes $S(\frac ap)$ large for some $a$. If many primes contribute, then @eq:anls-ls says that $Z^2$ times something large is at most $\Delta Z$. So $Z$ is small.

Linnik found this in 1941 [@linnik1941]. His sieve was *large* because it could remove many classes modulo each prime, for example half of them. The older sieve of Brun removes only a few classes modulo each prime.

::: check chk:anls-opening
1. Let $N = 2$ and take the points $0$ and $\frac12$. Find the best constant $\Delta$.
2. Take the $N$ points $\frac rN$ for $1 \le r \le N$. Show that $\sum_r |S(\frac rN)|^2 = N \sum_n |a_n|^2$.
:::
