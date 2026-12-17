---
title: What the theorem forbids and what it allows
---

A local isometry keeps $K$. So two surfaces with different curvatures at corresponding points cannot be bent into each other, and a flat sheet can only take shapes with $K = 0$. This section draws these consequences for maps, for paper and for pizza. It also shows that the converse fails: equal curvatures do not make two surfaces isometric.

## No map keeps lengths

::: proposition prop:egr-no-map (No map of the Earth keeps lengths)
No open set of a sphere is locally isometric to an open set of the plane. So for each map $\boldsymbol{\varphi}$ of an open set of the sphere into the plane there is a point at which $\boldsymbol{\varphi}$ changes the length of some tangent vector.
:::

::: proof
The sphere of radius $r$ has $K = 1/r^2$ at all points, and the plane has $K = 0$. A local isometry would keep $K$ by @thm:egr-theorema-egregium. If $\boldsymbol{\varphi}$ kept the length of each tangent vector at each point, it would be a local isometry by the polarization identity.
:::

In the words of @prop:ffm-tissot, a map of the sphere cannot have $\sigma_1 = \sigma_2 = 1$ at all points of an open set. It can have $\sigma_1 = \sigma_2$, and then it is conformal, or $\sigma_1\sigma_2 = 1$, and then it keeps areas. It can also keep the lengths along one family of curves. @fig:egr-maps shows three maps of a polar cap, one of each kind. A globe maker must cut the sphere into gores before the paper fits, as when we peel an orange (@fig:egr-orange).

::: figure fig:egr-maps {fig=g3-egr-maps width=1.0}
Three maps of the cap of the unit sphere above the latitude $15^\circ$, centred at the north pole. Each map takes small circles of equal size on the sphere (drawn at five latitudes) to the ellipses shown. Left: the stereographic projection keeps angles, and its circles grow toward the edge. Middle: Lambert's projection keeps areas, and its ellipses have the same area. Right: the azimuthal equidistant map keeps lengths along meridians, and its ellipses stretch along the parallels.
:::

::: figure fig:egr-orange {fig=g3-egr-orange width=1.0}
Left: a sphere cut along eight meridians into gores that meet at the equator. Right: the gores laid flat so that lengths along the central meridian of each gore and along each parallel are kept. They touch only on the equator, and the gaps between them grow toward the poles. A peel without gaps would be a flat map that keeps lengths.
:::

## Bending a flat sheet

A surface that is locally isometric to the plane has $K = 0$ at all points. So at each point one principal curvature is zero. Cylinders, cones and the tangent surfaces of curves have this property, and the converse holds too: Chapter 8 proves that each surface with $K = 0$ is locally isometric to the plane.

::: example ex:egr-pizza (Holding a slice of pizza)
A slice of pizza is flat, and it stays almost unstretched when we lift it. So it can only take shapes with $K = 0$. Held at the crust, it bends down along its length and the tip droops. Now curve the crust a little, so that the slice bends across its width with a principal curvature $k_1 \ne 0$. Since $k_1k_2 = K = 0$, the other principal curvature $k_2$ is zero, and the slice cannot bend along its length. @fig:egr-pizza shows the two shapes.
:::

::: figure fig:egr-pizza {fig=g3-egr-pizza width=1.0}
Two isometric bendings of a flat slice, a sector of angle $40^\circ$ held at its crust. Left: the slice bends along its length and the tip droops. Right: the slice bends across its width, and $K = 0$ forces it to stay straight along its length.
:::

## Mean curvature is not intrinsic

The plane and the cylinder of radius $r$ are locally isometric (@sec:ffm-isometries). The plane has $H = 0$, and the cylinder has $H = -1/(2r)$ with the outward normal. So $\lvert H \rvert$ changes under a local isometry, and $H$ is not a function of $E$, $F$, $G$ and their derivatives. The same holds for $k_1$ and $k_2$. Of the two invariants of the shape operator, only the determinant is intrinsic.

## Same curvature, no isometry

The converse of @thm:egr-theorema-egregium fails. A map that keeps $K$ need not keep lengths, and two surfaces can have the same curvature at corresponding points without being isometric.

