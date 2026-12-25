---
title: Subgradients
---

The function $\lvert x \rvert$ is convex but has no derivative at $0$. Yet at $0$ many lines lie below its graph and touch it: every line $y = gx$ with $-1 \le g \le 1$. A subgradient is the slope of such a line. Subgradients replace the gradient at the corners of a convex function.

In this section $f \colon \mathbb{R}^n \to \mathbb{R} \cup \{ +\infty \}$ is convex and proper.

::: theorem thm:cvxf-continuity (Convex functions are continuous)
A convex function $f$ is continuous on the interior of $\operatorname{dom} f$. More precisely, each interior point $x$ has a ball $B(x, 2r)$ in the domain on which $f \le M$, and $f$ is Lipschitz with the constant $2 (M - f(x)) / r$ on $B(x, r)$.
:::

::: lean thm:cvxf-continuity
:::

The proof has three steps, and @exr:cvxf-continuity-proof asks for them. First, $f$ is bounded above on the cross-polytope with the corners $x \pm \delta e_i$ in the domain, by its values at the corners and Jensen's inequality, and so on a ball inside it. Second, $f$ is bounded below on the ball, since $f(x) \le \frac12 f(x + h) + \frac12 f(x - h)$. Third, the slope of $f$ along each segment in $B(x, r)$ is controlled by the two bounds over the distance $r$ to the edge of $B(x, 2r)$. On the boundary of the domain continuity can fail: the function equal to $0$ on $(0, 1)$ and to $1$ at $0$ and $1$ is convex on $[0, 1]$.

