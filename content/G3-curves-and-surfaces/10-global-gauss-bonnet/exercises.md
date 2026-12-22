---
title: Exercises
---

::: exercise exr:ggb-polyhedra-chi {level=1}
Count $V$, $E$ and $F$, and find $V - E + F$, for:

1. a cube;
2. a regular octahedron;
3. a prism over a triangle, and a prism over a polygon with $n$ sides.

Then cut each face of the cube into two triangles by a diagonal, and find $V - E + F$ again.
:::

::: exercise exr:ggb-ellipsoid {level=1}
Let $S$ be the ellipsoid $x^2/a^2 + y^2/b^2 + z^2/c^2 = 1$.

1. Find $\iint_S K\,dA$.
2. Let $\boldsymbol{\gamma}$ be a curve in which $S$ meets one of the coordinate planes, for example $z = 0$. Show that the normal of $S$ along $\boldsymbol{\gamma}$ lies in this plane, and deduce that $\boldsymbol{\gamma}$ is a geodesic.
3. Find $\iint K\,dA$ over the half $z \ge 0$ of $S$, and over the part of $S$ in the octant $x, y, z \ge 0$.
:::

::: exercise exr:ggb-saddle-index {level=1}
1. Find the index at $\mathbf{0}$ of the plane field $(x, -y)$ directly from @def:winding-number.
2. Find the index at $\mathbf{0}$ of the gradient of $h(x, y) = x^2 - y^2$, and of the gradient of $h(x, y) = xy$.
3. Find the index at $\mathbf{0}$ of the gradient of $h(x, y) = x^2 + y^2$, and of $h(x, y) = -x^2 - y^2$.
:::

::: exercise exr:ggb-torus-grid {level=2}
Cut the square $[0, 2\pi]^2$ into $m \times n$ small squares, and map them to the torus of revolution by the chart of @sec:ggb-triangulations.

1. Count the vertices, edges and squares on the torus, and find $V - E + F$.
2. Cut each square into two triangles by a diagonal. Find $V$, $E$ and $F$ again.
3. Show that for $m = n = 2$ the triangles do not form a triangulation in the sense of @def:ggb-triangulation, and that for $m, n \ge 3$ they do.
:::

::: exercise exr:ggb-genus-two-total {level=2}
Let $S$ be a compact surface of genus $2$.

1. Find $\iint_S K\,dA$.
2. Let $A$ be the integral of $K$ over the set where $K > 0$, and $B$ the integral over the set where $K < 0$. Show that $A > 0$ and $B = -4\pi - A$.
3. Take for granted that $A \ge 4\pi$ for each compact surface, a fact proved like @exr:gcv-total-at-least. Show that $B \le -8\pi$. What is the bound for a surface of genus $g \ge 1$?
:::

::: exercise exr:ggb-hemisphere-geodesic {level=2}
Use @thm:ggb-gauss-bonnet-region on the unit sphere.

1. Check the theorem for the upper hemisphere, whose boundary is the equator.
2. Three quarter great circles bound the part of the sphere in the octant $x, y, z \ge 0$. Find its angles and its area.
3. Two meridians that meet at the angle $\varphi$ at the poles bound a lune. Find its area.
4. A geodesic triangle on the sphere has the angles $\frac{\pi}{2}$, $\frac{\pi}{3}$ and $\frac{\pi}{3}$. Find its area.
:::

::: exercise exr:ggb-euler-from-descartes {level=2}
Suppose that we know Descartes's theorem (@thm:ggb-descartes) for a convex polyhedron $P$, and not Euler's formula.

1. Show that the sum of all the face angles of $P$ is $2\pi(E - F)$.
2. Deduce that $V - E + F = 2$.
3. Check Descartes's theorem for the cube and the regular octahedron by finding each angle defect.
:::

::: exercise exr:ggb-negative-genus {level=2}
1. Show that a compact surface of genus $g \ge 1$ has a point where $K < 0$.
2. Show that a compact connected surface with $K \ge 0$ everywhere is diffeomorphic to a sphere.
3. On the torus of revolution with the radii $a > r > 0$, find the set where $K < 0$, and its area.
:::

::: exercise exr:ggb-refinement {level=3}
Let $\mathcal{T}$ be a triangulation of a regular region with $V$ vertices, $E$ edges and $F$ triangles.

1. The barycentric subdivision of $\mathcal{T}$ adds a vertex inside each edge and inside each triangle, and cuts each triangle into six. Find $V'$, $E'$ and $F'$, and show that $\chi$ does not change.
2. The midpoint subdivision adds a vertex inside each edge, and cuts each triangle into four by joining the new vertices on its sides. Do the same.
3. Show that the barycentric subdivision is the result of moves of @thm:ggb-refinement. Is the midpoint subdivision such a result?
:::

::: exercise exr:ggb-closed-geodesics-sharp {level=3}
@prop:ggb-closed-geodesics-meet assumes $K > 0$. This exercise shows that the assumption is needed, and that the proposition says something.

1. Let $S$ be a surface of revolution whose profile curve has a vertical segment in its middle, and is convex elsewhere, so that $K \ge 0$ everywhere. Show that two parallels on the part over the segment are closed geodesics that do not meet.
2. On the ellipsoid with three different axes, the three curves of @exr:ggb-ellipsoid are closed geodesics. Show that any two of them meet, as the proposition says.
3. Find two closed geodesics on the torus of revolution that do not meet, and explain which step of the proof fails there.
:::

::: exercise exr:ggb-index-power {level=3}
Identify the plane with the complex numbers, $z = x + iy$, and a field with a complex function.

