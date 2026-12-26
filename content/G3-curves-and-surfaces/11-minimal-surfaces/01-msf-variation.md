---
title: The first variation of area
---

A soap film on a wire frame pulls itself together until its area cannot decrease any more. This section computes how the area of a piece of surface changes when the piece moves along its normal. The answer contains the mean curvature, and it shows that a surface is critical for area exactly when $H = 0$.

## Normal variations

Let $\mathbf{x} \colon U \to S$ be a parametrization of a regular surface with the unit normal $N = \mathbf{x}_u \times \mathbf{x}_v / \lVert \mathbf{x}_u \times \mathbf{x}_v \rVert$. We move the points of a region $\mathbf{x}(D)$ along $N$ by a distance that depends on the point.

::: definition def:msf-normal-variation (Normal variation)
Let $D \subseteq U$ be a bounded open set whose closure $\overline D$ lies in $U$, and let $\varphi \colon U \to \mathbb{R}$ be a smooth function. The **normal variation** of $\mathbf{x}(\overline D)$ by $\varphi$ is the family of maps
$$ \mathbf{x}^t(u, v) = \mathbf{x}(u, v) + t \, \varphi(u, v) \, N(u, v) , \qquad (u, v) \in \overline D , \quad t \in (-\varepsilon, \varepsilon) . $$ {#eq:msf-variation}
Its area function is
$$ A(t) = \iint_D \lVert \mathbf{x}^t_u \times \mathbf{x}^t_v \rVert \, du \, dv . $$
:::

::: lean def:msf-normal-variation
:::

For $t = 0$ the map $\mathbf{x}^0$ is $\mathbf{x}$, and $A(0)$ is the area of $\mathbf{x}(D)$ by @def:ffm-area. If $\varphi = 0$ near the boundary of $D$, then all the maps $\mathbf{x}^t$ have the same boundary curve, as for a soap film whose wire frame is fixed. A variation of this kind is in @fig:msf-variation.

::: figure fig:msf-variation {fig=g3-msf-variation width=0.75}
A piece of a surface (grey) and the surface $\mathbf{x}^t$ of a normal variation, drawn as a grid of curves, by a function $\varphi$ that is $0$ on the boundary of $D$. Each point moves along the normal $N$ by the distance $t\varphi$. The arrows show $t\varphi N$ at some points.
:::

## The derivative of the area

The surface is a [[regular-surface|regular surface]], and its mean curvature $H$ comes from the coefficients of the first and the second fundamental forms by @thm:gcv-formulas:
$$ H = \frac{eG - 2fF + gE}{2(EG - F^2)} , \qquad e = -\langle \mathbf{x}_u, N_u \rangle , \quad f = -\langle \mathbf{x}_u, N_v \rangle = -\langle \mathbf{x}_v, N_u \rangle , \quad g = -\langle \mathbf{x}_v, N_v \rangle . $$ {#eq:msf-mean}
The formulas for $e$, $f$, $g$ are those of @lem:gmap-second-form-coefficients.

::: theorem thm:msf-first-variation (The first variation of area) {lean="none: this library has only the derivative of the area element at one point, not the derivative of the area"}
Let $\mathbf{x}^t$ be the normal variation of $\mathbf{x}(\overline D)$ by $\varphi$. Then $A(t)$ is defined for small $\lvert t \rvert$, and
$$ A'(0) = -2 \iint_D H \varphi \sqrt{EG - F^2} \, du \, dv . $$ {#eq:msf-first-variation}
:::

::: proof
**Step 1: the coefficients of $\mathbf{x}^t$.** The partial derivatives are
$$ \mathbf{x}^t_u = \mathbf{x}_u + t\varphi N_u + t\varphi_u N , \qquad \mathbf{x}^t_v = \mathbf{x}_v + t\varphi N_v + t\varphi_v N . $$
Since $\langle \mathbf{x}_u, N \rangle = \langle \mathbf{x}_v, N \rangle = 0$, the terms of first order in $t$ of the inner products are $2t\varphi\langle \mathbf{x}_u, N_u \rangle$ and the like. With @eq:msf-mean we get
$$ E^t = E - 2t\varphi e + t^2 R_1 , \qquad F^t = F - 2t\varphi f + t^2 R_2 , \qquad G^t = G - 2t\varphi g + t^2 R_3 , $$
where $R_1$, $R_2$, $R_3$ are polynomials in $t$ whose coefficients are continuous functions on $\overline D$.

**Step 2: the area element.** Multiply out and use the formula for $H$:
$$ E^t G^t - (F^t)^2 = EG - F^2 - 2t\varphi(eG - 2fF + gE) + t^2 R = (EG - F^2)(1 - 4t\varphi H) + t^2 R . $$
Here $R$ is again a polynomial in $t$ with continuous coefficients. The set $\overline D$ is compact, so $EG - F^2 \ge m > 0$ on it, and $\lvert \varphi H \rvert$ and the coefficients of $R$ are bounded on it. So there are $\varepsilon > 0$ and $C$ with
$$ \frac{E^t G^t - (F^t)^2}{EG - F^2} = 1 + s , \qquad s = -4t\varphi H + t^2 \frac{R}{EG - F^2} , \qquad \lvert s \rvert \le C\lvert t \rvert \le \tfrac12 $$
for $\lvert t \rvert < \varepsilon$. In particular $\mathbf{x}^t$ is regular on $\overline D$ for these $t$.

**Step 3: the derivative.** For $\lvert s \rvert \le \frac12$ we have $\lvert \sqrt{1 + s} - 1 - s/2 \rvert \le s^2/2$, by @thm:taylor-lagrange. With $\lVert \mathbf{x}^t_u \times \mathbf{x}^t_v \rVert = \sqrt{E^t G^t - (F^t)^2}$ from @eq:ffm-gram this gives
$$ \Big\lvert A(t) - A(0) + 2t \iint_D H \varphi \sqrt{EG - F^2} \, du \, dv \Big\rvert \le C' t^2 $$
with a constant $C'$. Divide by $t$ and let $t \to 0$.
:::

::: example ex:msf-sphere-variation (A sphere that grows)
On the sphere of radius $r$ about the origin, take the outer normal $N = \mathbf{x}/r$ and $\varphi = 1$. Then $N_u = \mathbf{x}_u / r$, so $e = -E/r$, $f = -F/r$, $g = -G/r$, and $H = -1/r$. The variation $\mathbf{x}^t = (1 + t/r)\mathbf{x}$ is the sphere of radius $r + t$. The formula gives $A'(0) = -2 \cdot (-1/r) \cdot 4\pi r^2 = 8\pi r$, which is the derivative of $4\pi(r + t)^2$ at $t = 0$.
:::

The sign in @eq:msf-first-variation has a meaning. The vector $HN$ does not depend on the choice of $N$, since $H$ changes sign with $N$. A push in the direction of $HN$ makes the area smaller. On the sphere of @ex:msf-sphere-variation, $HN = -\mathbf{x}/r^2$ points to the centre.

## Minimal surfaces

::: definition def:msf-minimal-surface (Minimal surface)
A regular surface is a **minimal surface** if its mean curvature is $0$ at each point. A parametrization $\mathbf{x}$ is minimal if $H = 0$ on its domain.
:::

::: lean def:msf-minimal-surface
:::

The condition $H = 0$ does not depend on the choice of the unit normal, so it is defined on all regular surfaces, also on surfaces that are not orientable. The name comes from the next theorem: minimal surfaces are the critical points of area. Many of them do not have the least area for their boundary (@sec:msf-plateau), so "minimal" means "critical" here.

::: corollary cor:msf-critical (Critical for area)
A parametrization $\mathbf{x} \colon U \to S$ is minimal if and only if $A'(0) = 0$ for each normal variation of each region $\mathbf{x}(\overline D)$ by a function $\varphi$ that is $0$ on the boundary of $D$.
:::

::: proof
If $H = 0$, then @eq:msf-first-variation gives $A'(0) = 0$. Suppose that $H(u_0, v_0) \ne 0$. Choose a disc $D$ of centre $(u_0, v_0)$ and radius $\rho$ with $\overline D \subseteq U$, and let $\varphi = H \cdot (\rho^2 - (u - u_0)^2 - (v - v_0)^2)$. Then $\varphi = 0$ on the boundary circle, and
$$ A'(0) = -2 \iint_D H^2 \big( \rho^2 - (u - u_0)^2 - (v - v_0)^2 \big) \sqrt{EG - F^2} \, du \, dv < 0 , $$
since the integrand is continuous, at least $0$ on $D$, and positive near the centre.
:::

## Graphs and the equation of Lagrange

Lagrange looked for the graph of least area over a region of the plane, with given heights on its boundary. The area of the graph of $h$ over $D$ is $\iint_D \sqrt{1 + h_x^2 + h_y^2} \, dx \, dy$. For the graph chart the condition $H = 0$ becomes a partial differential equation for $h$.

::: proposition prop:msf-minimal-equation (The minimal surface equation)
Let $h$ be smooth on an open set $V \subseteq \mathbb{R}^2$, and let $W = \sqrt{1 + h_x^2 + h_y^2}$. The graph of $h$ has the mean curvature
$$ H = \frac{(1 + h_y^2)h_{xx} - 2h_x h_y h_{xy} + (1 + h_x^2)h_{yy}}{2W^3} $$
for the normal $N = (-h_x, -h_y, 1)/W$. So the graph is minimal if and only if
$$ (1 + h_y^2) \, h_{xx} - 2 h_x h_y \, h_{xy} + (1 + h_x^2) \, h_{yy} = 0 . $$ {#eq:msf-minimal-equation}
:::

::: proof
The chart $\mathbf{x}(x, y) = (x, y, h)$ has $\mathbf{x}_x = (1, 0, h_x)$ and $\mathbf{x}_y = (0, 1, h_y)$. So $E = 1 + h_x^2$, $F = h_x h_y$, $G = 1 + h_y^2$ and $EG - F^2 = W^2$, and $\mathbf{x}_x \times \mathbf{x}_y = (-h_x, -h_y, 1)$ gives $N$. The second derivatives are $(0, 0, h_{xx})$, $(0, 0, h_{xy})$ and $(0, 0, h_{yy})$, so $e = h_{xx}/W$, $f = h_{xy}/W$ and $g = h_{yy}/W$ by @lem:gmap-second-form-coefficients. Put these into @eq:msf-mean.
:::

::: lean prop:msf-minimal-equation
:::

The equation @eq:msf-minimal-equation is the **minimal surface equation**. Its left side $M$ is also $W^3 \operatorname{div}(\nabla h / W)$, the form that Lagrange found as the condition for a critical area (@exr:msf-graph-equation). Affine functions $h = a + bx + cy$ solve it, and their graphs are planes. Lagrange found no other solution, and Meusnier found the first ones that are not planes: the catenoid and the helicoid of @sec:msf-examples.

::: check chk:msf-variation
1. For the plane $z = 0$ with $N = (0, 0, 1)$ and $\varphi = 1$, what is $\mathbf{x}^t$, and why is $A'(0) = 0$?
2. On a cylinder of radius $r$ with the outer normal, what is $H$? Which sign of $t$ in a variation with $\varphi = 1$ makes the area smaller?
3. Check @eq:msf-minimal-equation for $h = x^2 - y^2$ at the origin and at $(1, 0)$. Is the graph minimal?
:::
