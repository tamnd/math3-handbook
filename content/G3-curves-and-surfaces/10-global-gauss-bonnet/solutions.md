---
title: Solutions
---

## Check yourself

::: answer chk:ggb-triangulations
1. Both are. The disc is compact, and its boundary in the plane is the unit circle, one simple closed curve with no vertices. The square is compact, and its boundary is one simple closed curve with four smooth sides and four vertices, each with the exterior angle $\frac{\pi}{2}$.
2. For each choice of the signs, the face with the vertices $\pm\mathbf{e}_1$, $\pm\mathbf{e}_2$, $\pm\mathbf{e}_3$ goes to the part of $S^2$ in one octant, for example $x, y, z \ge 0$. Its sides are quarters of great circles, each angle is $\frac{\pi}{2}$, and its area is $\frac{4\pi}{8} = \frac{\pi}{2}$.
3. With $m = 2$ the two lower edges of the rectangles in one row are different edges that join the same two vertices. Two triangles that contain these edges meet in both vertices, and @exr:ggb-torus-grid shows that condition 2 then fails.
:::

::: answer chk:ggb-euler-characteristic
1. $V = 5$, $E = 8$ and $F = 5$, so $V - E + F = 2$.
2. Each of the $4$ triangles gets one new vertex and three new edges, and becomes three triangles. So $V = 4 + 4 = 8$, $E = 6 + 12 = 18$ and $F = 12$, and $V - E + F = 2$ again.
3. Each face has $3$ edges, and each edge lies in $2$ faces, so counting the pairs (face, edge) gives $3F = 2E$. Put $F = \frac{2E}{3}$ into $V - E + F = 2$: then $V - \frac{E}{3} = 2$, so $E = 3V - 6$ and $F = 2V - 4$.
:::

::: answer chk:ggb-theorem
1. The vertices are the north pole and the four points on the equator, so $V = 5$. The edges are four quarter meridians and four arcs of the equator, so $E = 8$, and $F = 4$. So $\chi = 1$. The area is $2\pi$, the equator is a geodesic, and it has no corners, so the left side of @eq:ggb-gauss-bonnet-region is $0 + 2\pi + 0 = 2\pi = 2\pi\chi$.
2. $V - E + F = 0$, so $\iint_S K\,dA = 0$.
3. All three terms on the left of @eq:ggb-gauss-bonnet-region are $0$, so $\chi(\mathcal{T}) = 0$. An example is a band of a cylinder between two parallel circles.
:::

::: answer chk:ggb-consequences
1. $2\pi\chi(S) = 4\pi$, so $\chi(S) = 2$.
2. On the unit sphere $K = 1$, so the theorem gives $-\pi + A = 2\pi \cdot 0$, and the area $A$ is $\pi$.
3. When $\chi(S) = 2$ the total curvature is $4\pi > 0$, and a positive total does not need negative values of $K$. The argument uses that a total $\le 0$ and a point with $K > 0$ force a point with $K < 0$. The round sphere has $K > 0$ everywhere.
:::

::: answer chk:ggb-genus
1. $2\pi\chi = -12\pi$, so $\chi = -6 = 2 - 2g$ and $g = 4$.
2. The sphere is the union of the region $P_3$ and three caps. They meet in three smooth boundary circles, and each cap is a simple region with $\chi = 1$. So @lem:ggb-gluing gives $2 = \chi(P_3) + 3$, and $\chi(P_3) = -1$.
3. The proposition assumes $K > 0$ everywhere. The torus has points where $K < 0$, and by @prop:ggb-torus-total it is not diffeomorphic to a sphere.
:::

