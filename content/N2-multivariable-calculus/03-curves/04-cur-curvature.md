---
title: Curvature
---

A line does not bend, a small circle bends sharply, and a large circle bends gently. The curvature puts a number on this. For a curve of unit speed the velocity is the unit tangent, and the curvature is the rate at which the unit tangent turns as we move along the curve.

## Curvature of a unit speed curve

Let $\boldsymbol{\beta}$ be a curve of unit speed and of class $C^2$, and write $\mathbf{T}(s) = \boldsymbol{\beta}'(s)$ for its unit tangent. Since $\mathbf{T} \cdot \mathbf{T} = 1$, the product rule @eq:cur-product-rules gives $2\mathbf{T} \cdot \mathbf{T}' = 0$. So the acceleration $\mathbf{T}' = \boldsymbol{\beta}''$ of a unit speed curve is orthogonal to the curve: it changes the direction of the motion and not the speed.

::: definition def:curvature (Curvature)
The **curvature** of a unit speed curve $\boldsymbol{\beta}$ of class $C^2$ is $\kappa(s) = \lVert \boldsymbol{\beta}''(s) \rVert = \lVert \mathbf{T}'(s) \rVert$. The curvature of a regular curve $\boldsymbol{\gamma}$ of class $C^2$ at $t$ is the curvature of its reparametrization by arc length (@thm:arc-length-parametrization) at the point $s(t)$.
:::

::: lean def:curvature
:::

Two unit speed parametrizations differ by $s \mapsto \pm s + c$, so they have the same $\boldsymbol{\beta}''$ up to the order of the points, and the curvature does not depend on the choice. If we turn the direction around, $\mathbf{T}$ changes sign but $\lVert \mathbf{T}' \rVert$ does not.

::: example ex:cur-line-circle (Lines and circles)
1. The line $\boldsymbol{\beta}(s) = \mathbf{a} + s\mathbf{u}$ with $\lVert \mathbf{u} \rVert = 1$ has $\boldsymbol{\beta}'' = \mathbf{0}$, so its curvature is 0. Conversely, if $\kappa = 0$ on an interval, then $\mathbf{T}' = \mathbf{0}$, so $\mathbf{T}$ is constant by @prop:zero-derivative-constant, and the curve is a piece of a line.
2. The circle of radius $r$ by arc length is $\boldsymbol{\beta}(s) = (r\cos(s/r), r\sin(s/r))$. Then $\boldsymbol{\beta}''(s) = -\tfrac{1}{r}(\cos(s/r), \sin(s/r))$, and the curvature is $1/r$ at each point. A small circle has a large curvature.
:::

## Formulas for any parameter

The arc length parameter is rarely explicit (@pit:cur-arc-length-explicit), so we need the curvature in terms of the given parameter. In $\mathbb{R}^3$ the cross product gives a formula, and a plane curve is a space curve with third coordinate 0.

