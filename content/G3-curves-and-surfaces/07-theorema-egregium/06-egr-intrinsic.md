---
title: Intrinsic and extrinsic
---

The Theorema Egregium sorts the quantities of a surface into two kinds. Some can be measured by an inhabitant of the surface, who knows lengths of curves on it and nothing about the space around it. Others need the space. This section makes the sorting exact, applies it to the quantities of Chapters 3 to 6, and then drops the space altogether: a surface can be given by its first fundamental form only.

## The two kinds

::: definition def:egr-intrinsic (Intrinsic property)
Let a quantity be given for each regular surface, as a function on the surface or as a number for each region. It is an **intrinsic property** when each local isometry keeps it. That is, if $\boldsymbol{\varphi} \colon V \to \bar S$ is a local isometry, the quantity of $\bar S$ at $\boldsymbol{\varphi}(\mathbf{p})$ equals the quantity of $S$ at $\mathbf{p}$. A quantity that is not intrinsic is [extrinsic]{.idx}.
:::

::: lean def:egr-intrinsic
:::

By @thm:ffm-isometry-criterion a local isometry is a map that keeps $E$, $F$, $G$ in corresponding charts. So a quantity is intrinsic when there is a rule that computes it in each chart from $E$, $F$, $G$ and their derivatives, and the rule is the same for all surfaces. Lengths of curves, angles between curves and areas of regions are intrinsic by Chapter 4. The Christoffel symbols of a chart are intrinsic by @prop:egr-christoffel-formulas, and the Gauss curvature by @thm:egr-theorema-egregium. To show that a quantity is extrinsic, one pair of locally isometric surfaces on which it differs is enough. The plane and the cylinder are such a pair for the normal $\mathbf{N}$, the principal curvatures and the mean curvature.

::: example ex:egr-sorting (The quantities of Chapters 3 to 6)
The table sorts the quantities of the earlier chapters, and @fig:egr-intrinsic shows how they depend on each other. Each entry of the right column fails on the plane and the cylinder, or on the catenoid and the helicoid of @fig:egr-helicoid-catenoid. There the asymptotic curves of one surface go to the lines of curvature of the other.

| Intrinsic | Extrinsic |
| --- | --- |
| length of a curve, distance along the surface | the unit normal $\mathbf{N}$ and the Gauss map |
| angle between two curves | the second fundamental form $e$, $f$, $g$ |
| area of a region | the principal curvatures $k_1$, $k_2$ and directions |
| $E$, $F$, $G$ in corresponding charts | the mean curvature $H$ |
| the Christoffel symbols $\Gamma^k_{ij}$ | the normal curvature of a curve |
| the Gauss curvature $K$ and $\iint K\,dA$ | lines of curvature and asymptotic curves |
| isothermal and orthogonal coordinates | umbilics, and the type of a point when $K = 0$ |

The type of a point when $K \ne 0$ is intrinsic, since it is the sign of $K$. When $K = 0$, the plane has planar points and the cylinder has parabolic points, so that part is extrinsic.
:::

::: figure fig:egr-intrinsic {fig=g3-egr-intrinsic width=1.0}
The quantities of a surface and the data they come from. The intrinsic ones (left) come from $E$, $F$, $G$; the arrows show the formulas that compute them. The extrinsic ones (right) need $e$, $f$, $g$ as well. The Gauss curvature has two arrows: one from the shape operator, as in Chapter 6, and one from the Christoffel symbols, the Gauss equation of this chapter.
:::

## Surfaces given by a metric

The intrinsic quantities need only $E$, $F$, $G$. So we can define them for three functions that come from no map into space.