::: answer chk:ggb-poincare-hopf
1. Along $(\cos t, \sin t)$ the field $(y, x)$ is $(\sin t, \cos t) = \big( \cos(\frac{\pi}{2} - t), \sin(\frac{\pi}{2} - t) \big)$. Its angle $\frac{\pi}{2} - t$ falls by $2\pi$, so the index is $-1$. The field $(-y, -x)$ has the angle $\frac{3\pi}{2} - t$, and the index is also $-1$.
2. The sum of the indices is $\chi = 2 - 2 \cdot 2 = -2$, so there are two zeros.
3. The proof shows that a field with no zero has $\chi(S) = 0$. The torus has $\chi = 0$, so there is no contradiction, and @ex:ggb-torus-field gives a field on the torus with no zero.
:::

::: answer chk:ggb-discrete
1. At a corner of the octahedron four angles of $\frac{\pi}{3}$ meet, so the defect is $2\pi - \frac{4\pi}{3} = \frac{2\pi}{3}$, and $6 \cdot \frac{2\pi}{3} = 4\pi$. At a corner of the dodecahedron three angles of $\frac{3\pi}{5}$ meet, so the defect is $2\pi - \frac{9\pi}{5} = \frac{\pi}{5}$, and $20 \cdot \frac{\pi}{5} = 4\pi$.
2. Each defect is $2\pi - 6 \cdot \frac{\pi}{3} = 0$, so $2\pi\chi = 0$ and $\chi = 0$.
3. The solid is the box $[0, 3] \times [0, 2g + 1] \times [0, 1]$ without $g$ unit columns, and its thickness is $1$. So each point of the integer lattice in the box lies on the top or the bottom face, and it is a corner of a unit square of that face. The box has $4 \cdot (2g + 2) \cdot 2 = 16(g + 1)$ such points.
:::

## Exercises

::: solution exr:ggb-polyhedra-chi
1. The cube has $V = 8$, $E = 12$, $F = 6$, so $V - E + F = 2$.
2. The octahedron has $V = 6$, $E = 12$, $F = 8$, so $V - E + F = 2$.
3. The prism over a triangle has $V = 6$, $E = 9$, $F = 5$. The prism over an $n$-gon has $2n$ vertices, $n$ edges on the top, $n$ on the bottom and $n$ vertical edges, and $n$ side faces with the top and the bottom. So $V - E + F = 2n - 3n + (n + 2) = 2$.

The diagonals add $6$ edges, and each cuts one face into two, so $V = 8$, $E = 18$, $F = 12$, and $V - E + F = 2$ again.
:::

::: solution exr:ggb-ellipsoid
1. The linear map $(x, y, z) \mapsto (x/a, y/b, z/c)$ is a diffeomorphism of $\mathbb{R}^3$ that maps $S$ onto the unit sphere. So $\chi(S) = 2$ by @thm:ggb-chi-invariant, and @thm:ggb-gauss-bonnet gives $\iint_S K\,dA = 4\pi$.
2. The normal of $S$ at $(x, y, z)$ is parallel to the gradient $(2x/a^2, 2y/b^2, 2z/c^2)$. On $z = 0$ its third component is $0$, so $\mathbf{N}$ lies in the plane $z = 0$. Let $\boldsymbol{\gamma}$ have unit speed. Then $\boldsymbol{\gamma}'$ and $\boldsymbol{\gamma}''$ lie in the plane, and $\boldsymbol{\gamma}'' \perp \boldsymbol{\gamma}'$. In the plane the vectors perpendicular to $\boldsymbol{\gamma}'$ form a line, and $\mathbf{N}$ is on this line. So $\boldsymbol{\gamma}''$ is parallel to $\mathbf{N}$, its tangent part is $\mathbf{0}$, and $\boldsymbol{\gamma}$ is a geodesic (@def:geo-geodesic).
3. The reflection $z \mapsto -z$ maps $S$ onto itself and is an isometry, so it keeps $K$ and the area. It exchanges the two halves, so each half has $\frac{4\pi}{2} = 2\pi$. In the same way the reflections in the three coordinate planes map the eight octant parts onto one another, so each has $\frac{4\pi}{8} = \frac{\pi}{2}$.

