---
title: Differentiable convex functions
---

Most functions of the later chapters are differentiable, and for them convexity has tests by the gradient and by the Hessian. N2 proved the main ones. This section collects them, adds the monotone gradient, and draws the consequence that matters most for optimization: for a convex function, a local condition gives a global minimum.

## The tangent plane lies below the graph

In this section $C \subseteq \mathbb{R}^n$ is open and convex, and $f \colon C \to \mathbb{R}$ is differentiable.

::: theorem thm:cvxf-first-order (Condition of the first order)
1. The function $f$ is convex if and only if
$$ f(y) \ge f(x) + \langle \nabla f(x), y - x \rangle \qquad \text{for all } x, y \in C . $$ {#eq:cvxf-first-order}
2. The function $f$ is strictly convex if and only if the inequality @eq:cvxf-first-order is strict for all $x \ne y$.
:::

::: proof
Part 1 is @prop:ext-convex-tangent of N2. Part 2 is @exr:cvxf-first-order-proof.
:::

::: lean thm:cvxf-first-order
:::

The right side of @eq:cvxf-first-order is the affine function whose graph is the tangent plane at $x$. So a differentiable convex function lies above each of its tangent planes, and since equality holds at $x = y$, it is the supremum of them:
$$ f(y) = \sup_{x \in C} \big( f(x) + \langle \nabla f(x), y - x \rangle \big) . $$
The inequality @eq:cvxf-first-order turns local information at $x$, the value and the gradient, into a lower bound for $f$ on all of $C$. This is why convex problems can be solved with certainty, and the methods of Chapters 6 to 8 use the bound at each step.

## Monotone gradients

Add @eq:cvxf-first-order to the same inequality with $x$ and $y$ exchanged. The values of $f$ cancel, and what is left is a property of the map $\nabla f$ only.

::: proposition prop:cvxf-monotone-gradient (Convexity and monotone gradients)
The function $f$ is convex if and only if
$$ \langle \nabla f(x) - \nabla f(y), x - y \rangle \ge 0 \qquad \text{for all } x, y \in C . $$ {#eq:cvxf-monotone}
:::

::: proof
If $f$ is convex, add $f(y) \ge f(x) + \langle \nabla f(x), y - x \rangle$ and $f(x) \ge f(y) + \langle \nabla f(y), x - y \rangle$ to get @eq:cvxf-monotone. The converse is @exr:cvxf-monotone-convex: restrict $f$ to the segment from $x$ to $y$, and show that the derivative of $\varphi(t) = f(x + t(y - x))$ is nondecreasing.
:::

::: lean prop:cvxf-monotone-gradient
:::

A map $F \colon C \to \mathbb{R}^n$ with $\langle F(x) - F(y), x - y \rangle \ge 0$ is called monotone. For $n = 1$ the condition says $(f'(x) - f'(y))(x - y) \ge 0$, so $f'$ is nondecreasing, which is the test of N1. In $\mathbb{R}^n$ it says that the gradient never turns back: the change of the gradient between two points makes an angle of at most $90°$ with the step between them. For $f(x) = \frac12 x^{\mathsf T} A x$ with a symmetric $A$, $\nabla f(x) = Ax$, and @eq:cvxf-monotone is $(x - y)^{\mathsf T} A (x - y) \ge 0$. So the quadratic is convex exactly when $A$ is positive semidefinite.

## The test of the second order

::: proposition prop:cvxf-hessian-test (The Hessian test) {lean="none: Mathlib has the second derivative test for convexity only for functions of one real variable"}
Let $f$ be of class $C^2$ on $C$.

1. The function $f$ is convex if and only if $\nabla^2 f(x)$ is positive semidefinite for each $x \in C$.
2. If $\nabla^2 f(x)$ is positive definite for each $x \in C$, then $f$ is strictly convex.
:::

::: proof
This is @prop:ext-convex-hessian of N2, where $\nabla^2 f(x)$ is written $H_f(x)$.
:::

The converse of part 2 fails: $f(x) = x^4$ is strictly convex on $\mathbb{R}$, but $f''(0) = 0$. For the negative entropy, the Hessian is $\operatorname{diag}(1/x_1, \dots, 1/x_n)$; for log-sum-exp it is the matrix of @prop:cvxf-log-sum-exp. For the logistic loss $\ell(w) = \log(1 + e^{-b \langle a, w \rangle})$ of one sample $(a, b)$ with $b = \pm 1$, write $\sigma(u) = 1 / (1 + e^{-u})$ and $u = b \langle a, w \rangle$. The chain rule gives
$$ \nabla \ell(w) = -\sigma(-u) \, b a , \qquad \nabla^2 \ell(w) = \sigma(u) \sigma(-u) \, a a^{\mathsf T} , $$
and $a a^{\mathsf T}$ is positive semidefinite, so $\ell$ is convex. Since $\sigma(u) \sigma(-u) \le \frac14$, the Hessian is at most $\frac14 \lVert a \rVert^2$ in each direction. @exr:cvxf-logistic uses this bound.

## Minima of convex functions

::: proposition prop:cvxf-minimizers (Local minima of convex functions are global)
Let $f \colon \mathbb{R}^n \to \mathbb{R} \cup \{ +\infty \}$ be convex.

1. Each local minimum $x^\star$ of $f$ with $f(x^\star) < \infty$ is a global minimum.
2. The set of the global minimizers is convex.
3. If $f$ is strictly convex on $\operatorname{dom} f$, it has at most one minimizer.
4. If $f$ is differentiable on an open convex set $C$, then $x^\star \in C$ minimizes $f$ on $C$ exactly when $\nabla f(x^\star) = 0$.
:::

::: proof
1. Let $x^\star$ be a local minimum, with $f(x^\star) \le f(z)$ for $\lVert z - x^\star \rVert < r$, and let $y$ be any point. For small $t > 0$ the point $z = (1 - t) x^\star + t y$ is within $r$ of $x^\star$, so $f(x^\star) \le f(z) \le (1 - t) f(x^\star) + t f(y)$. Subtract $(1 - t) f(x^\star)$ and divide by $t$: $f(x^\star) \le f(y)$.
2. The minimizers form the sublevel set at the level $\min f$, which is convex by @sec:cvxf-definition.
3. If $x \ne y$ both minimize $f$ with the value $m$, then $f(\frac12 (x + y)) < \frac12 m + \frac12 m = m$, which is impossible.
4. If $\nabla f(x^\star) = 0$, @eq:cvxf-first-order gives $f(y) \ge f(x^\star)$ for all $y \in C$. This is @thm:convex-critical-global of N2. Conversely, a minimum at an interior point has a zero gradient by @thm:fermat-rn.
:::

::: lean prop:cvxf-minimizers
:::

For a convex function, $\nabla f(x) = 0$ is a certificate of global optimality that one can check at a single point. For the double well $(x^2 - 1)^2$, which is not convex, the zero gradient at $x = 0$ gives a local maximum. Chapter 3 extends part 4 to constraints, and @sec:cvxf-subgradients to functions without a gradient.

The program `CheckConvex` in `examples/C4/convfn/` tests the inequality of convexity, and @eq:cvxf-monotone when a gradient is given, at random points. For the double well it finds a failure of about $0.93$; the largest possible is $1$.

::: check chk:cvxf-first-order
Let $f(x, y) = x^2 + xy + y^2 - 3x$. Find its Hessian and show that $f$ is strictly convex. Then find its minimizer and the minimum value.
:::