::: definition def:cvxf-subgradient (Subgradient and subdifferential)
Let $x \in \operatorname{dom} f$. A vector $g \in \mathbb{R}^n$ is a **subgradient** of $f$ at $x$ when
$$ f(y) \ge f(x) + \langle g, y - x \rangle \qquad \text{for all } y \in \mathbb{R}^n . $$ {#eq:cvxf-subgradient}
The set $\partial f(x)$ of all subgradients of $f$ at $x$ is the **subdifferential** of $f$ at $x$.
:::

::: lean def:cvxf-subgradient
:::

In the language of Chapter 1, $g$ is a subgradient at $x$ when the hyperplane $\{ (y, s) : s = f(x) + \langle g, y - x \rangle \}$ supports the epigraph of $f$ at $(x, f(x))$, with the epigraph above it. @fig:cvxf-subgradients shows the lines of slope $g \in [-1, 1]$ below $\lvert x \rvert$ and the lines below a smooth function, where there is only one.

::: figure fig:cvxf-subgradients {fig=c4-cvxf-subgradients width=0.95}
(a) At $0$ the function $\lvert x \rvert$ has the subdifferential $[-1, 1]$: each line through the origin with a slope in this interval lies below the graph. Five of them are drawn. (b) At $x = 1$ the function $\frac12 x^2$ has only one line below its graph that touches it, the tangent line, and $\partial f(1) = \{ 1 \}$.
:::

The subdifferential $\partial f(x)$ is an intersection of closed half-spaces of $\mathbb{R}^n$, one for each $y$, so it is closed and convex. It can be empty at a point of the domain: $f(x) = -\sqrt{x}$ for $x \ge 0$ and $+\infty$ for $x < 0$ has no subgradient at $0$, since $-\sqrt{x} \ge gx$ fails for small $x > 0$.

::: theorem thm:cvxf-subgradient-exists (Subgradients exist in the interior) {lean="none: Mathlib has no existence result for subgradients of convex functions"}
Let $x$ be an interior point of $\operatorname{dom} f$. Then $\partial f(x)$ is nonempty and bounded.
:::

::: proof
The epigraph $E$ is convex (@prop:cvxf-epigraph-convex), and $(x, f(x))$ is a point of its boundary, since $(x, f(x) - \varepsilon) \notin E$ for each $\varepsilon > 0$. By @thm:cvxs-supporting there are $(a, \alpha) \ne (0, 0)$ with
$$ \langle a, y \rangle + \alpha s \le \langle a, x \rangle + \alpha f(x) \qquad \text{for all } (y, s) \in E . $$
Taking $y = x$ and $s \to \infty$ gives $\alpha \le 0$. If $\alpha = 0$, then $\langle a, y - x \rangle \le 0$ for all $y$ in a ball around $x$, so $a = 0$, which is impossible. So $\alpha < 0$, and $g = -a / \alpha$ satisfies $f(y) \ge f(x) + \langle g, y - x \rangle$ for $y \in \operatorname{dom} f$. For $y \notin \operatorname{dom} f$ this is clear, so $g \in \partial f(x)$. For the bound, let $f \le M$ on a ball $B(x, r) \subseteq \operatorname{dom} f$, as in @thm:cvxf-continuity. For $g \in \partial f(x)$ with $g \ne 0$ take $y = x + \frac{r}{2} g / \lVert g \rVert$. Then $M \ge f(x) + \frac{r}{2} \lVert g \rVert$, so $\lVert g \rVert \le 2 (M - f(x)) / r$.
:::

## Subgradients and gradients

::: proposition prop:cvxf-subgradient-gradient (The subgradient of a differentiable function)
Let $f$ be differentiable at an interior point $x$ of $\operatorname{dom} f$. Then $\partial f(x) = \{ \nabla f(x) \}$.
:::

::: proof
For $y \in \operatorname{dom} f$ and $0 < t \le 1$, convexity gives $\frac1t (f(x + t(y - x)) - f(x)) \le f(y) - f(x)$, and the left side tends to $\langle \nabla f(x), y - x \rangle$ as $t \to 0$. So $\nabla f(x)$ is a subgradient. Let $g$ be a subgradient, and let $v \in \mathbb{R}^n$. For small $t > 0$, $f(x + tv) - f(x) \ge t \langle g, v \rangle$. Divide by $t$ and let $t \to 0$: $\langle \nabla f(x), v \rangle \ge \langle g, v \rangle$. With $v = g - \nabla f(x)$ this gives $\lVert g - \nabla f(x) \rVert^2 \le 0$.
:::

::: lean prop:cvxf-subgradient-gradient
:::

The rule of Fermat for convex functions needs no derivative.

::: proposition prop:cvxf-optimality-subgradient (Optimality by subgradients)
A point $x^*$ minimizes $f$ if and only if $0 \in \partial f(x^*)$.
:::

::: proof
With $g = 0$, @eq:cvxf-subgradient reads $f(y) \ge f(x^*)$ for all $y$.
:::

::: lean prop:cvxf-optimality-subgradient
:::

This is the form of the optimality conditions that Chapters 3 and 10 use. To minimize a convex differentiable $f \colon \mathbb{R}^n \to \mathbb{R}$ over a closed convex set $C$, apply it to $f + \iota_C$. Since $f$ is finite everywhere, the subdifferential at $x \in C$ is $\nabla f(x) + N_C(x)$ [@rockafellar1970, Theorem 23.8], where
$$ N_C(x) = \partial \iota_C(x) = \{ g : \langle g, y - x \rangle \le 0 \text{ for all } y \in C \} $$ {#eq:cvxf-normal-cone}
is the normal cone of $C$ at $x$, which Chapter 3 studies (@exr:cvxf-normal-cone). So $x^*$ minimizes $f$ over $C$ if and only if $-\nabla f(x^*) \in N_C(x^*)$, that is, $\langle \nabla f(x^*), y - x^* \rangle \ge 0$ for all $y \in C$. For $f(x) = \frac12 \lVert x - z \rVert^2$ it is @eq:cvxs-obtuse, the criterion for the projection of $z$ onto $C$ in @thm:cvxs-projection. At an interior point of $C$ the normal cone is $\{ 0 \}$, and the condition is $\nabla f(x^*) = 0$. At a corner of a polygon it is the cone between the outer normals of the two edges.

## The calculus of subdifferentials

::: proposition prop:cvxf-subdifferential-rules (Rules for subdifferentials) {lean="none: the sum rule needs a separation argument for subdifferentials that Mathlib does not have"}
Let $f_1, f_2$ be convex and finite on all of $\mathbb{R}^n$, and let $c > 0$.

1. $\partial (c f_1)(x) = c \, \partial f_1(x)$.
2. $\partial (f_1 + f_2)(x) = \partial f_1(x) + \partial f_2(x)$, the Minkowski sum.
3. For $f = \max(f_1, f_2)$ and $f_1(x) = f_2(x)$, the subdifferential $\partial f(x)$ is the convex hull of $\partial f_1(x) \cup \partial f_2(x)$. If $f_1(x) > f_2(x)$, then $\partial f(x) = \partial f_1(x)$. For a maximum of finitely many functions, take the hull over those with the largest value at $x$.
4. For a convex $\phi$ finite on $\mathbb{R}^m$, an $m \times n$ matrix $A$, $b \in \mathbb{R}^m$ and $h(x) = \phi(Ax + b)$, $\partial h(x) = A^{\mathsf T} \partial \phi(Ax + b)$.
:::

The inclusions $\supseteq$ in 2 and 4 and the inclusion of the hull in $\partial f(x)$ in 3 follow from @eq:cvxf-subgradient by adding or composing the inequalities, and @exr:cvxf-subdifferential-sum asks for them. The reverse inclusions are deeper. Their proofs use the separation theorem of Chapter 1, and we take them from [@rockafellar1970, Theorems 23.8 and 23.9] and [@hiriarturruty1993, Section VI.4]. The rule 2 can fail for functions with the value $+\infty$ when the domains meet only at their boundaries.

::: example
The 1-norm $\lVert x \rVert_1 = \sum_i \lvert x_i \rvert$ is a sum of functions of one coordinate each. By rule 2 and rule 4, its subdifferential at $x$ is the box of the vectors $g$ with
$$ g_i = \operatorname{sign}(x_i) \text{ if } x_i \ne 0 , \qquad g_i \in [-1, 1] \text{ if } x_i = 0 . $$ {#eq:cvxf-l1-subdifferential}
At $x = (2, 0, -1)$ it is $\{ (1, t, -1) : -1 \le t \le 1 \}$, a segment.
:::

::: example
The Euclidean norm has $\partial \lVert \cdot \rVert (x) = \{ x / \lVert x \rVert \}$ for $x \ne 0$, by @prop:cvxf-subgradient-gradient. At $0$, $g$ is a subgradient when $\lVert y \rVert \ge \langle g, y \rangle$ for all $y$, which holds exactly when $\lVert g \rVert \le 1$ by the Cauchy-Schwarz inequality. So $\partial \lVert \cdot \rVert (0)$ is the closed unit ball.
:::

::: example
The function $f(x) = \max(x_1, x_2)$ on $\mathbb{R}^2$ has $\partial f(x) = \{ (1, 0) \}$ when $x_1 > x_2$, $\{ (0, 1) \}$ when $x_1 < x_2$, and the segment $[(1, 0), (0, 1)]$ when $x_1 = x_2$, by rule 3. @fig:cvxf-subdifferential draws the subdifferential of a maximum of three affine functions at the point where all three are equal, a triangle.
:::

::: figure fig:cvxf-subdifferential {fig=c4-cvxf-subdifferential width=0.95}
(a) The level sets of $f(x) = \max(x_1 + x_2, \ x_1 - x_2, \ -2x_1)$, a function made of three planes that meet at the origin. (b) Its subdifferential at the origin: the triangle with the corners $(1, 1)$, $(1, -1)$ and $(-2, 0)$, the gradients of the three planes. It contains $0$, so the origin is the minimizer, and $f(0) = 0$.
:::

::: check chk:cvxf-subgradients
Find $\partial f(0)$ for $f(x) = \lvert x \rvert + x^2$ and for $f(x) = \max(x, 2x, 0)$ on $\mathbb{R}$. Is $0$ a minimizer in each case?
:::