Gauss-Bonnet gives the same values. The half is a simple region with one geodesic boundary curve and no vertex, so $\iint K\,dA = 2\pi$. The octant part is a triangle whose sides are geodesics by item 2. At $(a, 0, 0)$ the tangent plane is $x = a$, and the two sides have the tangents $\mathbf{e}_2$ and $\mathbf{e}_3$, so the angle is $\frac{\pi}{2}$. The same holds at the other two vertices. So $\iint K\,dA = 2\pi - 3 \cdot \frac{\pi}{2} = \frac{\pi}{2}$.
:::

::: solution exr:ggb-saddle-index
1. Along $\boldsymbol{\beta}(t) = (\cos t, \sin t)$ the field is $(\cos t, -\sin t) = (\cos(-t), \sin(-t))$. The angle $-t$ falls by $2\pi$, so the index is $-1$.
2. The gradient of $x^2 - y^2$ is $(2x, -2y) = 2(x, -y)$. A positive factor does not change the angle, so the index is $-1$ by item 1. The gradient of $xy$ is $(y, x)$. Along $\boldsymbol{\beta}$ it is $(\sin t, \cos t)$, with the angle $\frac{\pi}{2} - t$, so the index is $-1$.
3. The gradient of $x^2 + y^2$ is $2(x, y)$, with the angle $t$, so the index is $1$. The gradient of $-x^2 - y^2$ is $-2(x, y)$, with the angle $t + \pi$, so the index is also $1$. A maximum and a minimum have the same index.
:::

::: solution exr:ggb-torus-grid
1. The grid points of the square give $mn$ vertices on the torus, since the points on the right side are those on the left side, and those on the top are those on the bottom. Each small square contributes its lower edge and its left edge, so $E = 2mn$, and $F = mn$. So $V - E + F = 0$.
2. The diagonals add $mn$ edges and cut each square into two, so $V = mn$, $E = 3mn$, $F = 2mn$, and again $V - E + F = 0$.
3. First, condition 2 does not allow two different edges $e \ne e'$ that join the same two vertices $\mathbf{p}$ and $\mathbf{q}$. Suppose that it does. Let $T$ contain $e$ and $T'$ contain $e'$. A triangle has one edge for each pair of its vertices, so $T \ne T'$. The set $T \cap T'$ contains $\mathbf{p}$ and $\mathbf{q}$, so by condition 2 it is one edge of each, with the ends $\mathbf{p}$ and $\mathbf{q}$. In $T$ this edge is $e$, and in $T'$ it is $e'$, so $e = e'$, a contradiction.

For $m = 2$ the lower edge of the rectangle $[0, \pi] \times [v_j, v_{j+1}]$ and the lower edge of $[\pi, 2\pi] \times [v_j, v_{j+1}]$ both join the images of $(0, v_j)$ and $(\pi, v_j)$. They are different edges, so condition 2 fails. The case $n = 2$ is the same with the left edges.

Now let $m, n \ge 3$. Number the columns of rectangles by $i \in \mathbb{Z}_m$. The column $i$ has the vertical lines $i$ and $i + 1$, and since $m \ge 3$, two different columns have at most one vertical line in common. The same holds for the rows. So two rectangles that meet lie in a block of $2 \times 2$ rectangles, with $3 \times 3$ grid points. Since $m, n \ge 3$, these $9$ grid points go to $9$ different points of the torus, and the chart maps the block one to one onto its image. In the plane the triangles of the block satisfy condition 2, so their images do too. Each edge lies in two triangles, one on each side, which is condition 3.
:::

