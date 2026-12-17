---
title: The global Gauss-Bonnet theorem
---

Cut the unit sphere into the four triangles of the tetrahedron. Each triangle $T$ has geodesic sides, and by @thm:lgb-gauss-bonnet its three exterior angles $\theta_1, \theta_2, \theta_3$ satisfy $\iint_T K\,dA + \theta_1 + \theta_2 + \theta_3 = 2\pi$. At each vertex three triangles meet, and each of them has the interior angle $\frac{2\pi}{3}$ there, so each exterior angle is $\frac{\pi}{3}$. So each triangle has $\iint_T K\,dA = 2\pi - \pi = \pi$, and the four triangles together have $4\pi$, the area of the sphere. The angles at the vertices did all the work: around each vertex they add up to $2\pi$. The proof of the global theorem is this count, done for any triangulation. @fig:ggb-proof shows the two facts that make it work.

::: figure fig:ggb-proof {fig=g3-ggb-proof width=1.0}
Five triangles of a triangulation around an inner vertex $\mathbf{v}$, drawn flat. The triangles $T_1$ and $T_2$ have the common edge from $\mathbf{v}$ to $\mathbf{p}_1$. Each of them carries its positively oriented boundary, with the triangle on its left. Along the common edge the two arrows point in opposite directions, so the integrals of $\kappa_g$ along it cancel. The arcs at $\mathbf{v}$ mark the interior angles of the five triangles, which fill the full turn $2\pi$.
:::

## The theorem for a region

Let $R$ be a regular region of the oriented surface $S$, with the positively oriented boundary curves $C_1, \dots, C_n$. We write $\int_{C_i} \kappa_g\,ds$ for the sum of the integrals of the geodesic curvature over the sides of $C_i$, and $\theta_1, \dots, \theta_m$ for the exterior angles at all the vertices of all the curves $C_i$.

