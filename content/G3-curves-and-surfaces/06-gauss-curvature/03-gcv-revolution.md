---
title: Surfaces of revolution
---

A surface of revolution has its curvatures constant along each parallel, so they are functions of one variable. With a profile parametrized by arc length the Gauss curvature has a short formula, and its integral over the surface can be computed in closed form.

## The Gauss curvature of a surface of revolution

::: proposition prop:gcv-revolution (Curvatures of a surface of revolution)
Let $(\varphi(v), \psi(v))$ be a profile curve with $\varphi > 0$ and $\varphi'^2 + \psi'^2 = 1$, and let $\mathbf{x}(u, v) = (\varphi(v)\cos u, \ \varphi(v)\sin u, \ \psi(v))$ with the chart normal. Then
$$ K = -\frac{\varphi''}{\varphi} , \qquad H = \frac{1}{2}\Big( \varphi''\psi' - \varphi'\psi'' - \frac{\psi'}{\varphi} \Big) . $$ {#eq:gcv-revolution}
:::

::: proof
By @ex:gmap-revolution, $E = \varphi^2$, $F = 0$, $G = 1$, $e = -\varphi\psi'$, $f = 0$ and $g = \varphi''\psi' - \varphi'\psi''$. By @eq:gcv-formulas,
$$ K = \frac{eg}{EG} = -\frac{\varphi''\psi'^2 - \varphi'\psi'\psi''}{\varphi} . $$
The derivative of $\varphi'^2 + \psi'^2 = 1$ gives $\varphi'\varphi'' + \psi'\psi'' = 0$, so $-\varphi'\psi'\psi'' = \varphi'^2\varphi''$. Then the numerator is $\varphi''(\psi'^2 + \varphi'^2) = \varphi''$. The formula for $H$ is $(eG + gE)/(2EG)$.
:::

The Gauss curvature depends only on $\varphi$, and $\varphi$ is the only function in the first fundamental form $E = \varphi^2$, $F = 0$, $G = 1$. Chapter 7 shows that this is no accident. Where the profile bends toward the axis, $\varphi'' < 0$ and $K > 0$; where it bends away from the axis, $K < 0$.

::: example ex:gcv-revolution-examples (Spheres, cylinders and cones)
1. The sphere of radius $r$ has the profile $\varphi(v) = r\cos(v/r)$, $\psi(v) = r\sin(v/r)$, with unit speed. Then $\varphi'' = -\varphi/r^2$ and $K = 1/r^2$.
2. The cylinder has $\varphi = r$, and the cone with the half angle $\alpha$ has $\varphi(v) = v\sin\alpha$, $\psi(v) = v\cos\alpha$. In both $\varphi'' = 0$, so $K = 0$.
:::

@fig:gcv-revolution-profiles shows a profile with a waist and a bulge, and the surface it sweeps out.

::: figure fig:gcv-revolution-profiles {fig=g3-gcv-revolution-profiles width=0.8}
Left: the profile $\varphi(s) = 1.2 + 0.5\sin s$, $-\pi \le s \le \pi$, by arc length, and the axis. Right: the surface of revolution, with $K = 0.5\sin s/(1.2 + 0.5\sin s)$. On the bulge ($0 < s < \pi$) the profile bends toward the axis and $K > 0$; on the waist ($-\pi < s < 0$) it bends away and $K < 0$.
:::

## Total curvature

::: definition def:gcv-total-curvature (Total curvature)
Let $R = \mathbf{x}(Q)$ be a region in a chart, as in @def:ffm-area. Its **total curvature** is
$$ \iint_R K \, dA = \iint_Q K\,\sqrt{EG - F^2} \, du \, dv . $$
For a region that is not inside one chart, and for a compact surface, we cut it into pieces that are, along curves, and add the integrals of the pieces.
:::

::: lean def:gcv-total-curvature
:::

The integrand is $K$ times the area element of @eq:ffm-area, so the total curvature does not depend on the chart or on the cut, as for the area. For the surface of @prop:gcv-revolution over $a \le v \le b$ the area element is $\varphi\,du\,dv$, and
$$ \iint K \, dA = \int_0^{2\pi} \!\! \int_a^b -\frac{\varphi''}{\varphi}\,\varphi \, dv \, du = -2\pi \big( \varphi'(b) - \varphi'(a) \big) . $$ {#eq:gcv-revolution-total}
For the unit sphere, $\varphi(v) = \cos v$ on $[-\pi/2, \pi/2]$, and the total curvature is $-2\pi(-1 - 1) = 4\pi$. The total curvature depends only on the slope of the profile at its two ends.

::: proposition prop:gcv-torus-total (The total curvature of the torus)
On the torus of @eq:gmap-torus, the outer half $\cos v > 0$ has the total curvature $4\pi$, the inner half $\cos v < 0$ has $-4\pi$, and the whole torus has $0$.
:::

::: proof
By @eq:gmap-torus, $\sqrt{EG - F^2} = R(A + R\cos v)$, and with @eq:gcv-torus, $K\sqrt{EG - F^2} = \cos v$. The chart covers the torus up to two circles, which have area $0$. The outer half gives $\int_0^{2\pi}\!\int_{-\pi/2}^{\pi/2} \cos v \, dv\,du = 2\pi \cdot 2 = 4\pi$, and the inner half gives $2\pi\int_{\pi/2}^{3\pi/2} \cos v\,dv = -4\pi$.
:::

@fig:gcv-torus shows the two halves and the density $\cos v$. The total curvature of the torus does not depend on $A$ or $R$, and that of the sphere does not depend on the radius. Chapter 10 proves that the total curvature of each compact surface is $2\pi$ times an integer that depends only on its topology: $2$ for the sphere and $0$ for the torus.

::: figure fig:gcv-torus {fig=g3-gcv-torus width=1.0}
Left: the torus with $A = 2$ and $R = 0.8$, with the outer half ($K > 0$) and the inner half ($K < 0$) in two colours. Right: $K$ as a function of $v$ (solid), and the density $\cos v$ of $K\,dA$ (shaded). The shaded areas above and below the axis are equal, so the total curvature is $0$.
:::

::: check chk:gcv-revolution
1. Use @eq:gcv-revolution-total to find the total curvature of the cap of the unit sphere above the latitude $v_0$, and compare it with its area in @ex:ffm-cap.
2. Where is $K$ largest on the surface of @fig:gcv-revolution-profiles, and what is its value there?
:::
