---
title: "Link: approximation in numerical work"
---

Numerical analysis seldom needs the best polynomial. It needs a good one and a reliable estimate of the error. The lower bounds of this chapter show when a cheap estimate is close to the truth.

## Coefficients and the best error {#sec:chba-link-coefficients link=C1}

C1 computes with [[chebyshev-series|Chebyshev series]] $f = \sum_{k \ge 0} a_k T_k$ (@def:bap-chebyshev-series) and with interpolation at [[chebyshev-points|Chebyshev points]]. The interpolating polynomial of degree $N$ at the points $\eta_j = \cos \frac{j\pi}{N}$ is $\sum_{k=0}^N c_k T_k$, and @eq:bap-coeff-sum gives its last coefficient:
$$ c_N = \frac1N \Big( \tfrac12 f(\eta_0) - f(\eta_1) + f(\eta_2) - \dots + \tfrac12 (-1)^N f(\eta_N) \Big) . $$
For $N = n + 1$ this is the sum in @eq:chba-chebyshev-bound. So the last coefficient of the interpolation of degree $n + 1$ is a lower bound for the best error of degree $n$:
$$ |c_{n+1}| \le E_n(f) . $$ {#eq:chba-link-last}

The coefficients $a_k$ of the series give bounds from both sides. Let $p$ be the best polynomial of degree $n$. Its coefficient of $T_{n+1}$ is 0, so
$$ |a_{n+1}| = \frac2\pi \Big| \int_0^\pi (f - p)(\cos \theta) \cos (n+1) \theta \, d\theta \Big| \le \frac2\pi \, E_n(f) \int_0^\pi |\cos (n+1) \theta| \, d\theta = \frac4\pi \, E_n(f) . $$
On the other side the first $n + 1$ terms of the series are a polynomial of degree at most $n$, and $|T_k| \le 1$. If $\sum |a_k|$ converges, then
$$ \frac\pi4 \, |a_{n+1}| \le E_n(f) \le \sum_{k > n} |a_k| . $$ {#eq:chba-link-coefficients}
For $f = e^x$ the numbers are as follows.

| $n$ | $\frac\pi4 \lvert a_{n+1} \rvert$ | $\lvert c_{n+1} \rvert$ | $E_n(e^x)$ | $\sum_{k > n} \lvert a_k \rvert$ |
| --- | --- | --- | --- | --- |
| 2 | $0.0348221$ | $0.0443369$ | $0.0450174$ | $0.0504024$ |
| 4 | $4.26413 \cdot 10^{-4}$ | $5.42926 \cdot 10^{-4}$ | $5.46668 \cdot 10^{-4}$ | $5.91313 \cdot 10^{-4}$ |
| 6 | $2.51205 \cdot 10^{-6}$ | $3.19844 \cdot 10^{-6}$ | $3.21088 \cdot 10^{-6}$ | $3.40926 \cdot 10^{-6}$ |
| 8 | $8.66826 \cdot 10^{-9}$ | $1.10368 \cdot 10^{-8}$ | $1.10643 \cdot 10^{-8}$ | $1.16134 \cdot 10^{-8}$ |

If the coefficients fall fast, the first coefficient that is left out is almost the best error. This is the usual rule for the choice of a degree: compute the coefficients for some $N$, look where they fall below the tolerance, and cut the sum there. By @eq:chba-link-coefficients no other polynomial of the same degree does much better.

*The limits of the rule.* The bound @eq:chba-link-last can be useless. For an even function and even $n$ the number $c_{n+1}$ is 0. For $\frac{1}{1 + 25x^2}$ and $n = 10$ one has to use $E_{10} = E_{11}$ and $|c_{12}| = 0.0364558$, and the true value is $0.0659229$ (@ex:chba-pole). If the coefficients fall slowly, the two sides of @eq:chba-link-coefficients are far apart. For $|x|$ and odd $n$ the left side has the size $n^{-2}$ and the right side has the size $n^{-1}$.

The [[remez-algorithm|Remez algorithm]] of C1 is the form of @alg:chba-exchange that exchanges all points at once. The number $\Lambda$ of @eq:chba-near-best is the [[lebesgue-constant|Lebesgue constant]] of the points, and @prop:bap-near-best has a bound for it that grows like $\ln n$. The [[minimax-approximation|minimax approximation]] of C1 is our best polynomial.

Nothing later depends on this section.

::: check chk:chba-link-numerical-approximation
1. Let $f = T_{n+1}$. What are the four numbers in @eq:chba-link-last and @eq:chba-link-coefficients? Is the factor $\frac\pi4$ needed here?
2. All coefficients of $f$ satisfy $|a_k| \le 2 \rho^{-k}$ with $\rho = 1.5$. Which degree is enough for an error of $10^{-6}$?
:::