::: solution exr:ggb-genus-two-total
1. By @prop:ggb-genus-chi, $\chi(S) = 2 - 2 \cdot 2 = -2$, so $\iint_S K\,dA = -4\pi$.
2. By @thm:gcv-compact-elliptic, $S$ has a point where $K > 0$. Since $K$ is continuous, $K > 0$ on a small disc around it, so $A > 0$. The set where $K = 0$ adds nothing to the integral, so $A + B = -4\pi$ and $B = -4\pi - A$.
3. With $A \ge 4\pi$ we get $B \le -4\pi - 4\pi = -8\pi$. For genus $g$, $A + B = 4\pi(1 - g)$, so $B = 4\pi(1 - g) - A \le -4\pi g$. The torus of revolution has $B = -4\pi$ (@exr:ggb-negative-genus), so the bound is sharp for $g = 1$.
:::

::: solution exr:ggb-hemisphere-geodesic
On the unit sphere $K = 1$, so $\iint_R K\,dA$ is the area of $R$. Each region below is a simple region, so $\chi = 1$, and its sides are arcs of great circles, so $\kappa_g = 0$ on them.

1. The area is $2\pi$, and the equator has no vertex, so the left side of @eq:ggb-gauss-bonnet-region is $2\pi = 2\pi \cdot 1$.
2. At each vertex the two sides meet at a right angle, so each exterior angle is $\frac{\pi}{2}$, and the area is $2\pi - \frac{3\pi}{2} = \frac{\pi}{2}$.
3. The lune has two vertices, the poles, each with the angle $\varphi$ and the exterior angle $\pi - \varphi$. So the area is $2\pi - 2(\pi - \varphi) = 2\varphi$. For $\varphi = \pi$ this is the hemisphere.
4. The exterior angles are $\frac{\pi}{2}$, $\frac{2\pi}{3}$ and $\frac{2\pi}{3}$, so the area is $2\pi - \frac{11\pi}{6} = \frac{\pi}{6}$. This is the sum of the angles minus $\pi$, as @thm:lgb-girard says.
:::

::: solution exr:ggb-euler-from-descartes
1. A convex plane polygon with $k$ sides has the angle sum $(k - 2)\pi$. Let face $f$ have $k_f$ sides. Each edge lies in two faces, so $\sum_f k_f = 2E$, and the sum of all the face angles is $\sum_f (k_f - 2)\pi = 2\pi E - 2\pi F$.
2. The sum of the face angles is also the sum, over the vertices, of the angles at each vertex. So the sum of the defects is $\sum_v (2\pi - \text{angles at } v) = 2\pi V - 2\pi(E - F)$. Descartes's theorem says that this is $4\pi$, so $V - E + F = 2$.
3. At a corner of the cube three right angles meet, so the defect is $2\pi - \frac{3\pi}{2} = \frac{\pi}{2}$, and $8 \cdot \frac{\pi}{2} = 4\pi$. At a corner of the octahedron four angles of $\frac{\pi}{3}$ meet, so the defect is $\frac{2\pi}{3}$, and $6 \cdot \frac{2\pi}{3} = 4\pi$.
:::

::: solution exr:ggb-negative-genus
1. By @prop:ggb-genus-chi, $\iint_S K\,dA = 4\pi(1 - g) \le 0$. By @thm:gcv-compact-elliptic, $K > 0$ at some point, and so on a small disc around it. If $K \ge 0$ everywhere, then the integral would be $> 0$. So $K < 0$ at some point.
2. By item 1 the genus is $0$, and by @thm:ggb-classification the surface is diffeomorphic to the sphere.
3. For $\mathbf{x}(u, v) = \big( (a + r\cos v)\cos u, \ (a + r\cos v)\sin u, \ r\sin v \big)$ the curvature is $K = \dfrac{\cos v}{r(a + r\cos v)}$ and $dA = r(a + r\cos v)\,du\,dv$. Since $a + r\cos v > 0$, $K < 0$ exactly where $\cos v < 0$, that is $\frac{\pi}{2} < v < \frac{3\pi}{2}$, the half of the torus that faces the axis. Its area is
$$ \int_0^{2\pi} \int_{\pi/2}^{3\pi/2} r(a + r\cos v)\,dv\,du = 2\pi r(\pi a - 2r) . $$
On this set $K\,dA = \cos v\,du\,dv$, so $\iint_{K < 0} K\,dA = 2\pi \cdot (-2) = -4\pi$.
:::

