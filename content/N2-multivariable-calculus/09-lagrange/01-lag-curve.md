---
title: Extrema on a curve
---

Chapter 7 found the largest and smallest values of a function on an open set. There each point has a ball around it inside the set, and at an extreme point every direction is open, so the gradient is zero. Many problems restrict the points to a curve or a surface instead: the cheapest can with a given volume, the point of an orbit closest to the sun, the largest income for a given budget. The set of allowed points then has no interior, and the gradient need not be zero at the best point.

::: definition def:constrained-extremum (Constrained extremum)
Let $S$ be a subset of $\mathbb{R}^n$, let $f$ be a real function defined on a set that contains $S$, and let $\mathbf{a}$ be a point of $S$. Then $f$ has a local maximum on $S$ at $\mathbf{a}$ if there is an $r > 0$ such that $f(\mathbf{x}) \le f(\mathbf{a})$ for all $\mathbf{x}$ in $S \cap B(\mathbf{a}, r)$. A local minimum on $S$ has $f(\mathbf{x}) \ge f(\mathbf{a})$ instead. Both are **constrained extrema**. When $S$ is the set $\{\mathbf{x} : g(\mathbf{x}) = c\}$, we call $g(\mathbf{x}) = c$ the constraint.
:::

::: lean def:constrained-extremum
:::

The words local and global keep their meaning from Chapter 7. A global maximum on $S$ has $f(\mathbf{x}) \le f(\mathbf{a})$ for all $\mathbf{x}$ in $S$, and it is a local maximum on $S$ too.

## When the curve has a parametrization

Let us find the extreme values of $f(x, y) = xy$ on the circle $x^2 + y^2 = 2$ of @fig:lag-tangency. The circle is the image of $\boldsymbol{\gamma}(t) = (\sqrt2 \cos t, \sqrt2 \sin t)$, and
$$ f(\boldsymbol{\gamma}(t)) = 2 \cos t \sin t = \sin 2t . $$
This is a function of one variable. Its largest value 1 is taken at $t = \pi/4$ and $t = 5\pi/4$, the points $(1, 1)$ and $(-1, -1)$. Its smallest value $-1$ is taken at $t = 3\pi/4$ and $t = 7\pi/4$, the points $(-1, 1)$ and $(1, -1)$.

This method has two weak points. Most constraints have no simple parametrization: try it for $x^4 + y^4 = 1$ or for $x^3 + y^3 - 3xy = 1$. And with a parametrization in hand we still need the derivative of $f(\boldsymbol{\gamma}(t))$, which the chain rule gives in terms of $\nabla f$. The next proposition takes this last step once and for all.

::: proposition prop:lag-curve-velocity (Extrema along a curve)
Let $U$ be an open set of $\mathbb{R}^n$, let $f \colon U \to \mathbb{R}$ be differentiable, and let $S \subseteq U$. Suppose that $f$ has a local extremum on $S$ at $\mathbf{a}$. Let $\boldsymbol{\gamma} \colon (-\delta, \delta) \to \mathbb{R}^n$ be a curve with values in $S$ that is differentiable at 0, with $\boldsymbol{\gamma}(0) = \mathbf{a}$. Then
$$ \nabla f(\mathbf{a}) \cdot \boldsymbol{\gamma}'(0) = 0 . $$ {#eq:lag-velocity}
:::

::: proof
Take a local maximum; for a minimum, use $-f$. Choose $r > 0$ with $f(\mathbf{x}) \le f(\mathbf{a})$ for $\mathbf{x}$ in $S \cap B(\mathbf{a}, r)$. The curve is continuous at 0, so there is an $\eta$ in $(0, \delta)$ with $\boldsymbol{\gamma}(t)$ in $B(\mathbf{a}, r)$ for $|t| < \eta$. Then $\varphi(t) = f(\boldsymbol{\gamma}(t))$ satisfies $\varphi(t) \le \varphi(0)$ for $|t| < \eta$, so $\varphi$ has a local maximum at 0. By the chain rule (@thm:chain-rule-rn), $\varphi'(0) = \nabla f(\mathbf{a}) \cdot \boldsymbol{\gamma}'(0)$. By Fermat's rule in one variable (@thm:fermat-extremum), $\varphi'(0) = 0$.
:::

::: lean prop:lag-curve-velocity
:::

## The gradients line up

Now let the constraint be $g(x, y) = c$ in the plane, with $g$ of class $C^1$. Let $\boldsymbol{\gamma}$ be a curve in the set $g = c$ through $\mathbf{a}$, with $\boldsymbol{\gamma}(0) = \mathbf{a}$ and $\boldsymbol{\gamma}'(0) \ne \mathbf{0}$. Then $g(\boldsymbol{\gamma}(t)) = c$ for all $t$, and the chain rule gives
$$ \nabla g(\mathbf{a}) \cdot \boldsymbol{\gamma}'(0) = 0 . $$
So $\nabla g(\mathbf{a})$ is orthogonal to the tangent vector $\boldsymbol{\gamma}'(0)$, and if $f$ has a local extremum on the curve at $\mathbf{a}$, then $\nabla f(\mathbf{a})$ is orthogonal to it too by @eq:lag-velocity. In the plane the vectors orthogonal to a nonzero vector form a line. If $\nabla g(\mathbf{a}) \ne \mathbf{0}$, this line is spanned by $\nabla g(\mathbf{a})$, and
$$ \nabla f(\mathbf{a}) = \lambda \, \nabla g(\mathbf{a}) \quad \text{for some number } \lambda . $$

@fig:lag-gradients shows the two cases for $f = xy$ and $g = x^2 + y^2$. At $\mathbf{a} = (1, 1)$ the gradients $\nabla f = (y, x) = (1, 1)$ and $\nabla g = (2x, 2y) = (2, 2)$ lie on one line, with $\lambda = \tfrac12$. At $\mathbf{b} = (\sqrt2, 0)$ they are $(0, \sqrt2)$ and $(2\sqrt2, 0)$, at a right angle. There $\nabla f$ points along the circle, so $f$ grows when we move up the circle from $\mathbf{b}$, and $f$ falls when we move down. So $\mathbf{b}$ is no extreme point. In general, the part of $\nabla f$ along the tangent line tells us in which direction along the curve $f$ grows. At an extreme point this part must be zero.

::: figure fig:lag-gradients {fig=n2-lagrange-gradients width=0.55}
The gradients of $f = xy$ and $g = x^2 + y^2$ at two points of the circle $g = 2$, at half their length. At $\mathbf{a} = (1, 1)$ they lie on one line, and the level curve $xy = 1$ (dashed) touches the circle. At $\mathbf{b} = (\sqrt2, 0)$ they are at a right angle, and $\nabla f$ points along the circle, toward larger values of $f$.
:::

This argument needs a curve $\boldsymbol{\gamma}$ in the set $g = c$ through $\mathbf{a}$ with a nonzero velocity. The implicit function theorem of Chapter 8 gives one whenever $\nabla g(\mathbf{a}) \ne \mathbf{0}$: near $\mathbf{a}$ the set $g = c$ is the graph of a $C^1$ function of $x$ or of $y$ (@thm:implicit-function-two-variables). The next section makes this into a proof, in $\mathbb{R}^n$.

::: check chk:lag-curve
1. Find the largest and smallest values of $f(x, y) = x + y$ on the circle $x^2 + y^2 = 1$ by the parametrization $(\cos t, \sin t)$.
2. At the point $(1, 0)$ of this circle, compute $\nabla f$ and $\nabla g$ for $g = x^2 + y^2$. Are they on one line? In which direction along the circle does $f$ grow?
:::
