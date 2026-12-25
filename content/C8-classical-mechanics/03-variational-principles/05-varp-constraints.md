---
title: Constraints and multipliers
---

A rope of a given length lies above a wall. Which shape encloses the largest area with the wall? Here one functional must be largest while another keeps its value. For functions on $\mathbb{R}^n$ the method is a Lagrange multiplier (N2, @thm:lagrange-one-constraint). It works for functionals too [@gelfandfomin1963, Chapter 2].

## The rule of multipliers

Let $S$ and $G$ be the functionals of two $C^2$ Lagrangians $L$ and $K$ on the same set $W$. For a $C^2$ admissible curve $q$, consider the variations $q_s$ with fixed ends and with $G(q_s) = G(q)$ for all $s$. We call $q$ stationary for $S$ under the constraint if $S(q_s)$ has the derivative $0$ at $s = 0$ for each of these variations.

::: proposition prop:varp-isoperimetric (The rule of multipliers)
Let $q$ be a $C^2$ admissible curve that is not stationary for $G$. Then $q$ is stationary for $S$ under the constraint if and only if there is a number $\lambda$ such that $q$ solves the Euler-Lagrange equation of $L - \lambda K$. The number $\lambda$ is unique.
:::

::: proof
If $q$ solves the equation, then $\delta S(q)[h] = \lambda \, \delta G(q)[h]$ for all $h$ that vanish at the ends. For a variation with $G(q_s)$ constant, $\delta G(q)[h] = 0$. So $\delta S(q)[h] = 0$.

Conversely, $q$ is not stationary for $G$. So there is a $C^1$ field $h_1$ that vanishes at the ends with $\delta G(q)[h_1] = 1$. Let $h$ be another $C^1$ field that vanishes at the ends, and put
$$ \Phi(s, u) = G(q + sh + uh_1) - G(q) $$ {#eq:varp-two-parameters}
near $(0, 0)$. By @lem:li-differentiate-under $\Phi$ is $C^1$. It has $\Phi(0, 0) = 0$ and $\partial_u\Phi(0, 0) = \delta G(q)[h_1] = 1$. By @thm:implicit-function-two-variables there is a $C^1$ function $u(s)$ with $u(0) = 0$, $\Phi(s, u(s)) = 0$ and $u'(0) = -\delta G(q)[h]$. The family $q_s = q + sh + u(s)h_1$ is a variation with fixed ends and with $G(q_s) = G(q)$. Its field is $h - \delta G(q)[h]\,h_1$. By hypothesis
$$ 0 = \delta S(q)[h] - \delta G(q)[h] \, \delta S(q)[h_1] . $$
With $\lambda = \delta S(q)[h_1]$ this says that $q$ is stationary for $S - \lambda G$, the functional of $L - \lambda K$. Now use @thm:varp-euler-lagrange. If $\lambda'$ also works, then $(\lambda' - \lambda) \, \delta G(q)[h_1] = 0$, so $\lambda' = \lambda$.
:::

::: lean prop:varp-isoperimetric
:::

::: pitfall pit:varp-abnormal (A constraint that is itself stationary)
Let $G$ be the length, and let its value be the distance of the ends. Only the straight segment satisfies the constraint, up to its parameter. So the segment is stationary under the constraint for every $S$ that does not depend on the parameter. But it need not solve an equation for $L - \lambda K$. The segment is stationary for $G$, and the proposition does not apply.
:::

## The largest area above a line

A curve goes from $(0, 0)$ to a point of the $x$-axis, and it has the length $\ell$. The area between the curve and the axis is $\int y \, dx$, counted with a sign. Where should the curve end, and which shape should it have?

::: proposition prop:varp-semicircle (The semicircle) {lean="none: the proof needs the arc length of a regular curve as a new parameter, which Mathlib does not have"}
Let $(x, y) \colon [0, \pi] \to \mathbb{R}^2$ be a regular $C^1$ curve of the length $\ell$ with $y(0) = y(\pi) = 0$. Then
$$ \int_0^\pi y\,x' \, dt \le \frac{\ell^2}{2\pi} . $$ {#eq:varp-semicircle}
Equality holds exactly when the curve is a semicircle with its ends on the axis, run through clockwise.
:::

::: proof
Neither side depends on the parameter. By @thm:arc-length-parametrization we may take the constant speed $c = \ell/\pi$. Then $x'^2 = c^2 - y'^2$, and $2yx' \le y^2 + x'^2$. So
$$ 2\int_0^\pi y\,x' \, dt \le \int_0^\pi (y^2 - y'^2) \, dt + \pi c^2 \le \pi c^2 = \frac{\ell^2}{\pi} , $$ {#eq:varp-semicircle-steps}
where the second step is part 2 of @prop:varp-short-minimum with $h = y$. Equality needs $y = R\sin t$ and $x' = y$. Then $x = x(0) + R - R\cos t$, and $\lvert R \rvert = c$. If $R > 0$, this is the semicircle above the axis from left to right. If $R < 0$, it is the semicircle below the axis from right to left. Both run clockwise. For both, @eq:varp-semicircle-steps has equality signs.
:::

::: example ex:varp-semicircle-multiplier (The multiplier of the semicircle)
Let the ends $(0, 0)$ and $(d, 0)$ be fixed, with $0 < d < \ell$. For $L = y\,v_x$ and $K = \lvert v \rvert$ the Lagrangian $L - \lambda K$ gives the equations
$$ \frac{d}{dt}\Big( y - \lambda\frac{x'}{\lvert v \rvert} \Big) = 0 , \qquad -\lambda\frac{d}{dt}\frac{y'}{\lvert v \rvert} = x' . $$ {#eq:varp-dido}
So $y - \lambda x'/\lvert v \rvert = y_0$ and $x + \lambda y'/\lvert v \rvert = x_0$ are constant, and $(x - x_0)^2 + (y - y_0)^2 = \lambda^2$. Every stationary curve is an arc of a circle, and $\lvert\lambda\rvert$ is its radius. If the end may also move along the axis, $d = 2\ell/\pi$ gives the semicircle, the best arc by @prop:varp-semicircle.
:::

For $\ell = \pi$ the semicircle has the area $\pi/2 = 1.570796$. A rectangle with the height $\pi/4$ and the base $\pi/2$ has the same length of rope and the area $\pi^2/8 = 1.233701$. @exr:varp-isoperimetric-circle moves from the wall to the closed curve, where the circle wins.

::: check chk:varp-constraints
1. Find the stationary curves of $\int_0^1 y'^2 \, dx$ with $y(0) = y(1) = 0$ and $\int_0^1 y \, dx = 1$.
2. In @ex:varp-semicircle-multiplier let $\lambda$ be the multiplier for the largest area $A(\ell)$, with free ends on the axis. Compare $\lambda$ with $A'(\ell)$.
3. Why does @prop:varp-isoperimetric need $\delta G(q) \ne 0$? Point to the step of the proof.
:::
