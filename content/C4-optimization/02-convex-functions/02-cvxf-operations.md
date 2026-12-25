---
title: Operations that keep convexity
---

To check @eq:cvxf-convex directly for each new function is slow. As with convex sets in @sec:cvxs-sets, it is faster to build convex functions from simple ones by operations that keep convexity. In this section all functions take values in $\mathbb{R} \cup \{ +\infty \}$.

## Sums, scaling and affine maps

::: proposition prop:cvxf-operations (Sums and affine substitution)
1. If $f_1, \dots, f_k$ are convex and $w_1, \dots, w_k \ge 0$, then $w_1 f_1 + \dots + w_k f_k$ is convex.
2. If $f \colon \mathbb{R}^m \to \mathbb{R} \cup \{ +\infty \}$ is convex, $A$ is an $m \times n$ matrix and $b \in \mathbb{R}^m$, then $g(x) = f(Ax + b)$ is convex on $\mathbb{R}^n$.
:::

::: proof
1. Multiply the inequality @eq:cvxf-convex for $f_i$ by $w_i \ge 0$ and add.
2. The map $x \mapsto Ax + b$ takes $(1 - t) x + t y$ to $(1 - t)(Ax + b) + t (Ay + b)$. So $g((1 - t) x + t y) = f((1 - t)(Ax + b) + t(Ay + b)) \le (1 - t) g(x) + t g(y)$.
:::

::: lean prop:cvxf-operations
:::

So $\lVert Ax - b \rVert$, $\lVert Ax - b \rVert^2 + \lambda \lVert x \rVert^2$ with $\lambda \ge 0$ and $\operatorname{lse}(Ax + b)$ are convex. The second function is least squares with the ridge penalty of statistics, and it returns in @sec:cvxf-strong-smooth.

## Maxima and suprema

::: proposition prop:cvxf-supremum (The supremum of convex functions is convex) {lean="none: Lean has only real valued functions whose supremum is finite at each point of a convex set, not the case with the value +infinity"}
Let $f_i$ be convex for each $i$ in a set $I$, which may be infinite. Then $f(x) = \sup_{i \in I} f_i(x)$ is convex.
:::

::: proof
The epigraph of $f$ is the intersection of the epigraphs: $f(x) \le s$ exactly when $f_i(x) \le s$ for each $i$. An intersection of convex sets is convex, so @prop:cvxf-epigraph-convex applies.
:::

A supremum of affine functions is therefore convex. @fig:cvxf-max-affine shows the case of five affine functions on $\mathbb{R}$. Chapter 1 gives a converse: by @prop:cvxs-intersection-halfspaces a closed convex set is the intersection of the half-spaces that contain it, and @sec:cvxf-conjugate applies this to the epigraph.

::: figure fig:cvxf-max-affine {fig=c4-cvxf-max-affine width=0.8}
The maximum of the five affine functions $-2x - 3$, $-x - 1$, $\frac12$, $x - 1$ and $2x - 4$ is a convex piecewise linear function. Its graph has the corners $(-2, 1)$, $(-\frac32, \frac12)$, $(\frac32, \frac12)$ and $(3, 2)$, where the active piece changes. The slopes $-2$, $-1$, $0$, $1$, $2$ increase from left to right.
:::

Two suprema that are hard to treat with derivatives:

1. The largest eigenvalue of a symmetric matrix. By the Courant-Fischer theorem of A2 (@thm:man-courant-fischer), $\lambda_{\max}(X) = \max_{\lVert v \rVert = 1} v^{\mathsf T} X v$. For each fixed $v$ the map $X \mapsto v^{\mathsf T} X v$ is linear on $\mathbb{S}^n$. So $\lambda_{\max}$ is convex on $\mathbb{S}^n$.
2. The support function of a set $S$, $\sigma_S(y) = \sup_{x \in S} \langle y, x \rangle$, is convex, as a supremum of linear functions of $y$.

## Partial minimization

A minimum of convex functions is usually not convex: $\min(x^2, (x - 2)^2)$ has two valleys. But a minimum over one block of variables of a function that is jointly convex is convex.

::: proposition prop:cvxf-partial-min (Partial minimization)
Let $f(x, y)$ be convex on $\mathbb{R}^n \times \mathbb{R}^m$, and let $g(x) = \inf_y f(x, y)$. If $g(x) > -\infty$ for all $x$, then $g$ is convex.
:::

