---
title: Several constraints
---

A curve in $\mathbb{R}^3$ is often given by two equations, such as a circle cut from a sphere by a plane. In general, $m$ equations $g_1 = c_1, \dots, g_m = c_m$ in $\mathbb{R}^n$ cut out a set of dimension $n - m$ when they are independent. We collect them in one map $\mathbf{g} = (g_1, \dots, g_m) \colon U \to \mathbb{R}^m$, so the constraint is $\mathbf{g}(\mathbf{x}) = \mathbf{c}$. The Jacobian matrix $D\mathbf{g}(\mathbf{a})$ (@def:jacobian-matrix) is the $m \times n$ matrix with rows $\nabla g_1(\mathbf{a}), \dots, \nabla g_m(\mathbf{a})$.

For one constraint the condition was $\nabla g(\mathbf{a}) \ne \mathbf{0}$. For $m$ constraints it is that the $m$ gradients are linearly independent, that is, that $D\mathbf{g}(\mathbf{a})$ has rank $m$. Then $\mathbf{c}$ is a regular value near $\mathbf{a}$ in the sense of Chapter 8 (@def:regular-value).

## Curves through a point of the constraint set

In @sec:lag-curve we saw that $\nabla f(\mathbf{a})$ is orthogonal to the velocity of each curve in $S$ through an extreme point $\mathbf{a}$. To use this, we need many such curves. The next lemma says that every vector of the kernel of $D\mathbf{g}(\mathbf{a})$ is the velocity of one. Chapter 8 calls this kernel the tangent space of $S$ at $\mathbf{a}$ (@def:tangent-space-level-set, @prop:tangent-space-kernel).

::: lemma lem:lag-tangent-curves (Curves with a given velocity)
Let $U$ be an open set of $\mathbb{R}^n$, let $\mathbf{g} \colon U \to \mathbb{R}^m$ be of class $C^1$ with $m < n$, let $S = \{\mathbf{x} \in U : \mathbf{g}(\mathbf{x}) = \mathbf{c}\}$, and let $\mathbf{a}$ be a point of $S$ where $D\mathbf{g}(\mathbf{a})$ has rank $m$. Then for each $\mathbf{v}$ with $D\mathbf{g}(\mathbf{a}) \mathbf{v} = \mathbf{0}$, there are a $\delta > 0$ and a $C^1$ curve $\boldsymbol{\gamma} \colon (-\delta, \delta) \to S$ with $\boldsymbol{\gamma}(0) = \mathbf{a}$ and $\boldsymbol{\gamma}'(0) = \mathbf{v}$.
:::

::: proof
The matrix $D\mathbf{g}(\mathbf{a})$ has rank $m$, so it has $m$ linearly independent columns. Number the variables so that these are the last $m$ columns, and write $\mathbf{x} = (\mathbf{u}, \mathbf{w})$ with $\mathbf{u}$ in $\mathbb{R}^{n-m}$ and $\mathbf{w}$ in $\mathbb{R}^m$, and $\mathbf{a} = (\mathbf{b}, \mathbf{a}_2)$. Split the matrix in the same way, $D\mathbf{g}(\mathbf{a}) = (A \;\; B)$, with $A$ of size $m \times (n - m)$ and $B$ of size $m \times m$. The matrix $B$ is invertible.

By the implicit function theorem (@thm:implicit-function), there are an open set $V$ that contains $\mathbf{b}$ and a $C^1$ map $\boldsymbol{\varphi} \colon V \to \mathbb{R}^m$ with $\boldsymbol{\varphi}(\mathbf{b}) = \mathbf{a}_2$ and $\mathbf{g}(\mathbf{u}, \boldsymbol{\varphi}(\mathbf{u})) = \mathbf{c}$ for all $\mathbf{u}$ in $V$. The chain rule at $\mathbf{u} = \mathbf{b}$ gives $A + B \, D\boldsymbol{\varphi}(\mathbf{b}) = 0$, so $D\boldsymbol{\varphi}(\mathbf{b}) = -B^{-1} A$.

Write $\mathbf{v} = (\mathbf{p}, \mathbf{q})$ in the same way. Then $D\mathbf{g}(\mathbf{a}) \mathbf{v} = A \mathbf{p} + B \mathbf{q} = \mathbf{0}$, so $\mathbf{q} = -B^{-1} A \mathbf{p} = D\boldsymbol{\varphi}(\mathbf{b}) \mathbf{p}$. Choose $\delta > 0$ with $\mathbf{b} + t \mathbf{p}$ in $V$ for $|t| < \delta$, and put
$$ \boldsymbol{\gamma}(t) = \big( \mathbf{b} + t \mathbf{p}, \; \boldsymbol{\varphi}(\mathbf{b} + t \mathbf{p}) \big) . $$
This curve is $C^1$, lies in $S$, and passes through $\mathbf{a}$ at $t = 0$. Its velocity at 0 is $(\mathbf{p}, D\boldsymbol{\varphi}(\mathbf{b}) \mathbf{p}) = (\mathbf{p}, \mathbf{q}) = \mathbf{v}$.
:::

::: lean lem:lag-tangent-curves
:::

## The theorem

