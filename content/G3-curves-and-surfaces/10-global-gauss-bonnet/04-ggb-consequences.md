---
title: First consequences
---

Two people triangulate the same torus. One uses a grid with $40$ triangles, and the other uses a cut with $14$ triangles and seven vertices. Must they get the same $V - E + F$? The refinement moves of @sec:ggb-euler-characteristic do not answer this. The Gauss-Bonnet theorem does, in one line: both counts equal $\frac{1}{2\pi}\iint K\,dA$, and the torus does not know which triangulation we chose.

## The Euler characteristic of a region

::: theorem thm:ggb-chi-invariant (The Euler characteristic does not depend on the triangulation)
Let $R$ be a regular region of an oriented surface. Then all triangulations of $R$ have the same Euler characteristic. If $\varphi$ is a diffeomorphism from an open set that contains $R$ onto an open set of an oriented surface, then $\varphi(R)$ is a regular region with the same Euler characteristic.
:::

::: proof
By @thm:ggb-gauss-bonnet-region, $2\pi\chi(\mathcal{T})$ equals the left side of @eq:ggb-gauss-bonnet-region, which depends on $R$ and on the orientation of $S$, but not on $\mathcal{T}$. So $\chi(\mathcal{T})$ is the same for all $\mathcal{T}$.

For the second claim, let $\mathcal{T}$ be a triangulation of $R$. A triangle $T$ of $\mathcal{T}$ is $\mathbf{x}(D)$ for a positive chart $\mathbf{x}$ and a region $D$ of the plane as in @def:lgb-simple-region. Then $\varphi \circ \mathbf{x}$ is a chart of the image surface, and if it is not positive, it becomes positive when we exchange $u$ and $v$ and reflect $D$ in the diagonal. The image of the boundary of $T$ is a closed curve whose sides are of class $C^2$ with nonzero velocity, since $d\varphi$ is one to one, so after a change to arc length it is a curvilinear polygon. It has no cusps, since $d\varphi$ maps two opposite vectors to opposite vectors and two vectors that are not opposite to vectors that are not opposite. So $\varphi(T)$ is a triangle. The map $\varphi$ is one to one, so it keeps the conditions of @def:ggb-triangulation, and $\varphi(\mathcal{T})$ is a triangulation of $\varphi(R)$ with the same $V$, $E$ and $F$. In the same way $\varphi$ maps the boundary curves of $R$ to curvilinear polygons, so $\varphi(R)$ is a regular region.
:::

So we may write $\chi(R)$, the Euler characteristic of the regular region $R$, and $\chi(S)$ for a compact surface. Every surface has a triangulation (@thm:ggb-triangulations-exist), so $\chi(S)$ is always defined. The global Gauss-Bonnet theorem now reads
$$ \iint_S K\,dA = 2\pi\chi(S) . $$
The same number $\chi(S)$ is defined, and does not change, under homeomorphisms that are only continuous. Its proof needs the homology of Volume G5, and we do not give it here.

The first values are these. A simple region has $\chi = 1$, by the remark after @thm:ggb-gauss-bonnet-region. A band between two latitudes has $\chi = 0$ (@ex:ggb-region-worked). The sphere has $\chi(S^2) = 2$, by the tetrahedron. A surface diffeomorphic to the sphere, such as any ellipsoid, has $\chi = 2$ by the second claim of the theorem. The torus of revolution has $\chi = 0$, by the grid.

## Surfaces of the type of the sphere and of the torus

::: proposition prop:ggb-torus-total (Total curvature of a torus)
Let $S$ be a compact oriented surface. If $S$ is diffeomorphic to the unit sphere, then $\iint_S K\,dA = 4\pi$. If $S$ is diffeomorphic to the torus of revolution, then $\iint_S K\,dA = 0$, and $S$ has points where $K > 0$ and points where $K < 0$.
:::

::: proof
By @thm:ggb-chi-invariant, $\chi(S) = 2$ in the first case and $\chi(S) = 0$ in the second, and @thm:ggb-gauss-bonnet gives the totals $4\pi$ and $0$. In the second case $S$ has a point where $K > 0$, by @thm:gcv-compact-elliptic. Since $K$ is continuous, $K > 0$ on a neighbourhood of this point. If $K \ge 0$ held everywhere, the total would be positive, not $0$. So $K < 0$ somewhere.
:::

