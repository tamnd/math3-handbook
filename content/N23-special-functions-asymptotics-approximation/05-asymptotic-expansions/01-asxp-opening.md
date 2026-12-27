---
title: A divergent series that computes
---

## An integral and its series

For $x \ge 0$ let
$$ S(x) = \int_0^\infty \frac{e^{-t}}{1 + xt} \, dt . $$ {#eq:asxp-integral}
This is the number that @sec:smby-borel attaches to the series $1 - x + 2! \, x^2 - 3! \, x^3 + \cdots$ in @eq:smby-factorial. Here we start from the integral. The geometric series suggests the calculation
$$ S(x) = \int_0^\infty e^{-t} \big( 1 - xt + x^2 t^2 - \cdots \big) \, dt = 1 - x + 2! \, x^2 - 3! \, x^3 + \cdots , $$ {#eq:asxp-euler-series}
since $\int_0^\infty e^{-t} t^n \, dt = n!$. Two steps are wrong. The geometric series converges only for $t < \frac1x$, and the integral runs to infinity. And the result diverges for each $x \ne 0$, because the quotient $(n + 1) |x|$ of two consecutive terms tends to infinity.

What do the partial sums do? Let $s_N(x) = \sum_{n=0}^{N-1} (-1)^n n! \, x^n$ be the sum of the first $N$ terms. At $x = 0.1$ the integral is $S(0.1) = 0.9156333394$, and the table shows $s_N - S$.

| Terms $N$ | Sum $s_N(0.1)$ | Error $s_N - S$ |
| --- | --- | --- |
| $1$ | $1$ | $8.44 \cdot 10^{-2}$ |
| $2$ | $0.9$ | $-1.56 \cdot 10^{-2}$ |
| $5$ | $0.9164$ | $7.67 \cdot 10^{-4}$ |
| $9$ | $0.91581920$ | $1.86 \cdot 10^{-4}$ |
| $10$ | $0.91545632$ | $-1.77 \cdot 10^{-4}$ |
| $11$ | $0.91581920$ | $1.86 \cdot 10^{-4}$ |
| $15$ | $0.91614811$ | $5.15 \cdot 10^{-4}$ |
| $20$ | $0.90761371$ | $-8.02 \cdot 10^{-3}$ |

The first terms help, and the later terms do harm. @fig:asxp-terms shows the whole story on a logarithmic scale. The errors go down until $N = 10$, and then they go up without end.

::: figure fig:asxp-terms {fig=n23-asxp-terms width=0.8}
Dots: the error $|s_N(0.1) - S(0.1)|$ for $N = 1, \dots, 25$ on a logarithmic scale. Filled dots: $s_N$ is too large. Hollow dots: $s_N$ is too small. Curve: the size $N! \cdot 0.1^N$ of the first omitted term. The best number of terms is $N = 10$.
:::

## What the series says

The error has an exact formula. For $u \ne -1$ the finite geometric sum is
$$ \frac{1}{1 + u} = \sum_{n=0}^{N-1} (-u)^n + \frac{(-u)^N}{1 + u} . $$ {#eq:asxp-geometric}
We put $u = xt$, multiply by $e^{-t}$ and integrate. For $x \ge 0$ and $N \ge 0$ this gives
$$ S(x) - s_N(x) = (-x)^N \int_0^\infty \frac{t^N e^{-t}}{1 + xt} \, dt , \qquad |S(x) - s_N(x)| \le N! \, x^N . $$ {#eq:asxp-euler-remainder}

Read this bound in two ways. For a fixed $x$ and $N \to \infty$ it says nothing, because $N! \, x^N \to \infty$. But for a fixed $N$ and $x \to 0$ it says much: the error is at most a constant times $x^N$. A convergent series is a statement about $N \to \infty$ for a fixed $x$. The series @eq:asxp-euler-series is a statement about $x \to 0$ for each fixed $N$. This is the sense in which it belongs to $S$, and the next section turns it into a definition.

::: pitfall pit:asxp-more-terms (More terms are not better)
For a convergent series you can reach any accuracy with more terms. For a divergent expansion this is false. At $x = 0.1$ no partial sum comes closer to $S$ than $1.77 \cdot 10^{-4}$. To get more digits you need a smaller $x$, or another method.
:::

::: check chk:asxp-opening
1. Compute $s_4(0.05)$ by hand. What does @eq:asxp-euler-remainder say about the error?
2. For which $N$ is the bound $N! \cdot 0.2^N$ smallest?
3. Is $S(x) - s_2(x)$ positive or negative for $x > 0$? Do not compute $S$.
:::
