---
title: The proximal operator
---

Gradient descent with the step $t$ moves from $v$ to $v - t \nabla f(v)$, the minimizer of the model $f(v) + \langle \nabla f(v), x - v \rangle + \frac{1}{2t} \lVert x - v \rVert^2$. The proximal operator keeps $f$ itself in place of its tangent plane. In this section $f \colon \mathbb{R}^n \to \mathbb{R} \cup \{ +\infty \}$ is proper, convex and closed: its domain is not empty and its epigraph is a closed set (@sec:cvxf-conjugate). The value $+\infty$ lets $f$ carry a constraint.

## Definition

::: definition def:prox-operator (Proximal operator)
Let $f$ be proper, convex and closed, and let $\lambda > 0$. The **proximal operator** of $\lambda f$ is the map
$$ \operatorname{prox}_{\lambda f}(v) = \operatorname*{argmin}_{x \in \mathbb{R}^n} \Big( f(x) + \frac{1}{2\lambda} \lVert x - v \rVert^2 \Big) , \qquad v \in \mathbb{R}^n . $$ {#eq:prox-operator}
:::

::: lean def:prox-operator
:::

The point $\operatorname{prox}_{\lambda f}(v)$ balances two wishes: a small value of $f$, and a small distance from $v$. The number $\lambda$ sets the balance. As $\lambda \to 0$ the point tends to $v$, and as $\lambda$ grows it moves toward a minimizer of $f$. The name comes from J. Moreau [@moreau1965], who called the point the proximal point of $v$. The map is also called the proximal map, and we write $\operatorname{prox}_f$ for $\lambda = 1$.

::: proposition prop:prox-well-defined (The proximal operator is well defined) {lean="none: the existence of the minimizer needs an affine lower bound for a closed convex function, which Mathlib gives only when its domain is closed"}
Let $f$ be proper, convex and closed, and let $\lambda > 0$. For each $v \in \mathbb{R}^n$ the function $h(x) = f(x) + \frac{1}{2\lambda} \lVert x - v \rVert^2$ has exactly one minimizer.
:::

::: proof
*An affine function below $f$.* The conjugate $f^*$ never takes the value $-\infty$, since $f$ is proper. If $f^* = +\infty$ everywhere, then $f^{**} = -\infty$, which contradicts $f^{**} = f$ (@thm:cvxf-biconjugate). So there is a $y$ with $f^*(y) < \infty$, and @eq:cvxf-fenchel-young gives $f(x) \ge \langle y, x \rangle - f^*(y)$ for all $x$.

*Existence.* Then $h(x) \ge \langle y, x \rangle - f^*(y) + \frac{1}{2\lambda} \lVert x - v \rVert^2$, and the right side tends to $+\infty$ as $\lVert x \rVert \to \infty$. Take a point $x_0$ with $h(x_0) < \infty$. The set $S = \{ x : h(x) \le h(x_0) \}$ is not empty and is bounded, so $m = \inf h$ is finite. Choose $x_j \in S$ with $h(x_j) \to m$. On $S$ the values $f(x_j)$ lie between the affine bound and $h(x_0)$, so a subsequence has $x_j \to \bar x$ and $f(x_j) \to \varphi$. The points $(x_j, f(x_j))$ lie in the closed set $\operatorname{epi} f$, so $(\bar x, \varphi)$ does, and $f(\bar x) \le \varphi$. Hence $h(\bar x) \le \varphi + \frac{1}{2\lambda} \lVert \bar x - v \rVert^2 = \lim h(x_j) = m$.

*Uniqueness.* For any points $p$ and $q$,
$$ \Big\lVert \frac{p + q}{2} - v \Big\rVert^2 = \frac12 \lVert p - v \rVert^2 + \frac12 \lVert q - v \rVert^2 - \frac14 \lVert p - q \rVert^2 . $$
If $p \ne q$ both minimize $h$, then with the convexity of $f$ this gives $h(\frac{p + q}{2}) < \frac12 h(p) + \frac12 h(q) = m$, which is impossible.
:::

## The subgradient condition

A point $p$ is the proximal point of $v$ exactly when the gradient of the quadratic term at $p$ is balanced by a subgradient of $f$.

::: proposition prop:prox-characterization (Subgradient condition)
Let $f$ be proper, convex and closed, and let $\lambda > 0$. Then $p = \operatorname{prox}_{\lambda f}(v)$ if and only if
$$ \frac{v - p}{\lambda} \in \partial f(p) . $$ {#eq:prox-characterization}
:::

::: proof
Write $g = (v - p)/\lambda$ and $h$ as in @prop:prox-well-defined. Expand the square around $p$:
$$ \frac{1}{2\lambda} \lVert x - v \rVert^2 = \frac{1}{2\lambda} \lVert p - v \rVert^2 - \langle g, x - p \rangle + \frac{1}{2\lambda} \lVert x - p \rVert^2 . $$
If $g \in \partial f(p)$, then $f(x) \ge f(p) + \langle g, x - p \rangle$, and the sum gives $h(x) \ge h(p) + \frac{1}{2\lambda} \lVert x - p \rVert^2 \ge h(p)$.

Conversely, let $p$ minimize $h$, so $p \in \operatorname{dom} f$. Fix $x$ and $s \in (0, 1)$, and put $x_s = p + s(x - p)$. Convexity gives $f(x_s) \le f(p) + s (f(x) - f(p))$, and $h(x_s) \ge h(p)$ with the expansion gives $f(x_s) - f(p) \ge s \langle g, x - p \rangle - \frac{s^2}{2\lambda} \lVert x - p \rVert^2$. So $f(x) - f(p) \ge \langle g, x - p \rangle - \frac{s}{2\lambda} \lVert x - p \rVert^2$. Let $s \to 0$: then $g$ is a subgradient at $p$.
:::

::: lean prop:prox-characterization
:::

::: proposition prop:prox-fixed-points (Fixed points)
Let $f$ be proper, convex and closed, and let $\lambda > 0$. A point $x$ satisfies $x = \operatorname{prox}_{\lambda f}(x)$ if and only if $x$ minimizes $f$.
:::

::: proof
By @prop:prox-characterization with $v = p = x$, the point $x$ is fixed exactly when $0 \in \partial f(x)$. By the definition of a subgradient, this says $f(y) \ge f(x)$ for all $y$.
:::

::: lean prop:prox-fixed-points
:::

Repeating the map gives the proximal point method $x_{k+1} = \operatorname{prox}_{\lambda f}(x_k)$ of B. Martinet [@martinet1970] and R. Rockafellar [@rockafellar1976]. In general each of its steps is as hard as the problem, so @sec:prox-gradient applies the operator only to a part of the function whose operator is easy.

For example, let $f(x) = \max(-x, 2x)$ on $\mathbb{R}$, with $\partial f(0) = [-1, 2]$, and $\lambda = \frac12$. At $v = 2$, the candidate $p = 1$ gives $(v - p)/\lambda = 2 = f'(1)$, so $\operatorname{prox}_{\lambda f}(2) = 1$. At $v = \frac12$ the candidate $p = 0$ gives $(v - p)/\lambda = 1 \in [-1, 2]$, so $\operatorname{prox}_{\lambda f}(\frac12) = 0$. Every $v \in [-\frac12, 1]$ is sent to the kink $0$. @fig:prox-operator shows the two minimizations.

::: figure fig:prox-operator {fig=c4-prox-operator width=1}
The proximal operator of $f(x) = \max(-x, 2x)$ with $\lambda = \frac12$. Each panel draws $f$ (solid), the quadratic $(x - v)^2/(2\lambda)$ (dashed) and their sum, with its minimizer $p$ marked. (a) At $v = 2$ the sum has its minimum at $p = 1$, where $f$ is smooth with slope $2 = (v - p)/\lambda$. (b) At $v = \frac12$ the minimum is at the kink $p = 0$, and $(v - p)/\lambda = 1$ lies in $\partial f(0) = [-1, 2]$.
:::

## Examples

*The indicator of a set.* Let $C$ be a nonempty closed convex set and $\iota_C$ its indicator function (@def:cvxf-indicator).

::: proposition prop:prox-indicator-projection (The proximal operator of an indicator)
For every $\lambda > 0$, $\operatorname{prox}_{\lambda \iota_C} = P_C$, the projection onto $C$.
:::

::: proof
The function $\iota_C(x) + \frac{1}{2\lambda} \lVert x - v \rVert^2$ is $+\infty$ off $C$ and $\frac{1}{2\lambda} \lVert x - v \rVert^2$ on $C$. So its minimizer is the point of $C$ nearest to $v$, which is $P_C(v)$ by @thm:cvxs-projection.
:::

::: lean prop:prox-indicator-projection
:::

So the proximal operator extends the projection from sets to functions. The condition @eq:prox-characterization becomes $v - p \in \partial \iota_C(p)$, the normal cone of $C$ at $p$, which is @eq:cvxs-obtuse.

*The absolute value.* The proximal operator of $\lambda \lvert x \rvert$ shrinks $v$ toward $0$ by $\lambda$, and stops at $0$.

::: definition def:prox-soft-thresholding (Soft thresholding)
Let $\lambda > 0$. **Soft thresholding** at $\lambda$ is the map $S_\lambda \colon \mathbb{R} \to \mathbb{R}$ with
$$ S_\lambda(v) = \operatorname{sign}(v) \max(\lvert v \rvert - \lambda, 0) = \begin{cases} v - \lambda , & v > \lambda , \\ 0 , & \lvert v \rvert \le \lambda , \\ v + \lambda , & v < -\lambda . \end{cases} $$ {#eq:prox-soft}
For a vector, $S_\lambda$ acts on each entry.
:::

::: lean def:prox-soft-thresholding
:::

::: proposition prop:prox-soft-thresholding (The proximal operator of the 1-norm)
For $\lambda > 0$, $\operatorname{prox}_{\lambda \lvert \cdot \rvert} = S_\lambda$ on $\mathbb{R}$, and $\operatorname{prox}_{\lambda \lVert \cdot \rVert_1} = S_\lambda$ on $\mathbb{R}^n$, entry by entry.
:::

::: proof
Let $p = S_\lambda(v)$ and test @eq:prox-characterization, with $\partial \lvert \cdot \rvert (p) = \{ \operatorname{sign} p \}$ for $p \ne 0$ and $[-1, 1]$ for $p = 0$. If $v > \lambda$, then $p = v - \lambda > 0$ and $(v - p)/\lambda = 1$. If $\lvert v \rvert \le \lambda$, then $p = 0$ and $(v - p)/\lambda = v/\lambda \in [-1, 1]$. If $v < -\lambda$, then $(v - p)/\lambda = -1$. The 1-norm is a sum of functions of one entry each, so the claim for $\mathbb{R}^n$ follows from @prop:prox-separable below.
:::

::: lean prop:prox-soft-thresholding
:::

So $\operatorname{prox}_{\lvert \cdot \rvert}(3) = 2$ and $\operatorname{prox}_{\lvert \cdot \rvert}(0.5) = 0$. The interval $[-\lambda, \lambda]$ goes to $0$, and this is the source of the exact zeros in the opening example. @fig:prox-soft draws $S_1$ beside hard thresholding. The function `Soft` in `examples/C4/proximal/` is

```go file=examples/C4/proximal/proximal.go region=soft
switch {
case v > lam:
    return v - lam
case v < -lam:
    return v + lam
}
return 0
```

::: figure fig:prox-soft {fig=c4-prox-soft width=1}
(a) Soft thresholding $S_1$, the proximal operator of $\lvert x \rvert$. It is $0$ on $[-1, 1]$ and parallel to the diagonal (dotted) outside, with $S_1(3) = 2$ and $S_1(-2) = -1$. It is continuous, and $\lvert S_1(v) - S_1(w) \rvert \le \lvert v - w \rvert$. (b) Hard thresholding $H_1$, which keeps $v$ when $\lvert v \rvert > 1$ and sets it to $0$ otherwise. It jumps by $1$ at $v = \pm 1$, and it is not the proximal operator of any convex function.
:::

*A quadratic.* Let $f(x) = \frac12 x^{\mathsf T} A x + b^{\mathsf T} x$ with $A$ symmetric positive semidefinite. Then $\partial f(p) = \{ Ap + b \}$, and @eq:prox-characterization reads $v - p = \lambda (Ap + b)$, so
$$ \operatorname{prox}_{\lambda f}(v) = (I + \lambda A)^{-1} (v - \lambda b) . $$ {#eq:prox-quadratic}
For $f = \frac12 \lVert x \rVert^2$ this is $v/(1 + \lambda)$: a shrinkage by a factor, where soft thresholding shrinks by a fixed amount. A Cholesky factorization of $I + \lambda A$, done once, serves every step with the same $\lambda$.

*Separable sums.* Write $x = (x_1, \dots, x_m)$ in blocks $x_i \in \mathbb{R}^{n_i}$.

::: proposition prop:prox-separable (Separable sums)
Let $f(x) = \sum_{i=1}^m f_i(x_i)$ with each $f_i$ proper, convex and closed on $\mathbb{R}^{n_i}$. Then $\operatorname{prox}_{\lambda f}(v)$ has the blocks $\operatorname{prox}_{\lambda f_i}(v_i)$.
:::

::: proof
The function to minimize is $\sum_i \big( f_i(x_i) + \frac{1}{2\lambda} \lVert x_i - v_i \rVert^2 \big)$, a sum of terms that each depend on one block. It is minimized by minimizing each term on its own.
:::

::: lean prop:prox-separable
:::

The prox of a sum that is not separable, such as $\lVert x \rVert_1 + \iota_C(x)$, is in general not the composition of the two operators. @sec:prox-admm shows how to handle such sums.

::: check chk:prox-operator
Let $f(x) = \max(-x, 2x)$ and $\lambda = \frac12$. Compute $\operatorname{prox}_{\lambda f}(-2)$ and test it by @eq:prox-characterization. Then compute $\operatorname{prox}_{\lambda f}$ of the vector $(1.5, -0.2, -4)$ for $f = \lVert x \rVert_1$ with $\lambda = 1$, and of the same vector for $f = \frac12 \lVert x \rVert^2$ with $\lambda = 1$.
:::