::: proposition prop:curvature-plane-formula (Curvature from any parameter) {lean="none: the proof needs the reparametrization by arc length, which this library has not stated yet"}
Let $\boldsymbol{\gamma}$ be a regular curve of class $C^2$ in $\mathbb{R}^3$. Its curvature is
$$ \kappa = \frac{\lVert \boldsymbol{\gamma}' \times \boldsymbol{\gamma}'' \rVert}{\lVert \boldsymbol{\gamma}' \rVert^3} . $$ {#eq:cur-curvature-space}
For a plane curve $\boldsymbol{\gamma}(t) = (x(t), y(t))$ this is
$$ \kappa = \frac{|x'y'' - y'x''|}{(x'^2 + y'^2)^{3/2}} . $$ {#eq:cur-curvature-plane}
:::

::: proof
Let $v = \lVert \boldsymbol{\gamma}' \rVert$ be the speed, the derivative of the arc length function $s(t)$. We have $\boldsymbol{\gamma}(t) = \boldsymbol{\beta}(s(t))$, where $\boldsymbol{\beta}$ is the unit speed reparametrization. By the chain rule and the product rule,
$$ \boldsymbol{\gamma}' = v \, \mathbf{T} , \qquad \boldsymbol{\gamma}'' = v' \, \mathbf{T} + v^2 \, \mathbf{T}' , $$
where $\mathbf{T}$ and $\mathbf{T}'$ are taken at $s(t)$, and $\mathbf{T}'$ is the derivative with respect to $s$. Since $\mathbf{T} \times \mathbf{T} = \mathbf{0}$ (@prop:cross-rules),
$$ \boldsymbol{\gamma}' \times \boldsymbol{\gamma}'' = v^3 \, \mathbf{T} \times \mathbf{T}' . $$
The vectors $\mathbf{T}$ and $\mathbf{T}'$ are orthogonal and $\lVert \mathbf{T} \rVert = 1$, so Lagrange's identity of @prop:cross-orthogonal gives $\lVert \mathbf{T} \times \mathbf{T}' \rVert = \lVert \mathbf{T}' \rVert = \kappa$. This proves @eq:cur-curvature-space. For the plane curve we take $\boldsymbol{\gamma} = (x, y, 0)$. Then $\boldsymbol{\gamma}' \times \boldsymbol{\gamma}'' = (0, 0, x'y'' - y'x'')$, and @eq:cur-curvature-space becomes @eq:cur-curvature-plane.
:::

The graph of a function $f$ of class $C^2$ is the curve $(t, f(t))$, with $x' = 1$ and $x'' = 0$. So its curvature is
$$ \kappa = \frac{|f''|}{(1 + f'^2)^{3/2}} . $$ {#eq:cur-curvature-graph}
At a point where $f' = 0$ the curvature is $|f''|$. The second derivative of N1 measures the bending of a graph only where its tangent is horizontal; elsewhere the slope enters through the denominator.

::: example ex:cur-curvature-examples (Curvature of a parabola and of an ellipse)
1. For the parabola $y = x^2$, @eq:cur-curvature-graph gives $\kappa = 2/(1 + 4x^2)^{3/2}$. The curvature is largest, 2, at the vertex, and it tends to 0 as the parabola becomes straighter far out.
2. For the ellipse $(a\cos t, b\sin t)$ with $a, b > 0$, $x'y'' - y'x'' = (-a\sin t)(-b\sin t) - (b\cos t)(-a\cos t) = ab$. So
$$ \kappa(t) = \frac{ab}{(a^2\sin^2 t + b^2\cos^2 t)^{3/2}} . $$
For $a > b$ the curvature is largest, $a/b^2$, at the ends $(\pm a, 0)$ of the long axis, and smallest, $b/a^2$, at the ends of the short axis. For $a = b = r$ we get the circle again, with $\kappa = 1/r$.
:::

## Signed curvature and the osculating circle

For a plane curve we can also tell to which side it bends. Let $J(x, y) = (-y, x)$ be the rotation by a right angle. For a unit speed plane curve, $\mathbf{T}'$ is orthogonal to $\mathbf{T}$, so it is a multiple of $J\mathbf{T}$:
$$ \mathbf{T}'(s) = k(s) \, J\mathbf{T}(s) , \qquad k = x'y'' - y'x'' . $$ {#eq:cur-signed-curvature}
The number $k$ is the [signed curvature]{.idx}, and $\kappa = |k|$. It is positive where the curve turns to the left, counterclockwise, and negative where it turns to the right. At an [inflection point]{.idx} it changes sign. For a curve with any parameter, the signed curvature is $(x'y'' - y'x'')/(x'^2 + y'^2)^{3/2}$, by the proof of @prop:curvature-plane-formula.

Designers of curves for cars and ships draw the curvature as a comb: at many points of the curve a tooth goes out along the normal, with a length proportional to $|k|$, as in @fig:cur-curvature-comb. Where the teeth change side, the curve has an inflection point. A jump in the length of the teeth shows a jump in the curvature, which the eye sees as a fault in the reflections of a polished surface.

::: figure fig:cur-curvature-comb {fig=n2-curvature-comb width=0.9}
The curvature comb of the curve $y = x^3 - x$ for $-1.3 \le x \le 1.3$. Each tooth starts on the curve and ends at the point $\boldsymbol{\gamma} - 0.1\,k\,J\mathbf{T}$, so it has the length $0.1\,|k|$ and points away from the side to which the curve bends. The teeth change side at the inflection point $(0, 0)$, and they are longest near the two bends at $x = \pm 1/\sqrt{3}$.
:::

The circle that fits a curve best at a point has the same tangent and the same curvature there, and it lies on the side to which the curve bends.

::: definition def:osculating-circle (Osculating circle)
Let $\boldsymbol{\gamma}$ be a regular curve of class $C^2$ in the plane with curvature $\kappa(t) > 0$. Let $\mathbf{N}(t) = \mathbf{T}'/\kappa$ be the unit vector in the direction of $\mathbf{T}'$, the derivative taken with respect to arc length. The **osculating circle** of $\boldsymbol{\gamma}$ at $t$ is the circle with the radius $\rho = 1/\kappa(t)$ and the centre $\boldsymbol{\gamma}(t) + \rho \, \mathbf{N}(t)$.
:::

::: lean def:osculating-circle
:::

The number $\rho = 1/\kappa$ is the [radius of curvature]{.idx}, and the centre of the osculating circle is the [centre of curvature]{.idx}. The name comes from the Latin osculari, to kiss. The circle passes through $\boldsymbol{\gamma}(t)$, its tangent there is the tangent of the curve, and its curvature $1/\rho$ equals the curvature of the curve. @exr:cur-osculating-contact shows that no other circle agrees with the curve so closely. At a distance $h$ along the curve, the distance from the curve to the circle is at most of order $h^3$. For each other circle tangent to the curve it is of order $h^2$.

::: example ex:cur-osculating-parabola (Osculating circles of a parabola)
For $y = x^2$ at the vertex, $\kappa = 2$, so the osculating circle has radius $1/2$ and centre $(0, 1/2)$. At the point $(1/2, 1/4)$ we have $f' = 1$ and $f'' = 2$, so $\kappa = 2/2^{3/2} = 1/\sqrt{2}$ and $\rho = \sqrt{2}$. The curve turns to the left there, so $\mathbf{N} = J\mathbf{T} = (-1, 1)/\sqrt{2}$, and the centre is $(1/2, 1/4) + (-1, 1) = (-1/2, 5/4)$. @fig:cur-osculating-circle shows both circles.
:::

::: figure fig:cur-osculating-circle {fig=n2-osculating-circle width=0.6}
The parabola $y = x^2$ with its osculating circles at the vertex, of radius $1/2$, and at the point $(1/2, 1/4)$, of radius $\sqrt{2}$. Each circle has the same tangent and the same curvature as the parabola at the point of contact, and its centre lies on the normal on the side to which the parabola bends.
:::

::: check chk:cur-curvature
1. Find the curvature of the curve $y = \ln x$ at $x = 1$, and its osculating circle there.
2. Find the curvature of the helix $(\cos t, \sin t, t)$ with @eq:cur-curvature-space.
:::
