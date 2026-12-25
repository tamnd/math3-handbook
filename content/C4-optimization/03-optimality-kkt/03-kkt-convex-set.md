---
title: Minimizing over a convex set
---

Before the constraints are written as functions, take a feasible set $C$ as a whole. At a minimizer on the boundary the gradient need not vanish. What is true is that $f$ does not decrease in any direction that stays in $C$. This section makes the directions precise.

## Tangent and normal cones

::: definition def:kkt-tangent-cone (Tangent cone)
Let $C \subseteq \mathbb{R}^n$ and $x \in C$. A vector $d$ is a **tangent direction** of $C$ at $x$ if there are points $x_k \in C$ and numbers $t_k > 0$ with $x_k \to x$, $t_k \to 0$ and $(x_k - x)/t_k \to d$. The set $T_C(x)$ of these vectors is the **tangent cone** of $C$ at $x$.
:::

::: lean def:kkt-tangent-cone
:::

The vector $0$ is always tangent, with $x_k = x$. If $d$ is tangent, so is $s d$ for $s > 0$: replace $t_k$ by $t_k / s$. So $T_C(x)$ is a cone. It is also closed. Let $d^{(l)} \in T_C(x)$ tend to $d$. For each $l$ choose $k_l$ with $t_{k_l} < \frac1l$ and $\lVert d^{(l)}_{k_l} - d^{(l)} \rVert < \frac1l$, where $t_k$ and $d_k$ belong to $d^{(l)}$. These steps and directions show that $d$ is tangent. At an interior point of $C$ it is all of $\mathbb{R}^n$. At a point of a smooth curve it is the tangent line, and at a point of the boundary of a smooth region it is a half-space. @fig:kkt-tangent-cone shows the first and the third case for the opening region, and a new case at the corner.

::: figure fig:kkt-tangent-cone {fig=c4-kkt-tangent-cone width=0.75}
The tangent cones of the region @eq:kkt-running at three points, each drawn tinted at the point. At the interior point $(-1, -\frac12)$ the cone is the whole plane. At $(-1, -2)$ on the circle it is the half-plane above the tangent line, and at the corner $(2, 1)$ it is the cone between the tangent of the circle and the line $y = 1$.
:::