Bend a torus of revolution into a lumpy doughnut, with bumps and dents. The bumps add positive curvature and the dents negative curvature, but the total stays $0$. The torus of revolution itself has $K > 0$ on its outer half and $K < 0$ on its inner half, with totals $4\pi$ and $-4\pi$.

The same argument proves more. On a compact surface $K$ cannot be $\le 0$ everywhere (@thm:gcv-compact-elliptic), so if $\chi(S) \le 0$ then the total curvature $2\pi\chi(S) \le 0$ forces points with $K < 0$. And if $K > 0$ everywhere, then $2\pi\chi(S) > 0$, so $\chi(S) \ge 1$. In @sec:ggb-genus we see that $\chi(S)$ is even and at most $2$, so then $\chi(S) = 2$.

## Regions with geodesic boundaries

The theorem for a region gives facts about closed geodesics. A closed geodesic is a smooth closed curve $\boldsymbol{\gamma}$ with $\kappa_g = 0$, so it adds nothing to @eq:ggb-gauss-bonnet-region.

::: example ex:ggb-geodesic-regions (Regions bounded by geodesics)
1. A simple region bounded by a closed geodesic with no vertices has $\iint_R K\,dA = 2\pi$. On the unit sphere this is the hemisphere bounded by a great circle.
2. A band bounded by two closed geodesics with no vertices has $\chi = 0$, so $\iint_R K\,dA = 0$. On the cylinder $x^2 + y^2 = 1$ the band between two horizontal circles is such a band, with $K = 0$. On a surface with $K < 0$ everywhere there is no such band.
3. A simple region bounded by a geodesic polygon with $k$ vertices has $\iint_R K\,dA = 2\pi - \sum \theta_l$. For $k = 2$ the polygon is a digon, and on a surface with $K \le 0$ this is impossible, since $\theta_1 + \theta_2 < 2\pi$. This is @prop:lgb-no-digon of the last chapter.
:::

::: pitfall pit:ggb-region-not-simple
A regular region with one boundary curve need not be a simple region, and then item 1 of @ex:ggb-geodesic-regions fails. Let $D$ be a small simple region of the torus of revolution with a smooth boundary, and let $R$ be the rest of the torus together with the boundary of $D$. Then $R$ has one boundary curve, the boundary of $D$ run in the opposite direction. Add @eq:ggb-gauss-bonnet-region for $R$ and for $D$: the integrals of $\kappa_g$ cancel, and the integrals of $K$ add up to $0$. So $2\pi\chi(R) + 2\pi = 0$, and $\chi(R) = -1$. The left side of @eq:ggb-gauss-bonnet-region for $R$ is $-2\pi$, not $2\pi$. Always use the general rule with $\chi(R)$.
:::

In @sec:ggb-genus these facts, with the classification of surfaces, show that two closed geodesics on a compact surface with $K > 0$ always meet.

::: example ex:ggb-annulus-disc (A disc and an annulus in the plane)
The plane has $K = 0$. A disc $x^2 + y^2 \le r^2$ has a boundary with $\kappa_g = 1/r$ and the length $2\pi r$, so the left side of @eq:ggb-gauss-bonnet-region is $2\pi$ and $\chi = 1$. The annulus $r_1^2 \le x^2 + y^2 \le r_2^2$ has the outer circle run counterclockwise with $\kappa_g = 1/r_2$, and the inner circle run clockwise with $\kappa_g = -1/r_1$. The left side is $2\pi - 2\pi = 0$, so $\chi = 0$. A disc with $k$ holes has $\chi = 1 - k$, by the same count.
:::

::: check chk:ggb-consequences
1. A compact surface $S$ has $\iint_S K\,dA = 4\pi$. What is $\chi(S)$?
2. A regular region of the unit sphere has $\chi = 0$ and two boundary curves with no vertices, and $\int \kappa_g\,ds = -\pi$ along the two curves together. Find its area.
3. Why does the argument for $\chi(S) \le 0$ not show that $K < 0$ somewhere when $\chi(S) = 2$?
:::
