---
title: One denominator for two numbers
---

We look for a positive integer $q$ such that $q\sqrt2$ and $q\sqrt3$ are both near integers.

## A table of best denominators

For a real number $x$ let $\lVert x \rVert$ be the distance from $x$ to the nearest integer. The error of the denominator $q$ is
$$ E(q) = \max\bigl(\lVert q\sqrt2 \rVert, \lVert q\sqrt3 \rVert\bigr) . $$ {#eq:dgeo-error}
We call $q$ a *best denominator* if $E(q) < E(q')$ for all $q'$ with $1 \leq q' < q$. A search up to $5000$ finds ten of them.

| $q$ | $1$ | $3$ | $7$ | $22$ | $34$ | $41$ | $1183$ | $1463$ | $2646$ | $4109$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $E(q)$ | $0.4142$ | $0.2426$ | $0.1244$ | $0.1127$ | $0.1103$ | $0.0172$ | $0.0161$ | $0.0097$ | $0.0091$ | $0.0035$ |

::: example ex:dgeo-41 (The denominators $41$ and $4109$)
We have $41\sqrt2 = 57.9827\ldots$ and $41\sqrt3 = 71.0140\ldots$. So $\frac{58}{41}$ and $\frac{71}{41}$ differ from the two numbers by less than $\frac{0.018}{41} < 0.0005$. For $q = 4109$ the nearest integers are $5811$ and $7117$.
:::

For one number $\alpha$ the best denominators come from the continued fraction: each [[best-approximation]] is a [[cf-convergent]] of $\alpha$ (T1, @thm:cfr-best-approximation). The convergents of $\sqrt2$ have the denominators $1, 2, 5, 12, 29, \dots$, and those of $\sqrt3$ have $1, 3, 4, 11, 15, 41, \dots$. The number $7$ is in neither list. So the two continued fractions do not give the table.

## The size of the error

How small can $E(q)$ be? The points $q(\sqrt2, \sqrt3)$ modulo $1$ with $q \leq Q$ are $Q$ points in a square of area $1$. If they are spread evenly, the smallest error should be of the size $1/\sqrt Q$. @fig:dgeo-error-plot shows the product $\sqrt q\,E(q)$.

::: figure fig:dgeo-error-plot {fig=t8-dgeo-error-plot width=0.95}
The product $\sqrt q\,E(q)$ for $q \leq 5000$, where it is below $2$, with a logarithmic axis for $q$. The best denominators are marked. By Dirichlet's theorem infinitely many points are below the line of height $1$.
:::

T2 proves this upper bound for $n$ numbers (T2, @cor:geon-dirichlet), and T1 proves it for one number (T1, @prop:cfr-dirichlet). For every integer $N \geq 1$ there is a $q \leq N^2$ with $E(q) < \frac1N$. This chapter answers three questions.

1. Is the exponent $\frac12$ the best one for two numbers? @sec:dgeo-transference proves this.
2. The numbers $\sqrt2$ and $\sqrt3$ also have small combinations: $5\sqrt2 + 4\sqrt3 = 14 - 0.00072\ldots$. Is this related to a good common denominator? A theorem on two dual lattices says yes.
3. The search tried each $q$. How can we find $4109$ without $4109$ trials? @sec:dgeo-lll needs a few dozen steps.

## Words and letters of this volume

The following conventions hold in all chapters.

- For $x \in \mathbb{R}^n$ we write $|x|_\infty = \max|x_i|$ and $|x|_2 = (x_1^2 + \dots + x_n^2)^{1/2}$. The product $x \cdot y$ is $x_1y_1 + \dots + x_ny_n$. The bars $\lVert \cdot \rVert$ always mean the distance from a real number to the nearest integer.
- A lattice $\Lambda$ in $\mathbb{R}^n$ has full rank: it is $B\mathbb{Z}^n$ for an invertible matrix $B$. Its covolume is $\operatorname{covol}(\Lambda) = |\det B|$ (T2, @def:geon-covolume).
- A *convex body* in $\mathbb{R}^n$ is a set $K$ that is compact, convex, symmetric about $0$ and has an interior point. Its volume is $\operatorname{vol} K$. The number $V_n$ is the volume of the unit ball $|x|_2 \leq 1$, so $V_1 = 2$, $V_2 = \pi$ and $V_3 = \frac{4\pi}{3}$ (N2, @thm:volume-ball).
- The function $\log$ is the natural logarithm.
- In this chapter $\alpha$ and $\beta$ are real numbers or points of $\mathbb{R}^n$, algebraic or not.

::: check chk:dgeo-opening
1. Compute $E(12)$. Why is $12$ no best denominator?
2. What are the best denominators for the pair $(\frac12, \frac13)$?
3. Show that $\lVert x + y \rVert \leq \lVert x \rVert + \lVert y \rVert$ and $\lVert kx \rVert \leq |k| \, \lVert x \rVert$ for every integer $k$.
:::
