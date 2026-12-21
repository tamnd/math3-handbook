---
title: Special curves
---

The natural equations make it possible to describe classes of curves by conditions on $\kappa$ and $\tau$. This section does it for four classes. They are the curves on a sphere, curves whose tangent keeps a fixed angle with a direction, curves that share their principal normal lines with a second curve, and the involutes and evolutes. In the whole section $\boldsymbol{\beta}$ is a unit speed curve with $\kappa > 0$, of class $C^4$ where we differentiate $\kappa$ and $\tau$.

## Curves on a sphere

::: definition def:scv-spherical-curve (Spherical curve)
A curve is a **spherical curve** if its trace lies on a sphere $\lVert \mathbf{x} - \mathbf{c} \rVert = r$ with $r > 0$.
:::

::: lean def:scv-spherical-curve
:::

A circle on a sphere has constant curvature at least $1/r$, and a great circle has curvature $1/r$. For other spherical curves the curvature changes, and the torsion has to fit. Write $\rho = 1/\kappa$ for the radius of curvature and $\sigma = 1/\tau$ where $\tau \ne 0$.

::: theorem thm:scv-spherical (Curves on a sphere)
Let $\tau \ne 0$ on the interval of $\boldsymbol{\beta}$. Then $\boldsymbol{\beta}$ is a spherical curve if and only if
$$ \rho\tau + (\rho'\sigma)' = 0 . $$ {#eq:scv-spherical}
In this case the centre of the sphere is $\mathbf{c} = \boldsymbol{\beta} + \rho\mathbf{N} + \rho'\sigma\mathbf{B}$, and its radius is $r$ with $r^2 = \rho^2 + (\rho'\sigma)^2$.
:::

::: proof
Let $\boldsymbol{\beta}$ lie on the sphere with centre $\mathbf{c}$ and radius $r$, and let $\mathbf{y} = \boldsymbol{\beta} - \mathbf{c}$. Differentiate $\mathbf{y} \cdot \mathbf{y} = r^2$ three times with the Frenet equations:
$$ \mathbf{T} \cdot \mathbf{y} = 0 , \qquad \kappa\,\mathbf{N} \cdot \mathbf{y} + 1 = 0 , \qquad \tau\,\mathbf{B} \cdot \mathbf{y} = -\rho' . $$
In the third equation we used $(\mathbf{N} \cdot \mathbf{y})' = (-\kappa\mathbf{T} + \tau\mathbf{B}) \cdot \mathbf{y} + \mathbf{N} \cdot \mathbf{T}$ and $\mathbf{N} \cdot \mathbf{y} = -\rho$. So $\mathbf{y} = -\rho\mathbf{N} - \rho'\sigma\mathbf{B}$, which gives the centre and the radius. Differentiate $\mathbf{B} \cdot \mathbf{y} = -\rho'\sigma$ once more: $-\tau\,\mathbf{N} \cdot \mathbf{y} = -(\rho'\sigma)'$, that is, $\tau\rho = -(\rho'\sigma)'$.

Conversely, let @eq:scv-spherical hold and let $\mathbf{c} = \boldsymbol{\beta} + \rho\mathbf{N} + \rho'\sigma\mathbf{B}$. With the Frenet equations,
$$ \mathbf{c}' = \mathbf{T} + \rho'\mathbf{N} + \rho(-\kappa\mathbf{T} + \tau\mathbf{B}) + (\rho'\sigma)'\mathbf{B} - \rho'\sigma\tau\mathbf{N} = \big(\rho\tau + (\rho'\sigma)'\big)\mathbf{B} = \mathbf{0} . $$
So $\mathbf{c}$ is a fixed point, and $\lVert \boldsymbol{\beta} - \mathbf{c} \rVert^2 = \rho^2 + (\rho'\sigma)^2$. The derivative of the right side is $2\rho\rho' + 2\rho'\sigma(\rho'\sigma)' = 2\rho\rho' - 2\rho'\sigma\rho\tau = 0$. So the distance to $\mathbf{c}$ is constant.
:::

The sphere through four nearby points of a curve tends to the sphere with centre $\boldsymbol{\beta} + \rho\mathbf{N} + \rho'\sigma\mathbf{B}$, the [osculating sphere]{.idx} (@exr:scv-osculating-sphere). The theorem says that a curve lies on a sphere when its osculating sphere does not move. Its centre lies on the line through the centre of curvature $\boldsymbol{\beta} + \rho\mathbf{N}$ in the direction $\mathbf{B}$, the [polar axis]{.idx}.

