---
title: Canonical form near a regular point
---

A point $p$ with $X_p \ne 0$ is a regular point of the field $X$, and a point with $X_p = 0$ is a singular point. Near a regular point every field looks the same: after a change of chart it is the constant field $\partial/\partial x^1$. The integral curves become the parallel lines $x^2, \dots, x^n$ constant, as in @fig:vff-flow-box.

::: theorem thm:vff-flow-box (The flow box theorem) {lean="none: the proof needs the inverse function theorem for manifolds, which Mathlib does not have"}
Let $X$ be a smooth vector field on $M$ and $p \in M$ with $X_p \ne 0$. There is a smooth chart $(U, (x^i))$ at $p$ in which $X = \partial/\partial x^1$ on $U$.
:::

::: proof
Take a chart $(V, (y^i))$ with $y(p) = \mathbf{0}$. After a linear change of the coordinates we may assume $X_p = \partial/\partial y^1|_p$. Let $\theta$ be the flow of $X$. By @thm:vff-fundamental-flows there are an $\varepsilon > 0$ and an open set $W \ni \mathbf{0}$ of $\mathbb{R}^{n - 1}$ such that
$$ \psi(t, u^2, \dots, u^n) = \theta_t\big( y^{-1}(0, u^2, \dots, u^n) \big) $$
is defined and smooth on $(-\varepsilon, \varepsilon) \times W$. The curve $t \mapsto \psi(t, \mathbf{u})$ is an integral curve, so
$$ d\psi_{(t, \mathbf{u})}\Big( \frac{\partial}{\partial t} \Big) = X_{\psi(t, \mathbf{u})} . $$ {#eq:vff-flow-box}
At the origin, $\psi(0, \mathbf{u}) = y^{-1}(0, \mathbf{u})$ gives $d\psi(\partial/\partial u^j) = \partial/\partial y^j|_p$ for $j \ge 2$, and @eq:vff-flow-box gives $d\psi(\partial/\partial t) = X_p = \partial/\partial y^1|_p$. So $d\psi_{\mathbf{0}}$ is invertible. By @thm:tgt-inverse-function, $\psi$ is a diffeomorphism of a neighbourhood $N$ of $\mathbf{0}$ onto an open set $U \ni p$. Let $x = \psi^{-1} \colon U \to N$, with $x^1 = t$. Then $\psi$ is the inverse of the chart $x$, and $d\psi(\partial/\partial t) = \partial/\partial x^1$ by the definition of the coordinate fields. With @eq:vff-flow-box, $X = \partial/\partial x^1$ on $U$.
:::

The chart is a **flow box**: the coordinate $x^1$ is the time along the curves, measured from the slice $x^1 = 0$, and the other coordinates say on which curve a point lies. The theorem is also called the straightening theorem. It has no analogue at a singular point, where the curve is constant.

::: example ex:vff-polar (A flow box of the rotation field)
On $\mathbb{R}^2 \setminus \{\mathbf{0}\}$, take the rotation field $X = -y \, \partial/\partial x + x \, \partial/\partial y$ and $p = (1, 0)$. Use the slice $\{ (s, 0) : s > 0 \}$ through $p$. The construction gives
$$ \psi(t, s) = \theta_t(s, 0) = (s\cos t, \ s\sin t) , $$
the polar coordinates. Its Jacobian determinant has the size $s$, so $\psi$ is a diffeomorphism of $(-\pi, \pi) \times (0, \infty)$ onto the plane without the ray $x \le 0$, $y = 0$. In the chart $(t, s)$ the field is $\partial/\partial t$, the field often written $\partial/\partial\theta$. @fig:vff-flow-box shows the box $|t| \le 0.6$, $0.6 \le s \le 1.4$.
:::

::: figure fig:vff-flow-box {fig=g4-vff-flow-box width=1.0}
(a) A flow box of the rotation field near $p = (1, 0)$: the arcs of circles are the integral curves, and the rays are the curves of constant $t$. (b) The same box in the chart $(t, s)$, the rectangle $\lvert t \rvert \le 0.6$, $0.6 \le s \le 1.4$, where the field is $\partial/\partial t$ and its curves are horizontal lines.
:::

## Several fields at once

Can several fields be straightened at once? Coordinate fields commute, since $[\partial/\partial x^i, \partial/\partial x^j] = 0$, and they are independent at each point. So two fields $X$ and $Y$ with $[X, Y] \ne 0$ are never the first two coordinate fields of a chart. The fields $\partial/\partial x$ and $x \, \partial/\partial y$ of @sec:vff-bracket are independent at each point with $x \ne 0$, but they cannot be straightened together near such a point. The converse holds: if $X_1, \dots, X_k$ commute and are independent at $p$, then some chart at $p$ has $X_i = \partial/\partial x^i$ for $i \le k$. Chapter 11 proves this with the theorem of Frobenius, using the commuting flows of @thm:vff-commuting-flows.

## Singular points

At a singular point the flow box theorem says nothing, and the curves can do many things. Linear fields on $\mathbb{R}^2$ show the main cases. For a $2 \times 2$ matrix $A$, the field $X(\mathbf{x}) = A\mathbf{x}$ has the flow $\theta_t(\mathbf{x}) = e^{tA}\mathbf{x}$, with the matrix exponential, and its only zero is $\mathbf{0}$ when $A$ is invertible.

- A source, $A = I$: the curves $e^t \mathbf{x}$ run out along rays.
- A sink, $A = -I$: the curves $e^{-t}\mathbf{x}$ run into the origin.
- A saddle, $A = \operatorname{diag}(1, -1)$: the curves $(e^t x, e^{-t} y)$ are the hyperbolas $xy = \text{const}$ and the two axes.
- A centre, the rotation matrix $A = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$: the curves are circles.

@fig:vff-singular-points draws them. The poles of the rotation field of $S^2$ are centres, and the south pole becomes the origin of the plane in @eq:vff-stereographic-rotation.

::: figure fig:vff-singular-points {fig=g4-vff-singular-points width=1.0}
The four linear fields $A\mathbf{x}$ near their zero at the origin, with some integral curves $e^{tA}\mathbf{x}_0$: a source ($A = I$), a sink ($A = -I$), a saddle ($A = \operatorname{diag}(1, -1)$) and a centre (the rotation by a right angle).
:::

For a field on a manifold with $X_p = 0$, the linear part at $p$ is the matrix $A = D\hat{X}(\hat{p})$ in a chart. It changes by conjugation under a change of chart, by @exr:vff-linear-part, so its eigenvalues do not depend on the chart. When no eigenvalue has real part $0$, the theorem of Hartman and Grobman says that the curves near $p$ look like those of the linear field, up to a homeomorphism. N4 and N10 treat these questions.

::: check chk:vff-canonical
1. Find a flow box chart for $X = \partial/\partial x + \partial/\partial y$ on $\mathbb{R}^2$.
2. Which of the four pictures of @fig:vff-singular-points has a field with complete integral curves that are all closed?
3. The field $x \, \partial/\partial x$ on $\mathbb{R}$ has a singular point at $0$. Find a flow box chart near $x = 1$.
:::
