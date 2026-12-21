---
title: Counting points and the rank
---

Let $E$ be an elliptic curve over $\mathbb{Q}$, given by a minimal Weierstrass equation with integer coefficients and discriminant $\Delta$. For a prime $p \nmid \Delta$ the curve has good reduction at $p$ (@def:tors-good-reduction), and we write
$$ N_p = \#\tilde{E}(\mathbb{F}_p) = p + 1 - a_p $$
for the number of points of the reduced curve, with $a_p$ the trace of Frobenius of Chapter 6. Hasse's bound gives $|a_p| \le 2\sqrt{p}$ (@thm:ecff-hasse), so $N_p/p$ lies between $(1 - 1/\sqrt{p})^2$ and $(1 + 1/\sqrt{p})^2$.

## The products of Birch and Swinnerton-Dyer

Rational points of $E$ reduce to points of $\tilde{E}(\mathbb{F}_p)$. So a curve with many rational points might have, on average, a few more than $p + 1$ points modulo $p$. Birch and Swinnerton-Dyer tested this by machine. For a bound $X$ they formed
$$ P_E(X) = \prod_{p \le X, \ p \nmid \Delta} \frac{N_p}{p} . $$ {#eq:bsdm-partial-product}
If each factor were $1$ on average, the product would stay bounded. Their computations showed instead the shape
$$ P_E(X) \approx C_E \, (\log X)^r , $$ {#eq:bsdm-heuristic}
where $r$ is the rank of $E(\mathbb{Q})$ (@def:mord-rank) and $C_E$ is a constant [@birch1965]. Nobody has proved @eq:bsdm-heuristic for any curve. We treat it as an experiment, and Section 12.3 turns it into a precise conjecture.

We test it on four curves from the tables of Cremona [@cremona1997].

| Label | Equation | $\Delta$ | Rank | Generators of $E(\mathbb{Q})$ modulo torsion |
|---|---|---|---|---|
| 11a3 | $y^2 + y = x^3 - x^2$ | $-11$ | 0 | none; $E(\mathbb{Q})$ has order 5 |
| 37a | $y^2 + y = x^3 - x$ | $37$ | 1 | $(0, 0)$ |
| 389a | $y^2 + y = x^3 + x^2 - 2x$ | $389$ | 2 | $(-1, 1)$, $(0, 0)$ |
| 5077a | $y^2 + y = x^3 - 7x + 6$ | $5077$ | 3 | $(2, 0)$, $(1, 0)$, $(0, 2)$ |

Each discriminant is $\pm$ a prime, so each curve has one bad prime. The ranks and generators are those of [@cremona1997]. Section 12.3 shows that the regulators of the listed points are not 0, so the points are independent.

For 37a, Chapter 6 found $a_2 = -2$, $a_3 = -3$, $a_5 = -2$, $a_7 = -1$ and $a_{11} = -5$. All five are negative, so $N_p > p + 1$ for these primes, and the first factors of @eq:bsdm-partial-product are $5/2$, $7/3$, $8/5$, $9/7$ and $17/11$.

## Computing a_p for many primes

For $X = 10^6$ we need $a_p$ for the 78498 primes below $10^6$. Counting by Legendre symbols costs $O(p \log p)$ for each prime, and the orders of points are much faster, as in Chapter 6.

::: algorithm alg:bsdm-ap (The trace $a_p$ for one prime)
Input: a minimal Weierstrass equation with integer coefficients; a prime $p$.
1. if $p < 1000$ or $p \mid \Delta$: count the points by Legendre symbols (@alg:ecff-count; for $p = 2$ by trying the four pairs $(x, y)$) and return $p + 1 - N_p$
2. pass to the model $y^2 = x^3 - 27c_4x - 54c_6$ over $\mathbb{F}_p$
3. $L \gets 1$
4. for up to ten points $P$ of this model:
5. | find $M$ in the Hasse interval with $MP = O$ (@alg:ecff-order)
6. | $d \gets$ the order of $P$, found from $M$ by removing prime factors
7. | $L \gets \operatorname{lcm}(L, d)$
8. | if exactly one multiple $m$ of $L$ lies in $[p + 1 - 2\sqrt{p}, \, p + 1 + 2\sqrt{p}]$: return $p + 1 - m$
9. count the points as in step 1, and return $p + 1 - N_p$
:::

For $p \ge 5$ the model of step 2 is isomorphic to $E$ over $\mathbb{F}_p$ (Chapter 2), so it has $N_p$ points. So $N_p$ is a multiple of $L$ in the Hasse interval. When that interval holds one multiple of $L$, it is $N_p$. Step 9 is rarely reached. The function `Trace` of `examples/T4/lseries` implements the algorithm.

The function `Partial` computes the products as sums of logarithms, which keeps their precision.

::: algorithm alg:bsdm-partial-product (The products of Birch and Swinnerton-Dyer)
Input: a minimal Weierstrass equation; bounds $X_1 < X_2 < \dots < X_k$.
1. $s \gets 0$, $i \gets 1$
2. for each prime $p \le X_k$, in increasing order:
3. | while $i \le k$ and $p > X_i$: record $P_E(X_i) = e^s$, and $i \gets i + 1$
4. | if $p \nmid \Delta$: $s \gets s + \log((p + 1 - a_p)/p)$, with $a_p$ by @alg:bsdm-ap
5. record $e^s$ for the bounds $X_i$ that remain
:::


## The numbers

The program gives the following values of $P_E(X)$.

| Curve | Rank | $X = 10^3$ | $X = 10^4$ | $X = 10^5$ | $X = 10^6$ |
|---|---|---|---|---|---|
| 11a3 | 0 | 5.73 | 6.24 | 6.12 | 6.27 |
| 37a | 1 | 45.68 | 74.75 | 92.32 | 107.05 |
| 389a | 2 | 328.6 | 637.9 | 828.0 | 1148.7 |
| 5077a | 3 | 1829.6 | 3096.5 | 6800.7 | 11603.2 |

The product for 11a3 hovers near 6, while the others grow faster for higher rank. From $X = 10^3$ to $X = 10^6$ the number $\log X$ doubles. By @eq:bsdm-heuristic, $P_E$ should then grow by about $2^r$, which is 1, 2, 4 and 8. The table shows the factors 1.09, 2.34, 3.50 and 6.34.

The factors fluctuate, as @fig:bsdm-opening shows. A steadier measure is the least squares slope of the points $(\log\log X, \log P_E(X))$. For 61 bounds spaced evenly in $\log X$ from $10^3$ to $10^6$, the slopes are $-0.027$, $1.042$, $1.970$ and $3.089$, close to the ranks (@exr:bsdm-compute).

## Toward an L-function

Write $N_p/p$ in terms of $a_p$:
$$ \frac{N_p}{p} = 1 - \frac{a_p}{p} + \frac{1}{p} = \bigl(1 - a_p p^{-s} + p^{1 - 2s}\bigr)\Big|_{s = 1} . $$ {#eq:bsdm-np-over-p}
So $1/P_E(X)$ is a partial product of the factors $(1 - a_p p^{-s} + p^{1 - 2s})^{-1}$ at $s = 1$. Over all primes these factors give the L-function of Section 12.2. If $P_E(X)$ grows like $(\log X)^r$, then $L(E, s)$ should vanish at $s = 1$, to higher order for larger $r$. The product does not converge at $s = 1$, so this is only a guide.

::: check chk:bsdm-heuristic
1. Find the factor $N_p/p$ of $P_E(X)$ for 37a at $p = 13$, where $a_{13} = -2$.
2. Which values can the factor $N_2/2$ take for a curve with good reduction at 2?
3. If $P_E(10^3) = 5$ and the rank is 2, what does @eq:bsdm-heuristic predict for $P_E(10^6)$?
:::