::: theorem thm:ggb-gauss-bonnet-region (The Gauss-Bonnet theorem for a region)
Let $R$ be a regular region of an oriented surface $S$, with the positively oriented boundary curves $C_1, \dots, C_n$ and the exterior angles $\theta_1, \dots, \theta_m$ at their vertices. Let $\mathcal{T}$ be a triangulation of $R$. Then
$$ \sum_{i=1}^{n} \int_{C_i} \kappa_g\,ds + \iint_R K\,dA + \sum_{l=1}^{m} \theta_l = 2\pi\chi(\mathcal{T}) . $$ {#eq:ggb-gauss-bonnet-region}
:::

::: proof
Let $T_1, \dots, T_F$ be the triangles. Each $T_j$ is a simple region, with three exterior angles $\theta_{j1}, \theta_{j2}, \theta_{j3}$. By @thm:lgb-gauss-bonnet,
$$ \int_{\partial T_j} \kappa_g\,ds + \iint_{T_j} K\,dA + \sum_{k=1}^{3} \theta_{jk} = 2\pi , $$
where $\partial T_j$ is the positively oriented boundary of $T_j$. We add these $F$ equations and look at the three sums on the left one at a time.

The integrals of $K$. Two triangles meet at most in an edge, and an edge has area $0$. So $\sum_j \iint_{T_j} K\,dA = \iint_R K\,dA$.

The integrals of $\kappa_g$. Let $e$ be an edge that does not lie on the boundary of $R$. By condition 3 of @def:ggb-triangulation it is an edge of exactly two triangles, and they run through it in opposite directions (@sec:ggb-triangulations). If $\boldsymbol{\alpha}(s)$ runs through $e$ with arc length $s \in [0, \ell]$, then $\tilde{\boldsymbol{\alpha}}(s) = \boldsymbol{\alpha}(\ell - s)$ runs back, with $\tilde{\boldsymbol{\alpha}}' = -\boldsymbol{\alpha}'$ and $\tilde{\boldsymbol{\alpha}}'' = \boldsymbol{\alpha}''$. By @eq:lgb-algebraic the geodesic curvature $\boldsymbol{\alpha}'' \cdot (\mathbf{N} \times \boldsymbol{\alpha}')$ changes its sign. So the two integrals along $e$ cancel. An edge on the boundary of $R$ is an edge of exactly one triangle. This triangle lies in $R$ and on the left of its boundary, so it runs through the edge in the direction of the positively oriented boundary of $R$. These edges make up the curves $C_i$, so the sum of all the integrals of $\kappa_g$ is $\sum_i \int_{C_i} \kappa_g\,ds$.

The angles. Let $\iota_{jk} = \pi - \theta_{jk}$ be the interior angles of the triangles, and sort them by their vertices. Call a vertex inside $R$ an inner vertex, and a vertex on a curve $C_i$ a boundary vertex. Let $V_i$ and $V_b$ be their numbers. At an inner vertex $\mathbf{p}$ the triangles with the vertex $\mathbf{p}$ cover a neighbourhood of $\mathbf{p}$, and their edges leave $\mathbf{p}$ in different directions of $T_{\mathbf{p}}S$, so their interior angles at $\mathbf{p}$ add up to $2\pi$. At a boundary vertex the triangles fill the angle between the two boundary edges on the side of $R$. This angle is $\pi - \theta$, where $\theta$ is the exterior angle of the boundary curve there, and $\theta = 0$ if the point is not a vertex of the boundary curve. A vertex of a curve $C_i$ is always a vertex of $\mathcal{T}$, since a side of a triangle is of class $C^2$ and cannot pass through a corner. So
$$ \sum_{j, k} \iota_{jk} = 2\pi V_i + \pi V_b - \sum_{l=1}^{m} \theta_l , \qquad \sum_{j, k} \theta_{jk} = 3\pi F - 2\pi V_i - \pi V_b + \sum_{l=1}^{m} \theta_l . $$
Now count the pairs of a triangle and one of its edges. There are $3F$ of them, and by condition 3 also $2E_i + E_b$, where $E_i$ and $E_b$ are the numbers of inner edges and of boundary edges. On each closed curve $C_i$ the vertices and the edges alternate, so $E_b = V_b$. Hence
$$ 3\pi F = 2\pi E_i + \pi E_b = 2\pi E - \pi E_b = 2\pi E - \pi V_b , $$
and
$$ \sum_{j, k} \theta_{jk} = 2\pi E - 2\pi V_b - 2\pi V_i + \sum_{l=1}^{m} \theta_l = 2\pi E - 2\pi V + \sum_{l=1}^{m} \theta_l . $$

The sum of the $F$ equations is therefore
$$ \sum_{i=1}^{n} \int_{C_i} \kappa_g\,ds + \iint_R K\,dA + 2\pi E - 2\pi V + \sum_{l=1}^{m} \theta_l = 2\pi F , $$
which is @eq:ggb-gauss-bonnet-region.
:::

The left side of @eq:ggb-gauss-bonnet-region does not mention $\mathcal{T}$. @sec:ggb-consequences uses this remark again and again. If $R$ is a simple region, the left side is $2\pi$ by the local theorem, so every triangulation of a simple region has $\chi = 1$.

## The theorem for a compact surface

A compact surface $S$ is a regular region of itself with no boundary curves. Then the first and the last sums in @eq:ggb-gauss-bonnet-region are empty.

::: theorem thm:ggb-gauss-bonnet (The global Gauss-Bonnet theorem)
Let $S$ be a compact oriented surface, and let $\mathcal{T}$ be a triangulation of $S$. Then
$$ \iint_S K\,dA = 2\pi\chi(\mathcal{T}) . $$ {#eq:ggb-gauss-bonnet}
:::

::: proof
This is @thm:ggb-gauss-bonnet-region for $R = S$, which has $n = 0$ boundary curves and $m = 0$ vertices on them.
:::

The statement @eq:ggb-gauss-bonnet is the **global Gauss-Bonnet theorem**. Its left side is the total curvature of @def:gcv-total-curvature, a number computed from the shape of $S$. Its right side is $2\pi$ times an integer that we found by counting. If we bend $S$, the curvature moves from place to place, but its total stays the same.

::: example ex:ggb-ellipsoid (The ellipsoid)
Let $S$ be the ellipsoid $x^2/a^2 + y^2/b^2 + z^2/c^2 = 1$. The radial projection $\mathbf{p} \mapsto \mathbf{p}/\lVert \mathbf{p} \rVert$ maps $S$ onto the unit sphere, and its inverse maps the four triangles of the tetrahedron on $S^2$ to four triangles on $S$ that form a triangulation with $\chi = 2$. So $\iint_S K\,dA = 4\pi$ for all $a, b, c > 0$. A long thin ellipsoid has a large $K$ near its two ends and a small $K$ along its middle, and the two parts always add up to $4\pi$.
:::

::: example ex:ggb-torus-check (The torus)
For the torus of revolution the grid of @sec:ggb-triangulations has $\chi = 0$, so $\iint K\,dA = 0$. This is @prop:gcv-torus-total, which Chapter 6 found from the integral $\int_0^{2\pi} \cos v\,dv = 0$. The outer half of the torus, with $K > 0$, and the inner half, with $K < 0$, have total curvatures $4\pi$ and $-4\pi$.
:::

::: example ex:ggb-region-worked (A worked example: a band and a cap)
Let $S^2$ be the unit sphere with the outward normal, and in latitude $v$ let $R$ be the band $v_1 \le v \le v_2$, with $-\frac{\pi}{2} < v_1 < v_2 < \frac{\pi}{2}$. Its boundary curves have no vertices. The band lies north of the lower latitude, so the lower latitude runs to the east (@sec:ggb-triangulations), and by @ex:lgb-latitude it has $\kappa_g = \tan v_1$ and the length $2\pi\cos v_1$. The upper latitude runs to the west, which changes the sign: $\kappa_g = -\tan v_2$, with the length $2\pi\cos v_2$. The area of the band is $2\pi(\sin v_2 - \sin v_1)$. The left side of @eq:ggb-gauss-bonnet-region is
$$ 2\pi\sin v_1 - 2\pi\sin v_2 + 2\pi(\sin v_2 - \sin v_1) = 0 , $$
so each triangulation of the band has $\chi = 0$, as in item 4 of @ex:ggb-chi-values. The cap $v \ge v_1$ is a simple region, and its left side is $2\pi\sin v_1 + 2\pi(1 - \sin v_1) = 2\pi$, so $\chi = 1$. The sphere is the cap $v \ge v_1$ together with the cap $v \le v_1$, and their two boundaries are the same latitude, run in opposite directions. The terms with $\kappa_g$ cancel, and $1 + 1 = 2$.
:::

::: pitfall pit:ggb-orientation-boundary
The sign of each integral of $\kappa_g$ depends on the direction in which the boundary curve runs, and a region with two boundary curves runs them in opposite senses, seen from the outside. If we run both latitudes of the band to the east, the left side becomes $4\pi\sin v_2$, which for most $v_2$ is not a multiple of $2\pi$. The rule is the one of @def:ggb-regular-region: the region lies on the left of each of its boundary curves.
:::

::: check chk:ggb-theorem
1. The upper hemisphere of the unit sphere is cut into four triangles by the equator, split at four points, and by the four quarter meridians from the north pole. Find $V$, $E$ and $F$, and check @eq:ggb-gauss-bonnet-region.
2. A compact surface $S$ has a triangulation with $V = 10$, $E = 30$ and $F = 20$. What is $\iint_S K\,dA$?
3. A regular region $R$ on a surface with $K = 0$ has geodesic boundary curves with no vertices. What can $\chi(\mathcal{T})$ be?
:::