::: definition def:egr-abstract-metric (Abstract surface)
An **abstract surface** given by a metric is an open set $U \subseteq \mathbb{R}^2$ with three smooth functions $E$, $F$, $G$ on $U$ such that $E > 0$ and $EG - F^2 > 0$. We write the metric as $ds^2 = E\,du^2 + 2F\,du\,dv + G\,dv^2$. The length of a curve $\mathbf{c}(t) = (u(t), v(t))$, the angle between two curves and the area of a region are given by the formulas of Chapter 4. The Christoffel symbols are given by @eq:egr-christoffel-systems, and the Gauss curvature by @eq:egr-brioschi.
:::

::: lean def:egr-abstract-metric
:::

A regular surface with a chart $\mathbf{x} \colon U \to S$ gives an abstract surface on $U$, and the two have the same intrinsic quantities. An abstract surface need not come from a surface in space. When it does, the chart $\mathbf{x}$ with $\mathbf{x}_u \cdot \mathbf{x}_u = E$, $\mathbf{x}_u \cdot \mathbf{x}_v = F$, $\mathbf{x}_v \cdot \mathbf{x}_v = G$ is an isometric map of the metric into $\mathbb{R}^3$. Bonnet's theorem says when such a map exists with a given second form as well. Here are three abstract surfaces that the rest of the book uses.

::: example ex:egr-half-plane (The half-plane with ds² = (du² + dv²)/v²)
Let $U = \{ (u, v) : v > 0 \}$ with $E = G = 1/v^2$ and $F = 0$. The coordinates are isothermal with $\lambda = v^{-2}$, so $\log\lambda = -2\log v$ and $\Delta(\log\lambda) = 2/v^2$. By @eq:egr-isothermal,
$$ K = -\frac{2/v^2}{2/v^2} = -1 $$
at all points. Chapter 12 calls this abstract surface the hyperbolic plane, and Hilbert's theorem there shows that no regular surface in space is isometric to all of it.
:::

::: example ex:egr-flat-torus (The flat torus)
Take $U = \mathbb{R}^2$ with $E = G = 1$ and $F = 0$, and agree that two points whose coordinates differ by a vector with integer coordinates are the same point. The metric does not change under these shifts, so lengths, angles, areas and $K$ make sense on the quotient, the unit square with opposite sides glued. Since $E$, $F$, $G$ are constant, all Christoffel symbols are $0$ and $K = 0$. The quotient is compact. By @cor:gcv-no-compact-nonpositive, no compact regular surface has $K \le 0$ at all points. So no regular surface in space is isometric to the flat torus, although the metric is as plain as a metric can be. The torus of revolution of @eq:gmap-torus is the same space with another metric, with $K > 0$ outside and $K < 0$ inside.
:::

::: example ex:egr-cone-metric (A metric that is flat in two ways)
The metric $ds^2 = du^2 + u^2\,dv^2$ on $u > 0$ has $K = 0$ by @eq:egr-orthogonal, since $E_v = 0$ and $G_u/\sqrt{EG} = 2u/u = 2$ is constant. It is the metric of the plane in polar coordinates. With $v$ in an interval of length $2\pi\sin\alpha$, the same formula describes a cone of half angle $\alpha$ cut open along a line from its vertex and unrolled. The cone and the plane are locally isometric, as @fig:egr-opening shows. Around the vertex they differ: a small circle around the vertex of the cone has the length $2\pi\sin\alpha \cdot u$, not $2\pi u$. Chapter 9 measures this defect with the Gauss-Bonnet theorem.
:::

The intrinsic point of view gives a way to compute on a surface that does not use space at all, and it is the one that Chapter 8 takes for geodesics. Gauss took it in 1827, and Riemann carried it to any number of dimensions in 1854. In G8 a Riemannian manifold is a space glued from abstract surfaces like these, or their analogues in higher dimensions, with isometric changes of coordinates.

::: check chk:egr-intrinsic
1. Is the length of the boundary of a region intrinsic? Is the total curvature $\iint_R K\,dA$ of a region $R$?
2. Find $K$ for the metric $ds^2 = du^2 + \cosh^2 u\,dv^2$, and for $ds^2 = du^2 + \sin^2 u\,dv^2$ with $0 < u < \pi$.
:::
