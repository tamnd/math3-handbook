---
title: Where quasi-Monte Carlo helps, and what comes next
---

The bounds of @sec:qmcd-koksma and @sec:qmcd-halton grow like $(\log n)^d/n$. For $d = 20$ and $n = 10^6$, $(\ln n)^{20}/n$ is about $6 \cdot 10^{16}$, so these bounds say nothing at practical sizes. Yet quasi-Monte Carlo often works well in such dimensions. This section explains why, with the stock integrand of Chapter 1.

## Effective dimension

Many integrands of high nominal dimension depend on their coordinates in a simple way. Each coordinate may matter less than the one before it, or the function may be close to a sum of functions of few coordinates. Caflisch, Morokoff and Owen [@caflisch1997] made this precise with two kinds of effective dimension; see [@dick2013, Section 4.1]. We use one of them, for product functions, where it has a short form.

Let $f(x) = \prod_{j=1}^d (1 + \phi_j(x_j))$ with $\int_0^1 \phi_j = 0$ and $v_j = \int_0^1 \phi_j^2 < \infty$. Expand the product:

$$ f(x) = \sum_{u \subseteq \{1, \dots, d\}} f_u(x) , \qquad f_u(x) = \prod_{j \in u} \phi_j(x_j) . $$

For $u \ne w$ pick $j$ in one set but not in the other. Then $\int f_u f_w \, dx$ has the factor $\int_0^1 \phi_j = 0$, so the parts are orthogonal. Hence the variance splits as $\sigma^2(f) = \sum_{u \ne \emptyset} \sigma_u^2$ with $\sigma_u^2 = \prod_{j \in u} v_j$, and $\sigma^2(f) = \prod_j (1 + v_j) - 1$. The part $f_u$ depends only on the coordinates in $u$. The *superposition dimension* of $f$ at the level $0.99$ is the least $s$ such that the parts with $\lvert u \rvert \le s$ carry at least $99$ percent of $\sigma^2(f)$. The parts with $\lvert u \rvert = 1$ give the additive part of $f$ of Chapter 3, Section 3.6.

The stock integrand $g_d(x) = \prod_{j \le d} (1 + (x_j - 1/2)/j)$ has $\phi_j(t) = (t - 1/2)/j$ and $v_j = 1/(12 j^2)$. The program sums the parts by order:

| $d$ | $\sigma^2(g_d)$ | share of order 1 | share of order $\le 2$ | superposition dimension |
| --- | --- | --- | --- | --- |
| 5 | $0.125696$ | $0.970340$ | $0.999671$ | 2 |
| 10 | $0.133800$ | $0.965224$ | $0.999472$ | 2 |
| 100 | $0.141879$ | $0.960313$ | $0.999246$ | 2 |

So $g_{100}$ is a function of 100 variables, but more than $99.9$ percent of its variance lives in parts of one or two variables. A rule whose projections onto all pairs of coordinates are good integrates it well. The low-discrepancy sets of this chapter have good projections onto the first few coordinates, and lattices with decaying weights have good projections onto pairs of early coordinates by construction.

## Weights

Sloan and Woźniakowski [@sloan1998] built this idea into the function spaces. They gave coordinate $j$ a weight $\gamma_j$, as in the Korobov space of @sec:qmcd-lattice, with $\gamma_1 \ge \gamma_2 \ge \dots > 0$. In words, their result is the following, in the form of [@dick2013, Theorem 4.1]. For product weights in the weighted Sobolev spaces of that survey, there are point sets whose worst-case error is bounded independently of $d$, exactly when $\sum_j \gamma_j < \infty$. With equal weights the bound must grow with $d$; the weights $\gamma_j = 1/j$ fail, but only barely. For a rate close to $n^{-1}$ that does not depend on $d$, the stronger condition $\sum_j \gamma_j^{1/2} < \infty$ is enough [@dick2013, Section 4.1]. @thm:qmcd-cbc is a result of the same kind for the Korobov space, and its construction is explicit.

For $g_d$, the coefficient of $x_j$ is $1/j$, so we build the lattice with $\gamma_j = 1/j$. The program runs the construction of @sec:qmcd-lattice for $n = 1021$ and $\alpha = 1$, and applies ten random shifts with the seed $(2026, 9)$. It also applies the first $1021$ Halton points. Monte Carlo with the same $10 \cdot 1021 = 10210$ values would have the standard error $\sigma(g_d)/\sqrt{10210}$.

| $d$ | lattice mean | lattice standard error | Halton error | Monte Carlo standard error |
| --- | --- | --- | --- | --- |
| 5 | $0.999907$ | $1.06 \cdot 10^{-4}$ | $-4.14 \cdot 10^{-3}$ | $3.51 \cdot 10^{-3}$ |
| 10 | $0.999950$ | $1.24 \cdot 10^{-4}$ | $-7.09 \cdot 10^{-3}$ | $3.62 \cdot 10^{-3}$ |
| 20 | $1.000020$ | $1.95 \cdot 10^{-4}$ | $-1.35 \cdot 10^{-2}$ | $3.68 \cdot 10^{-3}$ |

The shifted lattice beats Monte Carlo by a factor of $33$, $29$ and $19$ in the standard error. Its error grows only a little with $d$, because the late coordinates add little variance. The Halton error grows faster: the late coordinates use large prime bases, and their projections are poor, as in @fig:qmcd-halton-projections. The weights put the effort of the construction where the function has its variance.

::: pitfall pit:qmcd-effective-dimension (A low effective dimension is a property of the integrand)
The table above shows a gain for $g_d$ because its variance sits in parts of low order. Another integrand in the same dimension may have its variance spread over all coordinates, and then quasi-Monte Carlo gains little at practical $n$. The order of the coordinates matters too, since the good projections are the early ones. Before you trust a quasi-Monte Carlo result in high dimension, estimate the error with random shifts or scrambles, as in @sec:qmcd-randomized.
:::

## What comes next

This chapter and the ones before it integrate against the uniform law on a cube, or against a law that we can sample directly. Chapter 6 turns to laws that we can only write up to a constant, such as a posterior law in statistics. There we cannot draw independent points at all. Instead we build a Markov chain whose long-run law is the target $\pi$, and we average along its path. The questions of this chapter return in a new form: how fast the averages converge, and how to estimate their error from one run.

::: check chk:qmcd-next

1. For $g_5$, what share of the variance lies in the parts of order 3 or more?
2. Why do the Halton errors in the last table grow faster with $d$ than the lattice errors?
3. Does the condition $\sum_j \gamma_j < \infty$ hold for $\gamma_j = 1/j^2$? For $\gamma_j = 1/j$?
:::
