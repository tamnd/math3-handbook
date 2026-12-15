---
title: When the remainder does not vanish
---

Let $f$ have derivatives of all orders at $a$. The Taylor polynomials $T_n(x)$ are then the partial sums of the series
$$ \sum_{k=0}^{\infty} \frac{f^{(k)}(a)}{k!} (x - a)^k , $$
the Taylor series of $f$ at $a$. Chapter 15 studies such power series. Here we only note one fact: the series converges to $f(x)$ if and only if $R_n(x) \to 0$ as $n \to \infty$, since $f(x) - T_n(x) = R_n(x)$.

For $\exp$, $\sin$ and $\cos$ at 0 the remainder tends to 0 for each real $x$, by @ex:tay-exp-remainder. For $1/(1 - x)$ at 0 it tends to 0 for $|x| < 1$, and the series diverges for $|x| \ge 1$, by @ex:tay-polynomials. In both cases the series gives the function where it converges. The next example shows that this is not always true.

::: lemma lem:tay-exp-small (The exponential beats each power)
For each $m \ge 0$ and each real $x \ne 0$,
$$ \exp(-1/x^2) < m!\, x^{2m} . $$
:::

::: proof
By @ex:tay-exp-remainder, $\exp(s) > s^m/m!$ for all $s > 0$. Put $s = 1/x^2$. Then $\exp(1/x^2) > 1/(m!\, x^{2m})$, and we take reciprocals.
:::

::: lean lem:tay-exp-small
:::

So $|x|^{-j} \exp(-1/x^2) < m!\, |x|^{2m - j}$, and for $2m > j$ the right side tends to 0 as $x \to 0$. A negative power of $|x|$ does not prevent $\exp(-1/x^2)$ from tending to 0.

::: example ex:tay-flat (A smooth function with all derivatives 0 at 0)
Let $f(x) = \exp(-1/x^2)$ for $x \ne 0$, and $f(0) = 0$. @fig:tay-flat-function shows the graph. We show that $f$ has derivatives of all orders on $\mathbb{R}$, and that $f^{(k)}(0) = 0$ for all $k$.

For $x \ne 0$ the chain rule gives $f'(x) = 2x^{-3} \exp(-1/x^2)$. By induction, for $x \ne 0$,
$$ f^{(k)}(x) = p_k(1/x) \exp(-1/x^2) , $$
with polynomials $p_k$ such that $p_0 = 1$ and $p_{k+1}(u) = 2u^3 p_k(u) - u^2 p_k'(u)$. The induction step is the product rule and the chain rule, with the derivative $-1/x^2$ of $1/x$.

At 0 we use induction again. Let $f^{(k)}(0) = 0$. Then
$$ \frac{f^{(k)}(x) - f^{(k)}(0)}{x} = \frac{1}{x}\, p_k(1/x) \exp(-1/x^2) . $$
The right side is a sum of constant multiples of $x^{-j} \exp(-1/x^2)$, and each tends to 0 by @lem:tay-exp-small. So $f^{(k+1)}(0) = 0$.

So all Taylor polynomials of $f$ at 0 are 0, and the Taylor series of $f$ at 0 converges to 0 for each $x$. But $f(x) > 0$ for $x \ne 0$. The remainder $R_n(x) = f(x)$ does not tend to 0 for any $x \ne 0$.
:::

::: figure fig:tay-flat-function {fig=n1-flat-function width=0.9}
(a) The graph of $\exp(-1/x^2)$ on $[-4, 4]$. It tends to 1 as $|x| \to \infty$. (b) The same graph on $[-0.6, 0.6]$. Near 0 it is flatter than each power $x^{2m}$, and all its derivatives at 0 are 0.
:::

The function of @ex:tay-flat is smooth, but its values near 0 are not determined by its derivatives at 0. Add $f$ to $\exp$: the sum has the same Taylor series as $\exp$ at 0, but it is a different function. So Taylor's theorem is a statement about $T_n$ and $R_n$ for one $n$ at a time. Whether the series converges to $f$ depends on the size of $f^{(n+1)}$, as in @cor:tay-bound, and not only on its existence.

Functions such as $\exp(-1/x^2)$ have a use. With them one builds smooth functions that are 0 outside an interval and positive inside, as in @exr:tay-bump. Such bump functions are a basic tool in analysis and geometry. And the derivatives at a point of a smooth function can be any sequence of real numbers at all, as in @exr:tay-borel.

::: check chk:tay-flat
1. Compute $p_1$ and $p_2$ in @ex:tay-flat.
2. Is $g(x) = \exp(-1/x^2) + \exp(x)$ equal to the sum of its Taylor series at 0 at $x = 1$?
3. Why does @cor:tay-bound not give $R_n(x) \to 0$ for the function of @ex:tay-flat?
:::
