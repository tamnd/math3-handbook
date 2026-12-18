---
title: Quasiconvex and log-concave functions
---

Some problems are not convex but keep one of the properties that make convex problems easy: their sublevel sets are convex. This section names two classes of such functions.

## Quasiconvex functions

::: definition def:cvxf-quasiconvex (Quasiconvex function)
A function $f \colon \mathbb{R}^n \to \mathbb{R} \cup \{ +\infty \}$ is **quasiconvex** when all its sublevel sets $\{ x : f(x) \le \alpha \}$ are convex.
:::

Every convex function is quasiconvex, by the remark after @def:cvxf-sublevel-set. The converse fails. On $\mathbb{R}$, a function is quasiconvex exactly when it decreases up to some point and increases after it, or is monotone (@exr:cvxf-quasiconvex-line). So $\sqrt{\lvert x \rvert}$, $\log x$ on $x > 0$ and the step function $\lceil x \rceil$ are quasiconvex, and none of them is convex. @fig:cvxf-quasiconvex shows the first of them with an interval as its sublevel set.

::: figure fig:cvxf-quasiconvex {fig=c4-cvxf-quasiconvex width=0.95}
(a) The function $\sqrt{\lvert x \rvert}$ is quasiconvex: its sublevel set at the level $1$ is the interval $[-1, 1]$. It is not convex, since the chord from $(0, 0)$ to $(1, 1)$ lies below the graph. (b) The level curves of $f(x, y) = (x + 1) / (y + 1)$ on the region $y > -1$ are lines through the point $(-1, -1)$, and each sublevel set is the part of the region on one side of one of these lines.
:::

::: proposition prop:cvxf-quasiconvex-max (A test for quasiconvexity)
A function $f$ is quasiconvex if and only if for all $x, y$ and $0 \le t \le 1$
$$ f((1 - t) x + t y) \le \max \big( f(x), f(y) \big) . $$ {#eq:cvxf-quasiconvex}
:::

::: proof
Let the sublevel sets be convex, and put $\alpha = \max(f(x), f(y))$. Both $x$ and $y$ lie in the sublevel set at $\alpha$, so the point $(1 - t) x + t y$ lies in it. Conversely, if @eq:cvxf-quasiconvex holds and $f(x), f(y) \le \alpha$, then $f((1 - t) x + t y) \le \alpha$.
:::

A quasiconvex function can have local minimizers that are not global, as on a flat part of $\lceil x \rceil$, and points with $\nabla f(x) = 0$ that are not minimizers, as $x^3$ at $0$. So the first-order theory of @sec:cvxf-first-order does not carry over. What carries over is this. For each $\alpha$ the question "is there an $x$ with $f(x) \le \alpha$?" is a convex feasibility problem. Bisection on $\alpha$ then finds $\min f$: if the set at level $\alpha$ is empty, the minimum is above $\alpha$, and otherwise it is at most $\alpha$. Each step halves the interval that contains the minimum.

The linear-fractional function $f(x) = (a^{\mathsf T} x + b) / (c^{\mathsf T} x + d)$ on the half-space $c^{\mathsf T} x + d > 0$ is the main example. Its sublevel set at $\alpha$ is
$$ \{ x : a^{\mathsf T} x + b \le \alpha (c^{\mathsf T} x + d) , \ c^{\mathsf T} x + d > 0 \} , $$
the intersection of two half-spaces, so it is convex. The same holds for the superlevel sets, so $f$ and $-f$ are both quasiconvex. Its minimization over a polyhedron becomes a linear program after a change of variables (@exr:cvxf-linear-fractional).

## Log-concave functions

::: definition def:cvxf-log-concave (Log-concave function)
A function $f \colon \mathbb{R}^n \to [0, \infty)$ is **log-concave** when $\log f$ is concave, with $\log 0 = -\infty$. Equivalently, for all $x, y$ and $0 \le t \le 1$,
$$ f((1 - t) x + t y) \ge f(x)^{1 - t} f(y)^t . $$ {#eq:cvxf-log-concave}
:::

So $f$ is log-concave when $-\log f$ is convex. Then $-\log f$ is quasiconvex, and the superlevel sets $\{ x : f(x) \ge \alpha \}$ of $f$ are convex. Examples:

1. The density $e^{-\lVert x \rVert^2 / 2} / (2\pi)^{n/2}$ of the standard normal distribution is log-concave, since $-\log$ of it is $\frac12 \lVert x \rVert^2$ plus a constant. More generally $e^{-g}$ is log-concave for every convex $g$.
2. The indicator $\mathbf{1}_C$ of a convex set, $1$ on $C$ and $0$ off it, is log-concave: $-\log \mathbf{1}_C = \iota_C$.
3. The logistic function $\sigma(u) = 1 / (1 + e^{-u})$ is log-concave, since $-\log \sigma(u) = \log(1 + e^{-u})$ is convex. This is the reason why the loss of logistic regression in @sec:cvxf-first-order is convex.
4. Products of log-concave functions are log-concave, since the logarithms add.

Sums of log-concave functions need not be log-concave: the sum of two normal densities with distant centres has two peaks, and its superlevel sets are not convex. A deeper fact is the theorem of Prékopa: if $f(x, y)$ is log-concave on $\mathbb{R}^n \times \mathbb{R}^m$, then $\int f(x, y) \, dy$ is log-concave in $x$ [@boyd2004, Section 3.5].

::: check chk:cvxf-quasiconvex
Is $f(x) = x_1 x_2$ quasiconvex on $\mathbb{R}^2$? Is it quasiconvex on the quadrant $x_1, x_2 > 0$? Is it log-concave there?
:::