::: proof
Let $x_1, x_2 \in \operatorname{dom} g$, let $0 \le t \le 1$ and let $\varepsilon > 0$. Choose $y_1, y_2$ with $f(x_i, y_i) \le g(x_i) + \varepsilon$. Then
$$ \begin{aligned} g((1 - t) x_1 + t x_2) &\le f((1 - t)(x_1, y_1) + t (x_2, y_2)) \\ &\le (1 - t) f(x_1, y_1) + t f(x_2, y_2) \\ &\le (1 - t) g(x_1) + t g(x_2) + \varepsilon . \end{aligned} $$
Since $\varepsilon > 0$ is arbitrary, $g$ satisfies @eq:cvxf-convex. If $x_1$ or $x_2$ is not in $\operatorname{dom} g$, the inequality is clear.
:::

::: lean prop:cvxf-partial-min
:::

The distance to a nonempty convex set $C$ is an example. The function $f(x, y) = \lVert x - y \rVert + \iota_C(y)$ is jointly convex, and its infimum over $y$ is $d(x, C) = \inf_{y \in C} \lVert x - y \rVert$. So $d(\cdot, C)$ is convex. When $C$ is closed, the infimum is attained at the projection $P_C(x)$ of @thm:cvxs-projection.

## The perspective

::: proposition prop:cvxf-perspective (The perspective of a convex function) {lean="none: Lean has only a real valued convex function on the whole space, not a function with the value +infinity"}
Let $f \colon \mathbb{R}^n \to \mathbb{R} \cup \{ +\infty \}$ be convex. Then its perspective $g(x, s) = s f(x / s)$, for $s > 0$, is convex on $\mathbb{R}^n \times (0, \infty)$.
:::

::: proof
Let $(x, s)$ and $(y, r)$ have $s, r > 0$, let $0 \le t \le 1$, and put $\sigma = (1 - t) s + t r > 0$. The weights $\alpha = (1 - t) s / \sigma$ and $\beta = t r / \sigma$ are nonnegative and add up to 1, and $((1 - t) x + t y) / \sigma = \alpha (x / s) + \beta (y / r)$. So
$$ g((1 - t)(x, s) + t (y, r)) = \sigma f(\alpha (x / s) + \beta (y / r)) \le \sigma \alpha f(x / s) + \sigma \beta f(y / r) = (1 - t) g(x, s) + t g(y, r) . $$
:::

The perspective of $f(x) = x^{\mathsf T} x$ is $x^{\mathsf T} x / s$, which is convex on $s > 0$. The perspective of $-\log x$ is $s \log (s / x)$, the relative entropy, which is convex in the pair $(x, s)$.

## Composition

A composition of convex functions need not be convex: $e^{-x}$ is convex, but $e^{-(x^2)}$ is not. The rule needs a sign of monotonicity.

::: proposition prop:cvxf-composition (Composition rules)
Let $g \colon \mathbb{R}^n \to \mathbb{R}$ and $h \colon \mathbb{R} \to \mathbb{R}$, and let $f = h \circ g$.

1. If $g$ is convex and $h$ is convex and nondecreasing, then $f$ is convex.
2. If $g$ is concave and $h$ is convex and nonincreasing, then $f$ is convex.
:::

::: proof
1. By the convexity of $g$, $g((1 - t) x + t y) \le (1 - t) g(x) + t g(y)$. Since $h$ is nondecreasing and convex,
$$ h(g((1 - t) x + t y)) \le h((1 - t) g(x) + t g(y)) \le (1 - t) h(g(x)) + t h(g(y)) . $$
2. Here $g((1 - t) x + t y) \ge (1 - t) g(x) + t g(y)$, and $h$ is nonincreasing, so the first inequality of part 1 holds again.
:::

::: lean prop:cvxf-composition
:::

So $e^{g(x)}$ is convex for a convex $g$, and $1 / g(x)$ is convex where a concave $g$ is positive, since $1/u$ is convex and decreasing on $u > 0$. The same proof works for $h$ of several variables, nondecreasing in each argument whose $g_i$ is convex and nonincreasing in each argument whose $g_i$ is concave. With $h = \operatorname{lse}$ it shows that $\log \sum_i e^{g_i(x)}$ is convex for convex $g_i$.

::: check chk:cvxf-operations
Use the rules of this section to show that $f(x) = \max(\lVert x \rVert, \, 1 - x_1) + (x_1 + x_2)^2$ is convex on $\mathbb{R}^2$.
:::