For a convex set the tangent cone has a simple description. Let $C$ be convex and $x \in C$. For $y \in C$ the points $x_k = x + \frac1k (y - x)$ lie in $C$, so $y - x$ is tangent with $t_k = \frac1k$. Since $T_C(x)$ is a closed cone, it contains the closure of the cone of the vectors $s(y - x)$ with $y \in C$ and $s \ge 0$. Conversely, each quotient $(x_k - x)/t_k$ lies in that cone, so its limit lies in the closure. So
$$ T_C(x) = \overline{ \{ s (y - x) : y \in C , \ s \ge 0 \} } \qquad \text{for convex } C . $$ {#eq:kkt-tangent-convex}

::: definition def:kkt-normal-cone (Normal cone)
Let $C \subseteq \mathbb{R}^n$ be convex and $x \in C$. The **normal cone** of $C$ at $x$ is
$$ N_C(x) = \{ g \in \mathbb{R}^n : \langle g, y - x \rangle \le 0 \text{ for all } y \in C \} . $$
:::

::: lean def:kkt-normal-cone
:::

This is the set @eq:cvxf-normal-cone of Chapter 2, where it appeared as the subdifferential of the indicator function. A vector $g$ is normal at $x$ when $x$ maximizes the linear function $\langle g, \cdot \rangle$ over $C$. By @eq:kkt-tangent-convex, $g \in N_C(x)$ exactly when $\langle g, d \rangle \le 0$ for all $d \in T_C(x)$. In the words of Chapter 1, $N_C(x) = -T_C(x)^*$, the negative of the dual cone (@def:cvxs-dual-cone). The normal cone is a closed convex cone. It is $\{ 0 \}$ at an interior point, and it grows as the boundary gets sharper, as in @fig:kkt-normal-cone.

::: figure fig:kkt-normal-cone {fig=c4-kkt-normal-cone width=0.7}
The normal cones of a pentagon, drawn at the points where they sit. At a point inside an edge the cone is the ray along the outer normal of the edge. At a vertex it is the tinted wedge between the normals of the two edges that meet there. The wedges and the strips swept by the rays of the edges cover the plane outside the pentagon, since each outside point $z$ lies in $x + N_C(x)$ for its projection $x = P_C(z)$.
:::

::: proposition prop:kkt-normal-cone-examples (Three normal cones) {lean="none: the three computations of normal cones are not in Mathlib and need long coordinate arguments"}
1. For the box $C = \{ x : l \le x \le u \}$ with $l_i < u_i$, a vector $g$ lies in $N_C(x)$ exactly when $g_i \le 0$ where $x_i = l_i$, $g_i \ge 0$ where $x_i = u_i$, and $g_i = 0$ where $l_i < x_i < u_i$.
2. For the ball $C = \{ x : \lVert x \rVert \le r \}$ and $\lVert x \rVert = r$, $N_C(x) = \{ s x : s \ge 0 \}$.
3. For the standard simplex $\Delta_n$, a vector $g$ lies in $N_{\Delta_n}(x)$ exactly when there is a number $s$ with $g_i = s$ where $x_i > 0$ and $g_i \le s$ where $x_i = 0$.
:::

::: proof
1. The sum $\langle g, y - x \rangle = \sum_i g_i (y_i - x_i)$ splits into terms, and each $y_i$ ranges over $[l_i, u_i]$ independently. So the sum is at most $0$ for all $y \in C$ exactly when each term is. The term $g_i (y_i - x_i)$ is at most $0$ for all $y_i \in [l_i, u_i]$ exactly under the stated sign condition.
2. By the Cauchy-Schwarz inequality $\langle g, y \rangle \le r \lVert g \rVert$ on $C$, with equality only at $y = r g / \lVert g \rVert$ when $g \ne 0$. So a $g \ne 0$ is normal at $x$ exactly when $x = r g / \lVert g \rVert$, that is, $g = s x$ with $s = \lVert g \rVert / r > 0$.
3. A linear function on $\Delta_n$ is largest at a corner $e_i$, so $\max_{y \in \Delta_n} \langle g, y \rangle = \max_i g_i = s$. Thus $g$ is normal at $x$ exactly when $\sum_i g_i x_i = s$. Since $x \ge 0$ and $\sum_i x_i = 1$, this holds exactly when $g_i = s$ for each $i$ with $x_i > 0$.
:::

## The condition of the first order

::: theorem thm:kkt-variational (Condition of the first order on a set)
Let $f \colon \mathbb{R}^n \to \mathbb{R}$ be differentiable and $x^* \in S \subseteq \mathbb{R}^n$.

1. If $x^*$ is a local minimizer of $f$ on $S$, then $\langle \nabla f(x^*), d \rangle \ge 0$ for all $d \in T_S(x^*)$.
2. If $S = C$ is convex and $x^*$ is a local minimizer, then
$$ \langle \nabla f(x^*), y - x^* \rangle \ge 0 \quad \text{for all } y \in C , \qquad \text{that is,} \qquad -\nabla f(x^*) \in N_C(x^*) . $$ {#eq:kkt-variational}
3. If $C$ and $f$ are convex and @eq:kkt-variational holds, then $x^*$ is a global minimizer of $f$ on $C$.
:::

::: proof
Part 1 is @exr:kkt-variational-proof: write $x_k = x^* + t_k d_k$ with $d_k \to d$, and expand $f(x_k) \ge f(x^*)$ to the first order. Part 2 follows, since $y - x^* \in T_C(x^*)$ for $y \in C$. For part 3, @thm:cvxf-first-order gives $f(y) \ge f(x^*) + \langle \nabla f(x^*), y - x^* \rangle \ge f(x^*)$ for $y \in C$.
:::

::: lean thm:kkt-variational
:::

At an interior point $N_C(x^*) = \{ 0 \}$, and the theorem is Fermat's rule. On the boundary, $-\nabla f(x^*)$ points out of $C$, into the normal cone: every direction into $C$ goes uphill. Combined with @prop:kkt-normal-cone-examples, the theorem gives the conditions on the three sets.

- Box: $\partial f / \partial x_i (x^*)$ is $\ge 0$ where $x^*_i = l_i$, $\le 0$ where $x^*_i = u_i$, and $0$ in between.
- Ball: $\nabla f(x^*) = 0$ inside, and $\nabla f(x^*) = -s x^*$ with $s \ge 0$ on the sphere.
- Simplex: the partial derivatives $\partial f / \partial x_i (x^*)$ are equal to one number $c$ where $x^*_i > 0$, and are at least $c$ where $x^*_i = 0$.

The last is the rule of equal marginal costs. A budget split among several uses is best when no move of a small amount from one use to another lowers the cost.

## A fixed point of the projection

The condition @eq:kkt-variational has the form of the criterion @eq:cvxs-obtuse of the projection $P_C$ of Chapter 1. This gives a test that a program can run.

::: proposition prop:kkt-fixed-point (The condition as a fixed point)
Let $C$ be nonempty, closed and convex, let $f$ be differentiable, $x^* \in C$ and $t > 0$. Then @eq:kkt-variational holds exactly when
$$ x^* = P_C \big( x^* - t \nabla f(x^*) \big) . $$ {#eq:kkt-fixed-point}
:::

::: proof
By @thm:cvxs-projection, $x^* = P_C(z)$ exactly when $\langle z - x^*, y - x^* \rangle \le 0$ for all $y \in C$. With $z = x^* - t \nabla f(x^*)$ this reads $-t \langle \nabla f(x^*), y - x^* \rangle \le 0$, which is @eq:kkt-variational since $t > 0$.
:::

::: lean prop:kkt-fixed-point
:::

The map $x \mapsto P_C(x - t \nabla f(x))$ takes a step downhill and returns to $C$. Its fixed points are the points that satisfy the condition of the first order. Chapter 6 iterates it as the projected gradient method. The distance $\lVert x - P_C(x - t \nabla f(x)) \rVert$ measures how far $x$ is from such a point, and it is zero exactly at them.

::: check chk:kkt-convex-set
Minimize $f(x) = (x_1 - 2)^2 + (x_2 + 1)^2 + x_3^2$ over the box $[0, 1]^3$. Guess the minimizer by clipping, and verify the box conditions above.
:::