::: solution exr:ggb-refinement
Hint. In the barycentric subdivision each old edge becomes $2$ edges, and each triangle gets $6$ new edges inside it, so $V' = V + E + F$, $E' = 2E + 6F$, $F' = 6F$. In the midpoint subdivision $V' = V + E$, $E' = 2E + 3F$, $F' = 4F$. For item 3, do move 1 in each triangle and then move 2 or move 3 at the midpoint of each old edge. Moves never remove a piece of an edge, and the first move inside a triangle $T$ adds an edge that runs inside $T$ to a vertex of $T$. Near that vertex the midpoint subdivision has no such edge.
:::

::: solution exr:ggb-closed-geodesics-sharp
Hint. In item 1 the part over the vertical segment is a piece of a cylinder, and its parallels are geodesics, as on the cylinder; $K = 0$ there, so the assumption $K > 0$ fails. In item 2 the ellipses in the planes $z = 0$ and $y = 0$ meet at $(\pm a, 0, 0)$, and so on. In item 3 take the outer and the inner equators $v = 0$ and $v = \pi$, which are geodesics by the argument of @exr:ggb-ellipsoid. The proof uses that a closed geodesic cuts $S$ into two simple regions, each with $\iint K\,dA = 2\pi$; on the torus neither equator cuts it into two parts.
:::

::: solution exr:ggb-index-power
Hint. On the circle $z = \rho e^{it}$ the field $z^n$ is $\rho^n e^{int}$, with the angle $nt$. Near a simple root $a$, $f(z) = f'(a)(z - a) + O(\lvert z - a \rvert^2)$ with $f'(a) \ne 0$, and the small circle sees the field $f'(a)(z - a)$ up to a small error (@prop:li-winding-rules). On a large circle $f(z) = c z^n (1 + o(1))$. If $f$ has no root, then by Green's theorem, as in @lem:ggb-index-region with $K = 0$, the winding number on every circle is the one on a very small circle, which is $0$.
:::

::: solution exr:ggb-genus-from-gb
Hint. The torus is $T_k$ glued to $k$ caps along $k$ smooth circles, and each cap has $\chi = 1$, so $0 = \chi(T_k) + k$. A diffeomorphism maps a triangulation to a triangulation with the same counts, so the pieces in item 2 have $\chi = -1$ and $\chi = -2$. Glue them one at a time: $2(-1) + (g - 2)(-2) = 2 - 2g$. Then $\iint K\,dA = 2\pi(2 - 2g)$.
:::

::: solution exr:ggb-bonnet1848
Source: [@bonnet1848]. For a simple region, @eq:lgb-gauss-bonnet reads $\int_C \kappa_g\,ds + \iint_R K\,dA + \sum \theta_l = 2\pi$, and each corner adds its exterior angle. For a geodesic triangle $\kappa_g = 0$ and $\theta_l = \pi - \alpha_l$, which gives $\alpha_1 + \alpha_2 + \alpha_3 = \pi + \iint_R K\,dA$. For a band and for a compact surface the right side becomes $2\pi\chi$, that is $0$ and $2\pi\chi(S)$, as in @thm:ggb-gauss-bonnet-region.
:::

::: solution exr:ggb-poincare1885
Source: [@poincare1885]. The fields $(x, y)$ and $(-x, -y)$ are nodes, with the angles $t$ and $t + \pi$. The field $(x - y, x + y)$ is $\sqrt{2}\big( \cos(t + \frac{\pi}{4}), \sin(t + \frac{\pi}{4}) \big)$ along the unit circle, a focus with the index $1$. The field $(x, -y)$ is a saddle with the index $-1$ (@exr:ggb-saddle-index). So @thm:ggb-poincare-hopf and @prop:ggb-genus-chi give $N + F - C = \chi(S) = 2 - 2p$. On the torus on its side, the height has a maximum, a minimum and two saddles on the inner equator, and $2 - 2 = 0$.
:::

