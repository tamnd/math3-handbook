---
title: Convex functions and their epigraphs
---

Recall from N2 that a function $f \colon C \to \mathbb{R}$ on a convex set $C \subseteq \mathbb{R}^n$ is [[convex-function-rn|convex]] when
$$ f((1 - t) x + t y) \le (1 - t) f(x) + t f(y) \qquad \text{for all } x, y \in C \text{ and } 0 \le t \le 1 $$ {#eq:cvxf-convex}
(@def:convex-function-rn). The chord between two points of the graph lies on or above the graph. A function $f$ is concave when $-f$ is convex. In one variable this is the [[convex-function|convex function]] of N1, and N1 proved Jensen's inequality for it (@prop:jensen-finite).

## Values in the extended line

An optimization problem often has constraints: minimize $f(x)$ over the points $x$ of a convex set $C$. It is useful to write such a problem as one function on all of $\mathbb{R}^n$. For this we allow the value $+\infty$, with the rules $a + \infty = \infty$ for real $a$, $t \cdot \infty = \infty$ for $t > 0$ and $0 \cdot \infty = 0$.

::: definition def:cvxf-extended (Extended-valued convex function)
A function $f \colon \mathbb{R}^n \to \mathbb{R} \cup \{ +\infty \}$ is convex when @eq:cvxf-convex holds for all $x, y \in \mathbb{R}^n$. Its domain is the set $\operatorname{dom} f = \{ x : f(x) < \infty \}$. The function is proper when its domain is not empty.
:::

::: lean def:cvxf-extended
:::

The domain of a convex function is a convex set: if $f(x)$ and $f(y)$ are finite, then the right side of @eq:cvxf-convex is finite. A convex function $f$ on a convex set $C$ becomes a function on $\mathbb{R}^n$ with the value $+\infty$ outside $C$. The simplest case is the function that is 0 on $C$.

::: definition def:cvxf-indicator (Indicator function of a set)
The **indicator function of a set** $C \subseteq \mathbb{R}^n$ is $\iota_C(x) = 0$ for $x \in C$ and $\iota_C(x) = +\infty$ for $x \notin C$.
:::

::: lean def:cvxf-indicator
:::

The function $\iota_C$ is convex exactly when $C$ is convex. The problem of minimizing $f$ over $C$ is the problem of minimizing $f + \iota_C$ over $\mathbb{R}^n$, with no constraint. Chapter 10 uses this form.

## The epigraph

::: definition def:cvxf-epigraph (Epigraph)
The **epigraph** of $f \colon \mathbb{R}^n \to \mathbb{R} \cup \{ +\infty \}$ is the set
$$ \operatorname{epi} f = \{ (x, s) \in \mathbb{R}^n \times \mathbb{R} : f(x) \le s \} . $$
:::

::: lean def:cvxf-epigraph
:::

::: proposition prop:cvxf-epigraph-convex (A function is convex exactly when its epigraph is)
A function $f \colon \mathbb{R}^n \to \mathbb{R} \cup \{ +\infty \}$ is convex if and only if $\operatorname{epi} f$ is a convex subset of $\mathbb{R}^{n+1}$.
:::

::: proof
Let $f$ be convex, and let $(x, s)$ and $(y, r)$ be in $\operatorname{epi} f$. For $0 \le t \le 1$,
$$ f((1 - t) x + t y) \le (1 - t) f(x) + t f(y) \le (1 - t) s + t r , $$
so $(1 - t)(x, s) + t (y, r)$ is in $\operatorname{epi} f$. Conversely, let $\operatorname{epi} f$ be convex, let $x, y \in \operatorname{dom} f$, and let $0 \le t \le 1$. The points $(x, f(x))$ and $(y, f(y))$ are in $\operatorname{epi} f$, so their combination $((1 - t) x + t y, (1 - t) f(x) + t f(y))$ is in it too. This is @eq:cvxf-convex. If $x$ or $y$ is outside $\operatorname{dom} f$ and $0 < t < 1$, the right side of @eq:cvxf-convex is $+\infty$ and there is nothing to prove; for $t = 0$ or $t = 1$ both sides are equal.
:::

::: lean prop:cvxf-epigraph-convex
:::

@fig:cvxf-epigraph shows the epigraph of a convex function and that of a function that is not convex. With the epigraph, each statement about convex sets gives a statement about convex functions. Two of them come at once.

::: figure fig:cvxf-epigraph {fig=c4-cvxf-epigraph width=0.9}
(a) The epigraph of the convex function $f(x) = \frac12 x^2 + \frac12$ is a convex region above a parabola. (b) The epigraph of $g(x) = (x^2 - 1)^2$ has a dent between $-1$ and $1$: the segment from $(-1, 0)$ to $(1, 0)$ has both ends in it, but its midpoint $(0, 0)$ is below the graph, since $g(0) = 1$.
:::

Jensen's inequality in $\mathbb{R}^n$ follows from @lem:cvxs-combinations. Let $f$ be convex, let $x_1, \dots, x_k \in \operatorname{dom} f$, and let $\lambda_1, \dots, \lambda_k \ge 0$ add up to 1. The points $(x_i, f(x_i))$ are in the convex set $\operatorname{epi} f$, so their convex combination is in it too:
$$ f\Big( \sum_{i=1}^k \lambda_i x_i \Big) \le \sum_{i=1}^k \lambda_i f(x_i) . $$ {#eq:cvxf-jensen}

The second consequence is about the points where $f$ is small.

::: definition def:cvxf-sublevel-set (Sublevel set)
The **sublevel set** of $f$ at the level $\alpha \in \mathbb{R}$ is $\{ x : f(x) \le \alpha \}$.
:::

::: lean def:cvxf-sublevel-set
:::

If $f$ is convex and $f(x), f(y) \le \alpha$, then $f((1 - t) x + t y) \le (1 - t) \alpha + t \alpha = \alpha$. So each sublevel set of a convex function is convex. The converse fails: $f(x) = x^3$ on $\mathbb{R}$ has the sublevel sets $(-\infty, \alpha^{1/3}]$, which are convex, but $f$ is not convex. @sec:cvxf-quasiconvex studies the functions with convex sublevel sets. The set of the minimizers of a convex function $f$ is the sublevel set at the level $\min f$, so it is convex too.

## Examples

Here are the convex functions that the rest of the book uses most. The proofs either check @eq:cvxf-convex directly, or use the tests of @sec:cvxf-first-order.

1. An affine function $f(x) = \langle a, x \rangle + b$ is convex and concave, with equality in @eq:cvxf-convex.
2. Each norm is convex. By the triangle inequality and homogeneity, $\lVert (1 - t) x + t y \rVert \le (1 - t) \lVert x \rVert + t \lVert y \rVert$.
3. For a matrix $A$ and a vector $b$, the function $f(x) = \lVert Ax - b \rVert^2$ is convex. Its Hessian $2 A^{\mathsf T} A$ is positive semidefinite, so @prop:ext-convex-hessian applies. This is the function of least squares.
4. The maximum of affine functions $f(x) = \max_i \, (\langle a_i, x \rangle + b_i)$ is convex. Its epigraph is the intersection of the half-spaces $\{ (x, s) : \langle a_i, x \rangle + b_i \le s \}$, a polyhedron.
5. The function $f(x) = -\log x$ on $(0, \infty)$ is convex, since $f''(x) = 1/x^2 > 0$.
6. The negative entropy $f(x) = \sum_i x_i \log x_i$ on $x > 0$ is convex. Its Hessian is the diagonal matrix with the entries $1/x_i > 0$. With $0 \log 0 = 0$ it extends to a continuous convex function on $x \ge 0$.
7. The function $f(X) = -\log \det X$ on the positive definite matrices of $\mathbb{S}^n$ is convex. It is enough that its restriction to each line is convex. Let $X$ be positive definite, let $V \in \mathbb{S}^n$, and let $\mu_1, \dots, \mu_n$ be the eigenvalues of $X^{-1/2} V X^{-1/2}$, with the positive definite square root of A1. Then $-\log \det (X + tV) = -\log \det X - \sum_i \log (1 + t \mu_i)$, a sum of convex functions of $t$.

## Log-sum-exp

This function appears in statistics and in Chapter 9.

::: definition def:cvxf-log-sum-exp (Log-sum-exp)
The **log-sum-exp** function is $\operatorname{lse}(x) = \log (e^{x_1} + \dots + e^{x_n})$ for $x \in \mathbb{R}^n$.
:::

::: lean def:cvxf-log-sum-exp
:::

Let $m = \max_i x_i$. The sum $e^{x_1} + \dots + e^{x_n}$ lies between $e^m$ and $n e^m$, so
$$ \max_i x_i \le \operatorname{lse}(x) \le \max_i x_i + \log n . $$ {#eq:cvxf-lse-bounds}
So log-sum-exp is a smooth function within $\log n$ of the maximum. Programs compute it as $m + \log \sum_i e^{x_i - m}$: each term $e^{x_i - m}$ is at most 1, and the sum cannot overflow.

::: proposition prop:cvxf-log-sum-exp (Log-sum-exp is convex)
Let $p = p(x)$ be the vector with the entries $p_i = e^{x_i} / \sum_j e^{x_j}$. Then $\nabla \operatorname{lse}(x) = p$ and $\nabla^2 \operatorname{lse}(x) = \operatorname{diag}(p) - p p^{\mathsf T}$, and this matrix is positive semidefinite. So $\operatorname{lse}$ is convex.
:::

::: proof
The first formula is the chain rule, and the second follows from $\partial p_i / \partial x_j = p_i \delta_{ij} - p_i p_j$. For $v \in \mathbb{R}^n$,
$$ v^{\mathsf T} (\operatorname{diag}(p) - p p^{\mathsf T}) v = \sum_i p_i v_i^2 - \Big( \sum_i p_i v_i \Big)^2 \ge 0 , $$
by Jensen's inequality @eq:cvxf-jensen for the convex function $u \mapsto u^2$ with the weights $p_i > 0$, which add up to 1. By @prop:ext-convex-hessian, $\operatorname{lse}$ is convex.
:::

::: lean prop:cvxf-log-sum-exp
:::

The vector $p(x)$ is the softmax of $x$. The quadratic form of the proof is the variance of a random variable that takes the value $v_i$ with probability $p_i$. It is 0 exactly when $v$ is a multiple of $(1, \dots, 1)$: on that line $\operatorname{lse}(x + t \mathbf{1}) = \operatorname{lse}(x) + t$, so lse is convex but not strictly convex.

::: check chk:cvxf-definition
Is $f(x, y) = \max(x + y, \, 2x - y, \, 0)$ convex? Find its sublevel set at the level 0, and say why it is convex.
:::
