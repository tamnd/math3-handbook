---
title: Surfaces of revolution with constant curvature
---

A surface of revolution has constant curvature when its profile solves a linear differential equation of the second order. This section solves it for $K = 0$, $1$ and $-1$, and finds the pseudosphere among the solutions.

## The equation of the profile

Let $\boldsymbol{\beta}(s) = (\varphi(s), \psi(s))$ be a curve in the $xz$-plane, parametrized by arc length, with $\varphi > 0$. Turning it about the $z$-axis gives the chart
$$ \mathbf{x}(s, \theta) = \big( \varphi(s)\cos\theta, \ \varphi(s)\sin\theta, \ \psi(s) \big) , $$ {#eq:ccs-chart}
with $E = 1$, $F = 0$, $G = \varphi^2$ and $K = -\varphi''/\varphi$ (@prop:gcv-revolution). So $K$ is a constant exactly when
$$ \varphi'' + K\varphi = 0 . $$ {#eq:ccs-profile}
Since $\varphi'^2 + \psi'^2 = 1$, the height is
$$ \psi(s) = \int_0^s \sqrt{1 - \varphi'(t)^2}\, dt , $$ {#eq:ccs-height}
up to its sign and a constant. So a solution of @eq:ccs-profile gives a profile exactly on the intervals where $\lvert \varphi' \rvert \le 1$.

A homothety $\mathbf{p} \mapsto c\,\mathbf{p}$ with $c > 0$ multiplies lengths by $c$ and the Gauss curvature by $1/c^2$. So it is enough to find the surfaces with $K = 1$, $0$ and $-1$.

::: theorem thm:ccs-revolution (Surfaces of revolution with constant curvature) {lean="none: Lean checks only that each listed function solves the equation of the profile, not that the profile of a surface of revolution with constant curvature must be one of these functions"}
Let $S$ be a surface of revolution whose profile $(\varphi, \psi)$ is parametrized by arc length on an interval, with $\varphi > 0$, and let $K$ be constant on $S$. After a shift of $s$ and, if needed, the change $s \mapsto -s$, the function $\varphi$ is one of the following, and $\psi$ is given by @eq:ccs-height.

1. If $K = 0$, then $\varphi = as + b$ with $\lvert a \rvert \le 1$.
2. If $K = 1$, then $\varphi = C\cos s$ with $C > 0$.
3. If $K = -1$, then $\varphi = C\cosh s$ or $\varphi = C\sinh s$ with $C > 0$, or $\varphi = e^{-s}$.
:::

::: proof
The solutions of @eq:ccs-profile are $as + b$ for $K = 0$, and $\lvert a \rvert = \lvert \varphi' \rvert \le 1$. For $K = 1$ they are $A\cos s + B\sin s = C\cos(s - s_0)$ with $C = \sqrt{A^2 + B^2}$, and $C > 0$ since $\varphi > 0$. For $K = -1$ they are $\varphi = A\cosh s + B\sinh s$.

- If $\lvert A \rvert > \lvert B \rvert$, let $C = \sqrt{A^2 - B^2}$ and $\tanh s_0 = -B/A$. Then $\varphi = \pm C\cosh(s - s_0)$, and $\varphi > 0$ gives the sign $+$.
- If $\lvert A \rvert < \lvert B \rvert$, let $C = \sqrt{B^2 - A^2}$ and $\tanh s_0 = -A/B$. Then $\varphi = \pm C\sinh(s - s_0)$. The change $s \mapsto -s$ changes the sign, since $\sinh$ is odd.
- If $\lvert A \rvert = \lvert B \rvert$, then $\varphi = A e^{\pm s}$ with $A > 0$. The change $s \mapsto -s$ gives $A e^{-s}$, and the shift by $\log A$ gives $e^{-s}$.

The case $A = B = 0$ does not occur, since $\varphi > 0$.
:::

## Curvature 1 and curvature 0

For $K = 1$ and $C = 1$ the profile is $(\cos s, \sin s)$, and $S$ is the unit sphere without its poles. For $C < 1$ we have $\lvert \varphi' \rvert = C\lvert \sin s \rvert < 1$, and the profile on $(-\pi/2, \pi/2)$ reaches the axis at both ends. There it makes a nonzero angle with the axis, since $\boldsymbol{\beta}' = (\mp C, \sqrt{1 - C^2})$ at $s = \pm\pi/2$. The surface is a [spindle]{.idx} with two vertices like those of a cone. For $C > 1$ the profile exists only where $\lvert \sin s \rvert \le 1/C$. At the two ends $\psi' = 0$, so the tangent plane is horizontal, and the profile cannot go on with $\lvert \varphi' \rvert \le 1$. The surface is a [bulge]{.idx}, a barrel between two circles of radius $\sqrt{C^2 - 1}$. @fig:ccs-revolution shows a spindle and a bulge. Only $C = 1$ gives a compact surface without vertices or edges, and Liebmann's theorem in @sec:ccs-liebmann says that this is no accident.

For $K = 0$ the profile is a line. It gives the cylinder for $a = 0$, a cone for $0 < \lvert a \rvert < 1$, and a plane annulus for $\lvert a \rvert = 1$.

## Curvature $-1$

The three cases of $K = -1$ give three surfaces.

- The [hyperboloid type]{.idx}, $\varphi = C\cosh s$ on $\lvert s \rvert \le \operatorname{arsinh}(1/C)$. It is a spool whose narrowest circle, at $s = 0$, has the radius $C$. At the two ends $\lvert \varphi' \rvert = 1$, so the tangent plane is horizontal there, and the radius is $\sqrt{C^2 + 1}$.
- The [conic type]{.idx}, $\varphi = C\sinh s$ on $0 < s \le \operatorname{arcosh}(1/C)$, which needs $C < 1$. At $s = 0$ the profile meets the axis at a nonzero angle, as for a cone. At the other end the tangent plane is horizontal.
- The case $\varphi = e^{-s}$ on $s > 0$. At $s = 0$ the radius is $1$ and the tangent plane is horizontal. As $s \to \infty$ the surface comes close to the axis and never reaches it. This is the pseudosphere of the next definition.

::: figure fig:ccs-revolution {fig=g3-ccs-revolution width=1.0}
Surfaces of revolution with constant curvature. Top: $K = 1$, the sphere ($C = 1$), a spindle ($C = 0.7$) and a bulge ($C = 1.5$). Bottom: $K = -1$, the hyperboloid type ($C = 1$), the conic type ($C = 0.5$) and the pseudosphere.
:::

None of the surfaces with $K = -1$ can be continued past its edges with the same curvature. Hilbert's theorem in @sec:ccs-hilbert shows that this holds for every surface with $K = -1$, and not only for surfaces of revolution.

## The tractrix and the pseudosphere

::: definition def:ccs-pseudosphere (Tractrix and pseudosphere)
The **tractrix** is the curve
$$ \boldsymbol{\beta}(v) = \Big( \sin v, \ \cos v + \log\tan\frac{v}{2} \Big) , \qquad 0 < v < \pi , $$ {#eq:ccs-tractrix}
in the $xz$-plane. The **pseudosphere** is the surface of revolution of its part with $\pi/2 < v < \pi$ about the $z$-axis.
:::

::: lean def:ccs-pseudosphere
:::

The tractrix has $\boldsymbol{\beta}(\pi/2) = (1, 0)$ and $\boldsymbol{\beta}(\pi - v) = (x, -z)$ when $\boldsymbol{\beta}(v) = (x, z)$. So its two halves are mirror images in the $x$-axis. Its velocity is
$$ \boldsymbol{\beta}'(v) = \Big( \cos v, \ -\sin v + \frac{1}{\sin v} \Big) = \frac{\cos v}{\sin v}\,(\sin v, \cos v) , $$
which is $\mathbf{0}$ at $v = \pi/2$, where the curve has a cusp. The name comes from the Latin *trahere*, to drag. A weight on a string of length $1$ in the plane, dragged by a hand that walks along the $z$-axis, moves along a tractrix, since the string is always tangent to its path. @fig:ccs-tractrix shows this property.

::: proposition prop:ccs-pseudosphere (The pseudosphere)
1. For $v \ne \pi/2$, the tangent line of the tractrix at $\boldsymbol{\beta}(v)$ meets the $z$-axis at the distance $1$ from $\boldsymbol{\beta}(v)$.
2. Let $s = -\log\sin v$ for $\pi/2 < v < \pi$. Then $s$ is an arc length of the tractrix, it runs over $(0, \infty)$, and the pseudosphere has the chart @eq:ccs-chart with $\varphi = e^{-s}$. Its coefficients are $E = 1$, $F = 0$, $G = e^{-2s}$, and $K = -1$.
:::

::: proof
1. The tangent line is $\boldsymbol{\beta}(v) + \lambda\,(\sin v, \cos v)$. It meets the axis $x = 0$ at $\lambda = -1$, and $(\sin v, \cos v)$ is a unit vector.
2. For $\pi/2 < v < \pi$, $\lVert \boldsymbol{\beta}' \rVert = -\cos v/\sin v = ds/dv$. So $s$ increases with $v$, from $0$ at $v = \pi/2$ to $\infty$ at $v = \pi$, and it is an arc length. Then $\varphi = \sin v = e^{-s}$, and $K = -\varphi''/\varphi = -1$ by @prop:gcv-revolution.
:::

::: lean prop:ccs-pseudosphere
:::

::: figure fig:ccs-tractrix {fig=g3-ccs-tractrix width=0.8}
The tractrix @eq:ccs-tractrix, drawn with the $z$-axis horizontal, and its cusp $\boldsymbol{\beta}(\pi/2) = (1, 0)$. Each tangent segment from a point of the curve to the $z$-axis has length $1$.
:::

The pseudosphere is the case $\varphi = e^{-s}$ of @thm:ccs-revolution. Its edge is the circle $s = 0$, which the meridians reach after a finite length. Its area is $2\pi$ (@exr:ccs-pseudosphere-area), the same as the area of a hemisphere of radius $1$. Beltrami called the surfaces with constant negative curvature pseudospherical, since they have constant curvature like the sphere, but with the opposite sign.

::: check chk:ccs-revolution
1. Show that the profile of the spindle with $C = 1/2$ makes the angle $\pi/6$ with the axis at $s = \pi/2$.
2. Find the radius of the end circles of the hyperboloid type with $C = 1$.
3. Show that the half of the tractrix with $z \ge 0$ is the graph $z = \operatorname{arcosh}(1/x) - \sqrt{1 - x^2}$ over $0 < x \le 1$.
:::
