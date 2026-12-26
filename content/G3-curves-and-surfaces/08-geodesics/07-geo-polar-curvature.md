---
title: Curvature in polar coordinates
---

In geodesic polar coordinates the first fundamental form has the one coefficient $G$, and the formula for $K$ in orthogonal coordinates becomes a differential equation for $\sqrt{G}$ along each radial geodesic. Its initial values are the same on all surfaces. So the Gauss curvature tells how fast the geodesic circles grow, and a flat surface is locally a piece of the plane.

## The equation of Jacobi

::: theorem thm:geo-jacobi-polar (The metric in polar coordinates)
In geodesic polar coordinates about $\mathbf{p}$, let $E = 1$, $F = 0$ and $g = \sqrt{G}$. Then, with $K$ at the point $\mathbf{x}(\rho, \theta)$,
$$ g_{\rho\rho} + K\,g = 0 , $$ {#eq:geo-jacobi}
and for each $\theta$, $g \to 0$ and $g_\rho \to 1$ as $\rho \to 0$. Moreover $g = \rho\,h$ with a smooth function $h(\rho, \theta)$ on $(-\varepsilon, \varepsilon) \times \mathbb{R}$ with $h(0, \theta) = 1$.
:::

::: proof
With $u = \rho$, $v = \theta$, $E = 1$ and $\sqrt{EG} = g$, the formula @eq:egr-orthogonal reads
$$ K = -\frac{1}{2g} \Big( \frac{G_\rho}{g} \Big)_\rho = -\frac{1}{2g}\,(2g_\rho)_\rho = -\frac{g_{\rho\rho}}{g} , $$
since $G_\rho = 2g\,g_\rho$. This is @eq:geo-jacobi.

For the limits, let $\mathbf{u}(\theta) = \cos\theta\,\mathbf{e}_1 + \sin\theta\,\mathbf{e}_2$ and $\mathbf{u}^\perp(\theta) = -\sin\theta\,\mathbf{e}_1 + \cos\theta\,\mathbf{e}_2$. By the chain rule, $\mathbf{x}_\theta = \rho\,d(\exp_{\mathbf{p}})_{\rho\mathbf{u}}(\mathbf{u}^\perp)$. Let $h(\rho, \theta) = \lVert d(\exp_{\mathbf{p}})_{\rho\mathbf{u}}(\mathbf{u}^\perp) \rVert$ for $\lvert \rho \rvert < \varepsilon$. The vector inside the norm is a smooth function of $(\rho, \theta)$, and it is not zero, because $\exp_{\mathbf{p}}$ is a diffeomorphism on $B_\varepsilon(\mathbf{0})$. So $h$ is smooth, and $h(0, \theta) = \lVert \mathbf{u}^\perp \rVert = 1$ by @thm:geo-exp-diffeo. For $\rho > 0$ we have $g = \lVert \mathbf{x}_\theta \rVert = \rho h$. Then $g \to 0$ and $g_\rho = h + \rho h_\rho \to 1$.
:::

The equation @eq:geo-jacobi is the **Jacobi equation** along a radial geodesic. When $K$ is constant it has constant coefficients, and its solution with the two limits is $\sin(\sqrt{K}\rho)/\sqrt{K}$, $\rho$ or $\sinh(\sqrt{-K}\rho)/\sqrt{-K}$, for $K > 0$, $K = 0$ or $K < 0$. On the unit sphere this is $\sqrt{G} = \sin\rho$, as we found at the end of @sec:geo-exponential.

## The length of a geodesic circle

The function $g = \rho h$ is smooth in $(\rho, \theta)$ up to $\rho = 0$, so it has a Taylor expansion in $\rho$ there. We have $g(0, \theta) = 0$ and $g_\rho(0, \theta) = 1$. By @eq:geo-jacobi and continuity, $g_{\rho\rho}(0, \theta) = -K(\mathbf{p}) \cdot 0 = 0$. The derivative of @eq:geo-jacobi in $\rho$ is $g_{\rho\rho\rho} = -(K \circ \mathbf{x})_\rho\,g - (K \circ \mathbf{x})\,g_\rho$. Here $(K \circ \mathbf{x})_\rho = dK(\mathbf{x}_\rho)$ is bounded, since $\lVert \mathbf{x}_\rho \rVert = 1$, and $g \to 0$, so $g_{\rho\rho\rho}(0, \theta) = -K(\mathbf{p})$. Taylor's theorem, with a bound on the fourth derivative on a compact set $[0, \varepsilon/2] \times [0, 2\pi]$, gives
$$ g(\rho, \theta) = \rho - \frac{K(\mathbf{p})}{6}\,\rho^3 + R(\rho, \theta) , \qquad \lvert R(\rho, \theta) \rvert \le M\rho^4 , $$ {#eq:geo-g-taylor}
with a constant $M$ that does not depend on $\theta$.

::: theorem thm:geo-circumference (Bertrand, Diguet and Puiseux) {lean="none: this library has only the step from the first formula to the second, not the expansion of the length of the geodesic circle"}
Let $C(r)$ be the length of the geodesic circle of radius $r$ about $\mathbf{p}$. Then
$$ C(r) = 2\pi r - \frac{\pi}{3}\,K(\mathbf{p})\,r^3 + O(r^4) , \qquad K(\mathbf{p}) = \lim_{r \to 0} \frac{3}{\pi} \cdot \frac{2\pi r - C(r)}{r^3} . $$ {#eq:geo-circumference}
:::

::: proof
Integrate @eq:geo-g-taylor over $0 \le \theta \le 2\pi$ with $\rho = r$, and use @eq:geo-circle-length.
:::

A bug on the surface can measure $K(\mathbf{p})$ with a rope. It walks the distance $r$ from $\mathbf{p}$ in all directions, marks the points, and measures the length of the closed curve through them. If the curve is shorter than $2\pi r$, the curvature is positive, and if it is longer, the curvature is negative. This is one more proof that $K$ is intrinsic, and it needs no chart. In the same way the area of the geodesic disc of radius $r$ is $\pi r^2 - \frac{\pi}{12}K(\mathbf{p})\,r^4 + O(r^5)$ (@exr:geo-area-proof). @fig:geo-circumference compares the three surfaces of constant curvature.

::: figure fig:geo-circumference {fig=g3-geo-circumference width=0.75}
The ratio $C(r)/(2\pi r)$ of the length of a geodesic circle of radius $r$ to the length of a circle of the plane, on surfaces with the constant curvature $K = 1$, $0$ and $-1$. The ratios are $\sin r/r$, $1$ and $\sinh r/r$. The dashed curves are the first terms $1 - Kr^2/6$ of @eq:geo-circumference. The computer solved @eq:geo-jacobi by the Runge-Kutta method and checked the closed forms to $10^{-10}$.
:::

## Flat surfaces

A surface with $K = 0$ at all points is a **flat surface**. Chapter 7 proved that a surface that is locally isometric to the plane is flat. Now we prove the converse.

::: corollary cor:geo-flat (Flat surfaces are locally planes)
If $K = 0$ at all points of a surface $S$, then each point $\mathbf{p}$ has a neighbourhood $V$ that is isometric to an open disc of the plane.
:::

::: proof
Let $V$ be a normal neighbourhood of $\mathbf{p}$ of radius $\varepsilon$. With $K = 0$, @eq:geo-jacobi says $g_{\rho\rho} = 0$, so $g = a(\theta)\rho + b(\theta)$ for $0 < \rho < \varepsilon$. The two limits of @thm:geo-jacobi-polar give $b = 0$ and $a = 1$, so $G = \rho^2$. Let $\boldsymbol{\iota} \colon T_{\mathbf{p}}S \to \mathbb{R}^2$ be the linear isometry with $\boldsymbol{\iota}(\mathbf{e}_1) = (1, 0)$ and $\boldsymbol{\iota}(\mathbf{e}_2) = (0, 1)$, and let $\boldsymbol{\psi} = \boldsymbol{\iota} \circ \exp_{\mathbf{p}}^{-1} \colon V \to B_\varepsilon(\mathbf{0})$. It is a diffeomorphism, and it maps $\mathbf{x}(\rho, \theta)$ to $(\rho\cos\theta, \rho\sin\theta)$. On each set $\theta_0 < \theta < \theta_0 + 2\pi$, both $\mathbf{x}$ and the polar chart of the plane have $E = 1$, $F = 0$, $G = \rho^2$ (@ex:egr-polar), so $\boldsymbol{\psi}$ keeps the first fundamental form at each point of $V \setminus \{\mathbf{p}\}$ by @thm:ffm-isometry-criterion. At $\mathbf{p}$ its differential is $\boldsymbol{\iota}$, by @thm:geo-exp-diffeo, which keeps inner products. So $\boldsymbol{\psi}$ is an isometry.
:::

The cylinder and the cone without its vertex are flat, so each small piece of them can be laid on the plane without stretching. Chapter 12 proves Minding's theorem in the same way: two surfaces with the same constant curvature are locally isometric.

::: check chk:geo-polar-curvature
1. Check @eq:geo-jacobi for $g = \sin\rho$ on the unit sphere.
2. On a surface, the geodesic circle of radius $0.1$ about $\mathbf{p}$ has the length $0.6280$. Estimate $K(\mathbf{p})$.
3. A metric $d\rho^2 + G\,d\theta^2$ with $\sqrt{G} = \rho + \rho^2$ is given near $\rho = 0$. Why is it not the metric of geodesic polar coordinates of a smooth surface?
:::