::: theorem thm:lagrange-several-constraints (Lagrange, several constraints)
Let $U$ be an open set of $\mathbb{R}^n$, let $f \colon U \to \mathbb{R}$ and $\mathbf{g} = (g_1, \dots, g_m) \colon U \to \mathbb{R}^m$ be of class $C^1$, and let $S = \{\mathbf{x} \in U : \mathbf{g}(\mathbf{x}) = \mathbf{c}\}$. Suppose that $f$ has a local extremum on $S$ at $\mathbf{a}$, and that the gradients $\nabla g_1(\mathbf{a}), \dots, \nabla g_m(\mathbf{a})$ are linearly independent. Then there are unique numbers $\lambda_1, \dots, \lambda_m$ with
$$ \nabla f(\mathbf{a}) = \lambda_1 \nabla g_1(\mathbf{a}) + \dots + \lambda_m \nabla g_m(\mathbf{a}) . $$ {#eq:lag-several-rule}
:::

::: proof
If $m = n$, the $n$ independent gradients form a basis of $\mathbb{R}^n$, and the statement is clear. So let $m < n$, and let $M = D\mathbf{g}(\mathbf{a})$. For each $\mathbf{v}$ in the null space $N(M)$, @lem:lag-tangent-curves gives a curve in $S$ through $\mathbf{a}$ with velocity $\mathbf{v}$, and @prop:lag-curve-velocity gives $\nabla f(\mathbf{a}) \cdot \mathbf{v} = 0$. So $\nabla f(\mathbf{a})$ lies in $N(M)^\perp$.

By @prop:fundamental-orthogonality, $N(M) = C(M^T)^\perp$, and by @thm:complement, $N(M)^\perp = (C(M^T)^\perp)^\perp = C(M^T)$. The column space $C(M^T)$ is the set of combinations of the rows of $M$, which are the gradients $\nabla g_i(\mathbf{a})$. So $\nabla f(\mathbf{a})$ is such a combination, which is @eq:lag-several-rule. The numbers $\lambda_i$ are unique because the gradients are independent.
:::

::: lean thm:lagrange-several-constraints
:::

The numbers $\lambda_1, \dots, \lambda_m$ are again the Lagrange multipliers, one for each constraint, and the Lagrange function is
$$ L(\mathbf{x}, \boldsymbol{\lambda}) = f(\mathbf{x}) - \sum_{i=1}^{m} \lambda_i \big( g_i(\mathbf{x}) - c_i \big) . $$
Its critical points are the solutions of @eq:lag-several-rule together with the $m$ constraints: $n + m$ equations in $n + m$ unknowns. The method of @sec:lag-theorem carries over word for word, with step 2 replaced by: find the points of $S$ where the gradients $\nabla g_i$ are dependent.

In words, the theorem says that at an extreme point, $\nabla f$ has no part along $S$. It is orthogonal to the tangent space of $S$, so it lies in the normal space, which the gradients of the constraints span.

::: example ex:lag-two-constraints (The highest point of an ellipse)
The plane $x + y + z = 1$ cuts the cylinder $x^2 + y^2 = 1$ in an ellipse. Find its highest and lowest points, as in @fig:lag-two-constraints. Here $f(x, y, z) = z$, $g_1 = x^2 + y^2$ with $c_1 = 1$, and $g_2 = x + y + z$ with $c_2 = 1$.

The ellipse is closed and bounded: $|x| \le 1$, $|y| \le 1$ and $|z| = |1 - x - y| \le 3$ on it. So $f$ has a largest and a smallest value on it. The gradients $\nabla g_1 = (2x, 2y, 0)$ and $\nabla g_2 = (1, 1, 1)$ are dependent only if $\nabla g_1$ is a multiple of $(1, 1, 1)$, which needs $x = y = 0$, and such points are not on the cylinder. So step 2 gives no candidates.

The equations @eq:lag-several-rule read
$$ 0 = 2\lambda_1 x + \lambda_2 , \qquad 0 = 2\lambda_1 y + \lambda_2 , \qquad 1 = \lambda_2 . $$
So $\lambda_2 = 1$ and $2 \lambda_1 x = 2 \lambda_1 y = -1$. Then $\lambda_1 \ne 0$ and $x = y$. The cylinder gives $2x^2 = 1$, so $x = y = \pm 1/\sqrt2$, and the plane gives $z = 1 - 2x$. The two candidates are
$$ \Big( -\tfrac{1}{\sqrt2}, -\tfrac{1}{\sqrt2}, 1 + \sqrt2 \Big) \quad \text{and} \quad \Big( \tfrac{1}{\sqrt2}, \tfrac{1}{\sqrt2}, 1 - \sqrt2 \Big) . $$
The highest point has $z = 1 + \sqrt2 \approx 2.414$ and the lowest has $z = 1 - \sqrt2 \approx -0.414$.
:::

::: figure fig:lag-two-constraints {fig=n2-two-constraints width=0.6}
The cylinder $x^2 + y^2 = 1$ and the plane $x + y + z = 1$ meet in an ellipse. Its highest point and its lowest point lie over the diagonal $x = y$, where the gradient $(0, 0, 1)$ of the height is a combination of the normals of the cylinder and the plane.
:::

A second way to solve this example is to put $z = 1 - x - y$ into $f$. The problem becomes the largest value of $1 - x - y$ on the circle $x^2 + y^2 = 1$, with one constraint. Removing a constraint in this way works when a constraint is easy to solve, and the multipliers do the same work when it is not.

::: check chk:lag-several
1. Find the extreme values of $f(x, y, z) = x$ on the circle where the sphere $x^2 + y^2 + z^2 = 1$ meets the plane $y + z = 1$.
2. Show that the gradients of the two constraints in part 1 are independent at each point of the circle.
:::