::: proposition prop:egr-same-k-not-isometric (Same curvature without isometry)
Let $S_1$ be the surface $z = \log r$ with the chart $\mathbf{x}(u, v) = (u\cos v, u\sin v, \log u)$, and let $S_2$ be the helicoid with the chart $\mathbf{y}(u, v) = (u\cos v, u\sin v, v)$, both for $u > 0$. Then $K(\mathbf{x}(u, v)) = K(\mathbf{y}(u, v)) = -1/(1 + u^2)^2$. But no open set of $S_1$ is locally isometric to an open set of $S_2$.
:::

::: proof
For $\mathbf{x}$, $\mathbf{x}_u = (\cos v, \sin v, 1/u)$ and $\mathbf{x}_v = (-u\sin v, u\cos v, 0)$, so $E_1 = 1 + 1/u^2$, $F_1 = 0$, $G_1 = u^2$. For $\mathbf{y}$, $\mathbf{y}_u = (\cos v, \sin v, 0)$ and $\mathbf{y}_v = (-u\sin v, u\cos v, 1)$, so $E_2 = 1$, $F_2 = 0$, $G_2 = 1 + u^2$. In both charts $\sqrt{EG} = \sqrt{1 + u^2}$, $G_u = 2u$ and $E_v = 0$. So @eq:egr-orthogonal gives in both cases
$$ K = -\frac{1}{2\sqrt{1 + u^2}} \left( \frac{2u}{\sqrt{1 + u^2}} \right)_u = -\frac{1}{2\sqrt{1 + u^2}} \cdot \frac{2}{(1 + u^2)^{3/2}} = -\frac{1}{(1 + u^2)^2} . $$
Now suppose that $\boldsymbol{\varphi}$ is a local isometry of an open set $V \subseteq S_1$ into $S_2$. Near a point of $V$ we can write $\boldsymbol{\varphi}(\mathbf{x}(u, v)) = \mathbf{y}(a(u, v), b(u, v))$ with smooth functions $a > 0$ and $b$. By @eq:egr-keeps-k, $(1 + a^2)^{-2} = (1 + u^2)^{-2}$, so $a(u, v) = u$. Then the chain rule gives $d\boldsymbol{\varphi}(\mathbf{x}_u) = \mathbf{y}_u + b_u\,\mathbf{y}_v$ and $d\boldsymbol{\varphi}(\mathbf{x}_v) = b_v\,\mathbf{y}_v$. Since $\boldsymbol{\varphi}$ keeps inner products,
$$ 0 = F_1 = \langle \mathbf{y}_u + b_u\mathbf{y}_v, \ b_v\mathbf{y}_v \rangle = b_u b_v G_2 . $$
Here $b_v \ne 0$, since $d\boldsymbol{\varphi}(\mathbf{x}_v) \ne \mathbf{0}$, so $b_u = 0$. Then $\lvert d\boldsymbol{\varphi}(\mathbf{x}_u) \rvert^2 = E_2 = 1$, but $\lvert \mathbf{x}_u \rvert^2 = E_1 = 1 + 1/u^2$. This is a contradiction.
:::

The proof uses the level curves of $K$. On both surfaces they are the curves $u = c$, and a local isometry must map them to each other. The curves orthogonal to them must go to curves orthogonal to them, and these have different lengths on the two surfaces. @fig:egr-same-k shows the two surfaces.

::: figure fig:egr-same-k {fig=g3-egr-same-k width=1.0}
The surface $z = \log r$ (left) and the helicoid (right) for $0.3 \le u \le 2$, coloured by $K = -1/(1 + u^2)^2$. The colours agree along the circles $u = c$. The curve $v = 0$ from $u = 0.3$ to $u = 2$ has the length $1.7$ on the helicoid and about $2.63$ on the left surface.
:::

::: check chk:egr-consequences
1. Can a piece of a torus be bent onto a piece of a cylinder without stretching? Use @eq:gcv-torus.
2. A surface has $K = 0$ and $H \ne 0$ at a point. What are its principal curvatures there?
:::