1. Show that the field $z^n$ has the index $n$ at $0$, and that $\bar{z}^n$ has the index $-n$, for $n \ge 1$.
2. Let $f$ be a polynomial of degree $n$ with distinct roots. Show that the field $f(z)$ has the index $1$ at each root, and that its winding number along a large circle is $n$.
3. Deduce that a polynomial of degree $n \ge 1$ has a root, and compare with @thm:ggb-poincare-hopf.
:::

::: exercise exr:ggb-genus-from-gb {level=3}
Use @lem:ggb-gluing.

1. Let $T_k$ be the torus of revolution without the insides of $k$ disjoint small caps. Show that $\chi(T_k) = -k$.
2. A surface of genus $g \ge 2$ is the union of two copies of $T_1$ and $g - 2$ copies of $T_2$, glued in a row along their boundary circles. Deduce that $\chi = 2 - 2g$ without @def:ggb-genus.
3. Deduce the total curvature of such a surface.
:::

::: exercise exr:ggb-bonnet1848 {level=4 source=bonnet1848}
In his memoir of 1848 on the general theory of surfaces [@bonnet1848], Bonnet extends Gauss's theorem on geodesic triangles to a region bounded by any closed curve on a surface. He uses the geodesic curvature of the boundary, the curvature of the curve seen in the tangent plane. He finds that its integral along the boundary plus the integral curvature of the region is $2\pi$ for a region of the type of a disc.

1. Write Bonnet's statement in the notation of @thm:lgb-gauss-bonnet. What is the role of the corners in it?
2. Deduce from it Gauss's theorem that the angles of a geodesic triangle add up to $\pi$ plus the integral curvature.
3. Bonnet treats regions of the type of a disc. Which term must be added for a band between two closed curves, and for a compact surface? Compare with @thm:ggb-gauss-bonnet-region.
:::

::: exercise exr:ggb-poincare1885 {level=4 source=poincare1885}
In the third part of his memoir on curves defined by differential equations [@poincare1885], Poincaré studies the flow lines of a vector field on a closed surface of genus $p$. He calls a zero a node (nœud), a focus (foyer) or a saddle (col), and he proves that $N + F - C = 2 - 2p$, where $N$, $F$ and $C$ are the numbers of nodes, foci and saddles.

1. Show that the plane fields $(x, y)$, $(-x, -y)$ and $(x - y, x + y)$ have the index $1$, and that $(x, -y)$ has the index $-1$. Which of them are nodes, foci and saddles?
2. Deduce Poincaré's formula from @thm:ggb-poincare-hopf and @prop:ggb-genus-chi, for fields whose zeros are of these three kinds.
3. Stand the torus of revolution on its side, and let $\mathbf{w}$ be the gradient of the height. Find its zeros, their kinds, and check the formula.
:::

::: exercise exr:ggb-hopf1927 {level=4 source=hopf1927}
In "Vektorfelder in n-dimensionalen Mannigfaltigkeiten" [@hopf1927], Hopf proves that the sum of the indices of a vector field with isolated zeros on a closed manifold of any dimension is its Euler characteristic. This number is defined by a cell decomposition in the same way as $V - E + F$.

1. On the sphere $x_1^2 + x_2^2 + x_3^2 + x_4^2 = 1$ in $\mathbb{R}^4$, show that $\mathbf{w}(\mathbf{x}) = (-x_2, x_1, -x_4, x_3)$ is tangent and has no zero. What does Hopf's theorem say about the Euler characteristic of this sphere?
2. Find a field with no zero on the circle $x_1^2 + x_2^2 = 1$, and explain why the same idea fails on $S^2$.
3. Explain why the hairy ball theorem holds on spheres of even dimension and fails on spheres of odd dimension, given that the Euler characteristic of the sphere of dimension $n$ is $1 + (-1)^n$.
:::

::: exercise exr:ggb-rado1925 {level=4 source=rado1925}
Radó proved in 1925 that every surface has a triangulation [@rado1925]. This exercise asks how few vertices a triangulation of a compact surface can have.

1. In a triangulation each pair of vertices is joined by at most one edge. Show that $E \le V(V - 1)/2$.
2. For a compact surface, $3F = 2E$. Show that $E = 3(V - \chi)$.
3. Deduce that a triangulation of the sphere has $V \ge 4$, and that a triangulation of the torus has $V \ge 7$. Which triangulations of @sec:ggb-triangulations reach these bounds?
:::

::: exercise exr:ggb-mesh-compute {level=2 compute=true}
Use `Slab`, `EulerCharacteristic` and `DefectSum` of the package `examples/G3/mesh`.

1. Reproduce the table of @sec:ggb-discrete.
2. Move each vertex of `Slab(2)` by a random vector of length at most $0.1$. Show that each angle defect changes, but that the sum stays $-4\pi$ up to rounding.
3. Remove one triangle from `Slab(0)`. Find $V - E + F$ and the sum of the defects of the new mesh, and explain the difference from $2\pi\chi$.
:::

::: exercise exr:ggb-lean {level=2 lean=true}
A triangulation of the torus has $3F = 2E$ and $V - E + F = 0$, and each pair of vertices is joined by at most one edge. Complete the proof that $E = 3V$ and $V \ge 7$. The tactics `omega` and `nlinarith` help.

```lean
example (V E F : ℤ) (hV : 0 < V) (hF : 3 * F = 2 * E) (hχ : V - E + F = 0)
    (hK : 2 * E ≤ V * (V - 1)) : E = 3 * V ∧ 7 ≤ V := by
  sorry
```
:::

::: lean exr:ggb-lean
:::