::: example ex:scv-viviani-sphere (Viviani's curve on its sphere)
Viviani's curve of @ex:scv-viviani lies on the sphere $x^2 + y^2 + z^2 = 4$, since $(1 + \cos t)^2 + \sin^2 t + 4\sin^2(t/2) = 2 + 2\cos t + 2 - 2\cos t = 4$. At $t = 1.2$ @fig:scv-spherical draws $\rho\mathbf{N}$ and $\rho'\sigma\mathbf{B}$ from the point. Their sum ends at the origin, the centre of the sphere. The formula holds where $\tau \ne 0$, that is, away from $t = \pi$. At $t = \pi$ the torsion is $0$, and so is $\rho'$, since $\kappa$ has a maximum there.
:::

::: figure fig:scv-spherical {fig=g3-scv-spherical width=0.62}
Viviani's curve on the sphere of radius $2$. From the point at $t = 1.2$ the vector $\rho\mathbf{N}$ reaches the centre of curvature, and the vector $\rho'\sigma\mathbf{B}$ continues to the centre of the sphere.
:::

## Generalized helices

::: definition def:scv-generalized-helix (Generalized helix)
A curve is a **generalized helix** if there are a unit vector $\mathbf{u}$ and a constant $c$ with $\mathbf{T} \cdot \mathbf{u} = c$ at every point: the tangent makes a constant angle with a fixed direction.
:::

::: lean def:scv-generalized-helix
:::

A circular helix with axis $\mathbf{u}$ is a generalized helix. Another example is a curve that winds on any cylinder with the axis $\mathbf{u}$ and rises at a constant angle. Lancret stated in 1802 the test for these curves, published in 1806 [@lancret1806].

::: theorem thm:scv-lancret (Lancret's theorem)
A unit speed curve with $\kappa > 0$ is a generalized helix if and only if $\tau/\kappa$ is constant.
:::

::: proof
Let $\mathbf{T} \cdot \mathbf{u} = c$. Then $0 = \mathbf{T}' \cdot \mathbf{u} = \kappa\,\mathbf{N} \cdot \mathbf{u}$, so $\mathbf{u}$ lies in the plane of $\mathbf{T}$ and $\mathbf{B}$: $\mathbf{u} = \cos\theta\,\mathbf{T} + \sin\theta\,\mathbf{B}$, with $\cos\theta = c$ constant. If $\sin\theta = 0$, then $\mathbf{T} = \pm\mathbf{u}$ is constant and $\kappa = 0$, which is excluded. Differentiate:
$$ \mathbf{0} = \mathbf{u}' = (\kappa\cos\theta - \tau\sin\theta)\,\mathbf{N} , $$
so $\tau/\kappa = \cot\theta$ is constant. Conversely, let $\tau/\kappa = \cot\theta$ with $0 < \theta < \pi$, and let $\mathbf{u} = \cos\theta\,\mathbf{T} + \sin\theta\,\mathbf{B}$. The same computation gives $\mathbf{u}' = \mathbf{0}$. So $\mathbf{u}$ is a fixed unit vector, and $\mathbf{T} \cdot \mathbf{u} = \cos\theta$.
:::

The curve $(3t - t^3, 3t^2, 3t + t^3)$ has $\kappa = \tau$ at every point (@exr:scv-three-curves). It is a generalized helix with $\theta = \pi/4$, but it is not a circular helix, since its curvature changes.

## Bertrand curves

::: definition def:scv-bertrand-curve (Bertrand curve)
A curve $\boldsymbol{\beta}$ with $\kappa > 0$ is a **Bertrand curve** if there are a function $a \ne 0$ and a second regular curve $\bar{\boldsymbol{\beta}} = \boldsymbol{\beta} + a\mathbf{N}$ with $\bar\kappa > 0$, whose principal normal at $\bar{\boldsymbol{\beta}}(s)$ is $\pm\mathbf{N}(s)$. The curve $\bar{\boldsymbol{\beta}}$ is a [Bertrand mate]{.idx} of $\boldsymbol{\beta}$.
:::

::: lean def:scv-bertrand-curve
:::

The two curves share their principal normal lines. Bertrand found in 1850 which curves have a mate [@bertrand1850]. The function $a$ is constant, since $\bar{\boldsymbol{\beta}}' = (1 - a\kappa)\mathbf{T} + a'\mathbf{N} + a\tau\mathbf{B}$ must be orthogonal to $\mathbf{N}$. So the distance between mates is constant. @exr:scv-bertrand shows that a curve with $\tau \ne 0$ is a Bertrand curve if and only if $a\kappa + b\tau = 1$ for constants $a \ne 0$ and $b$. Every circular helix is a Bertrand curve, and it has infinitely many mates.

## Involutes and evolutes

Wind a string on a curve and unwind it, keeping it tight. The end of the string traces an involute.

::: definition def:scv-involute (Involute)
Let $\boldsymbol{\beta}$ be a unit speed curve and $c$ a constant. The curve $\boldsymbol{\iota}(s) = \boldsymbol{\beta}(s) + (c - s)\mathbf{T}(s)$ is an **involute** of $\boldsymbol{\beta}$.
:::

::: lean def:scv-involute
:::

The string has the length $c - s$ from the point of contact $\boldsymbol{\beta}(s)$, so its end is at $\boldsymbol{\iota}(s)$. Since $\boldsymbol{\iota}' = \mathbf{T} + (c - s)\kappa\mathbf{N} - \mathbf{T} = (c - s)\kappa\mathbf{N}$, the involute crosses each tangent line of $\boldsymbol{\beta}$ at a right angle. The involute of the unit circle $(\cos s, \sin s)$ with $c = 0$ is $(\cos s + s\sin s, \, \sin s - s\cos s)$, the left panel of @fig:scv-involute.

::: definition def:scv-evolute (Evolute)
Let $\boldsymbol{\beta}$ be a plane unit speed curve with $\kappa > 0$. The curve $\mathbf{e}(s) = \boldsymbol{\beta}(s) + \rho(s)\mathbf{N}(s)$ of its centres of curvature is its **evolute**.
:::

::: lean def:scv-evolute
:::

::: proposition prop:scv-evolute-centres (The evolute)
Let $\boldsymbol{\beta}$ be a plane unit speed curve with $\kappa > 0$ and $\kappa' \ne 0$ on an interval. Then $\mathbf{e}' = \rho'\mathbf{N}$. So the evolute is regular, its tangent line at $\mathbf{e}(s)$ is the normal line of $\boldsymbol{\beta}$ at $\boldsymbol{\beta}(s)$, and its length from $s_1$ to $s_2$ is $\lvert \rho(s_2) - \rho(s_1) \rvert$. The curve $\boldsymbol{\beta}$ is an involute of its evolute.
:::

::: proof
For a plane curve $\mathbf{N}' = -\kappa\mathbf{T}$, so $\mathbf{e}' = \mathbf{T} + \rho'\mathbf{N} - \rho\kappa\mathbf{T} = \rho'\mathbf{N}$. Since $\rho' = -\kappa'/\kappa^2 \ne 0$, $\rho'$ has one sign and $\mathbf{e}$ is regular with the length $\int_{s_1}^{s_2} \lvert\rho'\rvert = \lvert \rho(s_2) - \rho(s_1) \rvert$. Let $\rho' > 0$; the other case is the same with the signs changed. The arc length of $\mathbf{e}$ from $s_1$ is $u = \rho - \rho(s_1)$, and its unit tangent is $\mathbf{N}$. The involute of $\mathbf{e}$ with the constant $c = -\rho(s_1)$ is $\mathbf{e} + (c - u)\mathbf{N} = \mathbf{e} - \rho\mathbf{N} = \boldsymbol{\beta}$.
:::

::: lean prop:scv-evolute-centres
:::

So the evolute is the curve that all normal lines touch, and the curve is the end of a string unwound from its evolute. The evolute has a cusp where $\kappa' = 0$, at a vertex of the curve. For the parabola $y = x^2/2$, parametrized by $x = t$, the centre of curvature is $(-t^3, \, 1 + 3t^2/2)$ (@exr:scv-evolute-parabola). This is a semicubical parabola with its cusp at the vertex $t = 0$, the right panel of @fig:scv-involute.

::: figure fig:scv-involute {fig=g3-scv-involute width=1.0}
Left: the involute of the unit circle, with five strings tangent to the circle. Right: the parabola $y = x^2/2$, some of its normal lines, and its evolute $(-t^3, 1 + 3t^2/2)$, which all normal lines touch.
:::

::: check chk:scv-special
1. A curve on the sphere of radius $r$ has constant curvature $\kappa$. Show that it is a circle, with $\kappa \ge 1/r$.
2. Is the twisted cubic $(t, t^2, t^3)$ a generalized helix?
3. Find the evolute of the circle of radius $R$.
:::
