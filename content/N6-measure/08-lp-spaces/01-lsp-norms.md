---
title: The size of a function
---

In this chapter $(X, \mathcal{A}, \mu)$ is a measure space, and a function is a measurable function on $X$ with values in $[-\infty, \infty]$. The function $f$ of @fig:lsp-opening has the sizes $\int |f|$ and $(\int f^2)^{1/2}$. The same recipe works with any power $p \ge 1$.

## The norms $\lVert f \rVert_p$

::: definition def:lsp-norm ($L^p$ norm)
Let $1 \le p < \infty$. The **$L^p$ norm** of a function $f$ is
$$ \lVert f \rVert_p = \Big( \int |f|^p \, d\mu \Big)^{1/p} , $$
a number in $[0, \infty]$, with $\infty^{1/p} = \infty$.
:::

For the $f$ of @fig:lsp-opening, $\int |f|^p = \frac14 2^p + \frac34$. So $\lVert f \rVert_1 = 1.25$, $\lVert f \rVert_2 \approx 1.323$, $\lVert f \rVert_4 \approx 1.476$ and $\lVert f \rVert_{10} \approx 1.742$. As $p$ grows, the large values of $|f|$ count more and more, and the norms rise towards the height $2$ (@exr:lsp-limit-infinity).

The height should not see a null set, since a null set does not change an integral. So we measure the height up to null sets.

::: definition def:lsp-ess-sup (Essential supremum)
The **essential supremum** of a function $f$ is
$$ \lVert f \rVert_\infty = \operatorname*{ess\,sup} |f| = \inf \{ M \ge 0 : |f| \le M \text{ almost everywhere} \} , $$
with $\inf \varnothing = \infty$.
:::

The infimum is attained: $|f| \le \lVert f \rVert_\infty$ almost everywhere. Indeed, if $M = \lVert f \rVert_\infty < \infty$, the set $\{|f| > M\}$ is the union of the null sets $\{|f| > M + \frac1k\}$ for $k \ge 1$. For example, the indicator $\mathbf{1}_{\mathbb{Q}}$ on $\mathbb{R}$ has supremum $1$, but $\lVert \mathbf{1}_{\mathbb{Q}} \rVert_\infty = 0$, because $\mathbb{Q}$ is a null set.

## Counting measure and unit balls

Let $\mu$ be counting measure on $\{1, 2\}$. A function is a pair $(x, y)$, and
$$ \lVert (x, y) \rVert_p = \big( |x|^p + |y|^p \big)^{1/p}, \qquad \lVert (x, y) \rVert_\infty = \max(|x|, |y|) , $$
since the only null set is $\varnothing$. The case $p = 2$ is the length of a vector in the plane. @fig:lsp-unit-balls draws the unit balls $\{\lVert (x, y) \rVert_p \le 1\}$.

::: figure fig:lsp-unit-balls {fig=n6-lsp-unit-balls width=0.7}
The unit balls $\lVert (x, y) \rVert_p \le 1$ of the plane for $p = 1, 1.5, 2, 4$ and $\infty$, from the inside out. For $p = 1$ the ball is a square on its corner, for $p = 2$ the disc and for $p = \infty$ the square $[-1, 1]^2$. The balls grow with $p$.
:::

Counting measure on $\{1, \dots, n\}$ gives the norms of $\mathbb{R}^n$ that N2 used for $p = 1$ and $p = \infty$. Counting measure on $\mathbb{N}$ gives the sequences: $\lVert x \rVert_p = (\sum_k |x_k|^p)^{1/p}$, as in the space $\ell^p$ of N3, and $\lVert x \rVert_\infty = \sup_k |x_k|$.

## The spaces $L^p$

::: definition def:lsp-space ($L^p$ space)
Let $1 \le p \le \infty$. Call two functions equivalent when they are equal almost everywhere. The **$L^p$ space** $L^p(\mu)$ is the set of the classes of the functions $f$ with $\lVert f \rVert_p < \infty$.
:::

Equivalent functions have the same norm: for $p < \infty$ by @prop:lint-zero-ae applied to $|f|^p$, and for $p = \infty$ because the sets $\{|f| > M\}$ change by a null set. As N3 did for $L^1[a, b]$, we treat a class as a function, and we write $f \in L^p$. We write $L^p(\mathbb{R}^n)$ for Lebesgue measure $m$ on $\mathbb{R}^n$, and $L^p(E)$ for $m$ on a measurable set $E$. Then $L^1(\mu)$ is the space of integrable functions (@def:lint-integrable), with $\lVert f \rVert_1 = \int |f| \, d\mu$.

A function $f \in L^p$ is finite almost everywhere: for $p < \infty$ by @prop:lint-finite-ae applied to $|f|^p$, and for $p = \infty$ because $|f| \le \lVert f \rVert_\infty$ almost everywhere. So the sum $f + g$ of two functions of $L^p$ is defined almost everywhere. It lies in $L^p$: for $p < \infty$,
$$ |f + g|^p \le \big( 2 \max(|f|, |g|) \big)^p \le 2^p \big( |f|^p + |g|^p \big) , $$ {#eq:lsp-sum-bound}
and for $p = \infty$, $|f + g| \le \lVert f \rVert_\infty + \lVert g \rVert_\infty$ almost everywhere. Also $\lVert c f \rVert_p = |c| \, \lVert f \rVert_p$. So $L^p(\mu)$ is a vector space. Finally, $\lVert f \rVert_p = 0$ exactly when $f = 0$ almost everywhere (@prop:lint-zero-ae), that is, when $f$ is the zero of $L^p$. The triangle inequality is the one property of a norm still missing. @sec:lsp-holder proves it, and then $L^p(\mu)$ is a normed space (@def:nsp-normed-space).

::: check chk:lsp-norms
1. Find $\lVert f \rVert_1$, $\lVert f \rVert_2$ and $\lVert f \rVert_\infty$ for $f(x) = x$ on $[0, 1]$.
2. For counting measure on $\{1, 2\}$, find the three norms $\lVert (3, 4) \rVert_1$, $\lVert (3, 4) \rVert_2$ and $\lVert (3, 4) \rVert_\infty$.
3. Change $f(x) = x$ on $[0, 1]$ to the value $5$ at $x = \frac12$. Why is $\lVert f \rVert_\infty$ still $1$?
:::