::: solution exr:ggb-hopf1927
Source: [@hopf1927]. Here $\mathbf{w}(\mathbf{x}) \cdot \mathbf{x} = -x_2 x_1 + x_1 x_2 - x_4 x_3 + x_3 x_4 = 0$ and $\lvert \mathbf{w}(\mathbf{x}) \rvert = \lvert \mathbf{x} \rvert = 1$, so $\mathbf{w}$ is tangent and has no zero, and Hopf's theorem gives the Euler characteristic $0$. On the circle take $(-x_2, x_1)$. The idea needs the coordinates in pairs, and $S^2$ has three. On the sphere of odd dimension $n$ there are $n + 1$ coordinates, an even number, so the same field works and $1 + (-1)^n = 0$ agrees. For even $n$ the Euler characteristic is $2 \ne 0$, so each tangent field has a zero.
:::

::: solution exr:ggb-rado1925
Source: [@rado1925]. By the argument of @exr:ggb-torus-grid two vertices are joined by at most one edge, so $E \le V(V - 1)/2$. From $3F = 2E$ and $V - E + F = \chi$ we get $V - \frac{E}{3} = \chi$, so $E = 3(V - \chi)$. Then $6(V - \chi) \le V(V - 1)$, that is $V^2 - 7V + 6\chi \ge 0$. For the sphere this is $(V - 3)(V - 4) \ge 0$, and $V = 3$ is not possible, since the $F = 2$ triangles would have the same three vertices and could not meet as condition 2 asks. So $V \ge 4$, and the tetrahedron has $4$. For the torus $V(V - 7) \ge 0$, so $V \ge 7$, and the seven-vertex torus of @fig:ggb-seven-vertex has $7$.
:::

::: solution exr:ggb-mesh-compute
1. The program prints the table of @sec:ggb-discrete, with the sums $12.566370614359$, $0.000000000000$, $-12.566370614359$ and $-25.132741228718$.
2. With the vertices of `Slab(2)` moved by random vectors of length at most $0.1$, some defects change by up to about $0.46$. The counts $V$, $E$ and $F$ do not change, and the sum is $-12.566370614359 = -4\pi$ to all printed digits, since the proof of @thm:ggb-discrete-gauss-bonnet uses only the counts and the angle sums of the triangles.
3. Without one triangle, `Slab(0)` has $V = 16$, $E = 42$, $F = 27$, so $V - E + F = 1$, and the sum of the defects is $5\pi$. The angles of the removed triangle add up to $\pi$, and they no longer count at its three vertices, so the sum grows from $4\pi$ by $\pi$. The mesh is no longer closed, and @thm:ggb-discrete-gauss-bonnet does not apply. At each of the three vertices on the boundary, the right quantity is $\pi$ minus the angles, as in @eq:ggb-gauss-bonnet-region with the turning at the corner. With these three terms the sum is $5\pi - 3\pi = 2\pi = 2\pi \cdot 1$.
:::

::: solution exr:ggb-lean
From $3F = 2E$ and $V - E + F = 0$ we get $3V - 3E + 2E = 0$, so $E = 3V$, and `omega` finds this. Then $6V \le V(V - 1)$, so $V(V - 7) \ge 0$, and since $V > 0$ this gives $V \ge 7$. The tactic `nlinarith` finds it.

```lean
example (V E F : ℤ) (hV : 0 < V) (hF : 3 * F = 2 * E) (hχ : V - E + F = 0)
    (hK : 2 * E ≤ V * (V - 1)) : E = 3 * V ∧ 7 ≤ V := by
  have hE : E = 3 * V := by omega
  refine ⟨hE, ?_⟩
  subst hE
  nlinarith
```
:::
