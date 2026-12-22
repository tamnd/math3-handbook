---
title: How fast do geodesics spread?
---

Two geodesics of unit speed start at a point $p$ and make the angle $\varepsilon$. How far apart are they after the length $r$?

On the unit sphere they are $\cos r \, p + \sin r \, v$ and $\cos r \, p + \sin r \, v'$, where $v, v'$ are unit vectors with the angle $\varepsilon$ (@prop:rgeo-model-geodesics). In $\mathbb{R}^3$ the distance of the two points is $\sin r \, |v - v'| = 2 \sin r \sin\frac{\varepsilon}{2}$. A chord of this length belongs to an arc of length $d$ with $\sin \frac{d}{2} = \sin r \sin \frac{\varepsilon}{2}$. In the plane $\frac{d}{2} = r \sin\frac{\varepsilon}{2}$. In $\mathbb{H}^2$ the same computation in $\mathbb{R}^{2,1}$ gives $\sinh\frac{d}{2} = \sinh r \sin\frac{\varepsilon}{2}$. For fixed $r$ and $\varepsilon \to 0$ the three distances are
$$ \varepsilon \sin r , \qquad \varepsilon \, r , \qquad \varepsilon \sinh r , $$ {#eq:jac-three}
up to an error of order $\varepsilon^3$. In each case the arc of the circle of radius $r$ between the two points has exactly this length, by the metric $dr^2 + \mathrm{sn}_k(r)^2 d\theta^2$ of @eq:rmet-sn.

::: figure fig:jac-opening {fig=g8-jac-opening width=1.0}
The sector between two geodesics with the angle $\varepsilon = \frac{1}{2}$. (a) On the unit sphere the sector closes at the opposite point. (b) The sectors of the three model planes, drawn straight along their middle line. The height at $r$ is the length $\frac{1}{2} \sin r$, $\frac{1}{2} r$ or $\frac{1}{2} \sinh r$ of the arc.
:::

The three functions $f(r) = \sin r, r, \sinh r$ solve one equation:
$$ f'' + K f = 0 , \qquad f(0) = 0 , \quad f'(0) = 1 , $$ {#eq:jac-surface}
with the curvature $K = 1, 0, -1$. By @thm:geo-jacobi-polar this holds on each surface, with $K$ at the point at distance $r$. The equation says that positive curvature bends the geodesics towards each other, and negative curvature bends them apart.

In dimension $n \ge 3$ the distance between nearby geodesics is a vector, because the second geodesic can lie in different directions from the first. We need an equation for a vector field along a geodesic. The number $K$ becomes a linear map, made from $R$.

The equation has a second use. The functions in @eq:jac-three say how much the map $\exp_p$ stretches a vector that is orthogonal to the ray. So its solutions describe the derivative of $\exp_p$, and with it the metric in normal coordinates.

::: check chk:jac-opening
1. Two geodesics on the unit sphere make an angle of $1^\circ$. How far apart are they at most, up to terms of order $\varepsilon^3$, and after what length?
2. In $\mathbb{H}^2$ the sector with $\varepsilon = \frac{1}{100}$ has an arc of length $1$ at some $r$. Compute $r$.
3. Which $f$ solves @eq:jac-surface on a sphere of radius $a$?
:::
