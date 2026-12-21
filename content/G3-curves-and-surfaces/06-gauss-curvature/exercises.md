---
title: Exercises
---

::: exercise exr:gcv-ellipsoid-vertices {level=1}
Let $S$ be the ellipsoid $x^2/a^2 + y^2/b^2 + z^2/c^2 = 1$ with the outward normal.

1. Near $(0, 0, c)$, $S$ is the graph of $h(x, y) = c\sqrt{1 - x^2/a^2 - y^2/b^2}$. Find the Hessian matrix of $h$ at the origin.
2. Use @prop:gcv-graph to find $K$ and $H$ at $(0, 0, c)$, and then at the other five vertices.
:::

::: exercise exr:gcv-hyperbolic-paraboloid {level=1}
Let $S$ be the hyperbolic paraboloid $z = xy$.

1. Show that $K = -1/(1 + x^2 + y^2)^2$ and $H = -xy/(1 + x^2 + y^2)^{3/2}$ for the upward normal.
2. Where on $S$ is $\lvert K \rvert$ largest? Show that $K \to 0$ far from the origin.
:::

::: exercise exr:gcv-cylinder-mean {level=1}
1. Use the chart $\mathbf{x}(u, v) = (r\cos u, r\sin u, v)$ and @thm:gcv-formulas to find $K$ and $H$ of the cylinder of radius $r$.
2. The elliptic cylinder $\mathbf{x}(u, v) = (a\cos u, b\sin u, v)$ has $K = 0$. Show that $H = -ab/\big(2(a^2\sin^2 u + b^2\cos^2 u)^{3/2}\big)$, and relate $H$ to the curvature of the ellipse.
:::

::: exercise exr:gcv-catenoid-helicoid {level=2}
Let $\mathbf{x}(u, v) = (\cosh v\cos u, \cosh v\sin u, v)$ be the catenoid and $\mathbf{y}(u, w) = (w\cos u, w\sin u, u)$ the helicoid.

1. Show that the catenoid has $K = -1/\cosh^4 v$ and $H = 0$.
2. Show that the helicoid has $K = -1/(1 + w^2)^2$ and $H = 0$.
3. In @ex:ffm-catenoid the charts $\mathbf{x}(u, v)$ and $\mathbf{y}(u, \sinh v)$ have the same coefficients $E$, $F$, $G$. Show that $K$ is the same at the points $\mathbf{x}(u, v)$ and $\mathbf{y}(u, \sinh v)$. Chapter 7 explains this.
:::

::: exercise exr:gcv-level-set {level=2}
Let $S$ be the level set $F(x, y, z) = c$ of a smooth function with $\nabla F \ne \mathbf{0}$ on $S$, as in @thm:rsf-level-set. Let $\operatorname{adj} D^2F$ be the adjugate of the Hessian matrix of $F$, the transpose of its matrix of cofactors.

1. Rotate the axes so that $\nabla F(\mathbf{p}) = (0, 0, F_z)$ with $F_z > 0$. Near $\mathbf{p}$, $S$ is a graph $z = h(x, y)$. Show that $h_x = h_y = 0$ at $\mathbf{p}$ and that $h_{xx} = -F_{xx}/F_z$, $h_{xy} = -F_{xy}/F_z$ and $h_{yy} = -F_{yy}/F_z$ there.
2. Deduce that
$$ K = \frac{\nabla F^{\mathsf T}\,(\operatorname{adj} D^2F)\,\nabla F}{\lVert \nabla F \rVert^4} , $$
and explain why both sides do not change under a rotation of the axes. Gauss found this formula in Article 9 of [@gauss1827].
3. Apply it to the ellipsoid $F = x^2/a^2 + y^2/b^2 + z^2/c^2$, and prove the formula $K = 1/\big(a^2b^2c^2\,(x^2/a^4 + y^2/b^4 + z^2/c^4)^2\big)$ of @exr:gmap-ellipsoid-compute.
:::

::: exercise exr:gcv-torus-regions {level=2}
Let $T$ be the torus of @eq:gmap-torus with $A > R > 0$.

1. Find the largest and the smallest value of $K$ on $T$, and the points where they occur.
2. Show that $H = 0$ at some point of $T$ exactly when $A \le 2R$, and find these points.
3. Show that the region $0 \le v \le \pi/2$ of $T$ has the total curvature $2\pi$, for all $A$ and $R$.
:::

::: exercise exr:gcv-revolution-flat {level=2}
Use @prop:gcv-revolution.

1. Find all surfaces of revolution with $K = 0$ at all points. Show that each one is a piece of a plane, a cylinder or a cone.
2. Show that a cone has $H \ne 0$ at all points.
3. Use @eq:gcv-revolution-total to show that each piece $a \le v \le b$ of a cone has the total curvature $0$.
:::

::: exercise exr:gcv-polyhedron-corners {level=2}
1. Show that each corner of a cube has the angle defect $\pi/2$, and each corner of a regular tetrahedron has $\pi$.
2. A triangular prism has two equilateral triangles and three squares as faces. Find the angle defects of its six corners.
3. In all three cases, find the sum of the angle defects over all corners.
:::

::: exercise exr:gcv-area-ratio-proof {level=3}
This exercise completes @thm:gcv-area-ratio.

1. Write $\mathbf{N}_u$ and $\mathbf{N}_v$ in the basis $\mathbf{x}_u$, $\mathbf{x}_v$ with @thm:gmap-weingarten, and compute $\mathbf{N}_u \times \mathbf{N}_v$. This gives a second proof of @lem:gcv-normal-cross.
2. Give the area of a region on $S^2$ the sign $+$ when $\mathbf{N}$ keeps the orientation and $-$ when it reverses it. Show that the ratio of the signed areas tends to $K(\mathbf{p})$.
3. Let $K(\mathbf{p}) = 0$. Show that $\frac{1}{A(R_n)}\iint_{Q_n} \lVert \mathbf{N}_u \times \mathbf{N}_v \rVert\,du\,dv \to 0$.
:::

::: exercise exr:gcv-local-shape-proof {level=3}
This exercise proves @thm:gcv-local-shape without making $S$ a graph. Let $\mathbf{x}$ be a chart with $\mathbf{x}(u_0, v_0) = \mathbf{p}$, and let $f(u, v) = \langle \mathbf{x}(u, v) - \mathbf{p}, \mathbf{N}(\mathbf{p}) \rangle$, the height over the tangent plane.

1. Show that $(u_0, v_0)$ is a critical point of $f$, and that the Hessian matrix of $f$ there is the matrix $B$ of @eq:gmap-matrix.
2. Show that $\det B = K(\mathbf{p})\,(EG - F^2)$, and that when $K(\mathbf{p}) > 0$, the sign of $e$ is the sign of $H(\mathbf{p})$.
3. Deduce @thm:gcv-local-shape from @thm:second-derivative-test-rn.
:::

::: exercise exr:gcv-total-at-least {level=3}
Let $S$ be a compact, connected and oriented surface with $K > 0$ at all points.

1. Show that the Gauss map is a local diffeomorphism at each point.
2. Show that $\mathbf{N}(S)$ is open and closed in $S^2$, and deduce that $\mathbf{N}(S) = S^2$.
3. Cut $S$ into finitely many pieces, on each of which $\mathbf{N}$ is one to one. Deduce that $\iint_S K\,dA \ge 4\pi$.
4. Show that the paraboloid $z = x^2 + y^2$ has $K > 0$ at all points and the total curvature $2\pi$. Which step of the proof fails for it?
:::

::: exercise exr:gcv-steiner-polyhedron {level=3}
Let $P$ be a convex polyhedron with the volume $V$ and the surface area $A$, and let $P_t$ be the set of points at the distance at most $t$ from $P$.

1. Show that $P_t$ is the union of $P$ and pieces of three kinds. They are a prism of height $t$ on each face, a wedge of a cylinder along each edge, and a piece of a ball at each corner.
2. Let the edge $e$ have the length $\ell_e$ and the dihedral angle $\beta_e$. Show that the wedge at $e$ has the volume $\frac12 \ell_e(\pi - \beta_e)\,t^2$.
3. Show that the pieces of balls at the corners fit together into one ball. Deduce that
$$ \operatorname{vol}(P_t) = V + At + \frac{t^2}{2}\sum_e \ell_e(\pi - \beta_e) + \frac{4\pi}{3}t^3 . $$
4. Find $\operatorname{vol}(P_t)$ for the unit cube, and compare the coefficients with @eq:gcv-steiner-volume.
:::

::: exercise exr:gcv-gauss1827 {level=4 source=gauss1827}
In Article 6 of his Disquisitiones of 1827 [@gauss1827], Gauss defines the integral curvature of a region as the area of the corresponding figure on the sphere. The measure of curvature at a point is the ratio of the areas of corresponding small elements. It is positive when the figure on the sphere has a similar position and negative when it has an inverse one. In Article 7 he finds $k = (TV - U^2)/(1 + t^2 + u^2)^2$ for a surface $z = z(x, y)$, where $t = \partial z/\partial x$, $u = \partial z/\partial y$, and $T$, $U$, $V$ are the second derivatives of $z$. In Article 8 he turns the axes so that $z = \frac12 Tx^2 + \frac12 Vy^2 + \Omega$, with $\Omega$ of degree higher than two.

1. Show that Gauss's $k$ of Article 7 is $K$ of @prop:gcv-graph.
2. Show that his sign rule of Article 6 is the sign rule after @lem:gcv-normal-cross. Why does the sign not depend on the side of the surface from which the normal is drawn?
3. In the axes of Article 8, show that $1/T$ and $1/V$ are the radii of the normal sections in the $xz$- and $yz$-planes. Show that $k = TV$ is the product of the principal curvatures.
:::

::: exercise exr:gcv-steiner1840 {level=4 source=steiner1840}
In "Über parallele Flächen", read to the Berlin Academy on 14 May 1840 [@steiner1840], Steiner rolls a ball of radius $h$ over a convex polyhedron $A$. Its centre traces the parallel surface $B$, made of plane faces, pieces of cylinders along the edges and pieces of spheres at the corners. He finds $B = A + hk + h^2e$, where $k$ is the sum of the edges times their exterior angles and $e$ is the sum of the corner curvatures. For a smooth surface with the principal radii $r$ and $r_1$ he writes the area element of $B$ as $a\,(1 + h/r)(1 + h/r_1)$, where $a$ is the area element of $A$.

1. Show that Steiner's area element is @eq:gcv-parallel-area for a convex surface with the outward normal, where $k_1 = -1/r$ and $k_2 = -1/r_1$.
2. Find $k$ and $e$ for the unit cube, and check $B = A + hk + h^2e$ with the derivative of the volume in @exr:gcv-steiner-polyhedron.
3. Steiner observes that Gauss gives the name total curvature only to $\iint a/(rr_1)$, the corner part $e$. For a minimal surface $r_1 = -r$, so $k = 0$. Show that then $B = A + h^2\iint K\,dA \le A$, and that the parallel surfaces at the distances $h$ and $-h$ have the same area.
:::

::: exercise exr:gcv-meyer2003 {level=4 source=meyer2003}
Meyer, Desbrun, Schröder and Barr [@meyer2003] derive the cotangent formula as the gradient of the area of the triangles around a vertex. They define the discrete Gauss curvature as $2\pi$ minus the sum of the angles at the vertex, divided by an area. For a triangle with no obtuse angle they take the area of the Voronoi cell of the vertex $P$ in the triangle $PQR$, which is $\frac18\big( \lVert PR \rVert^2\cot\angle Q + \lVert PQ \rVert^2\cot\angle R \big)$.

1. Show that the Voronoi cells of the three vertices of a triangle with no obtuse angle fill the triangle. For this, prove that $a^2\cot\alpha + b^2\cot\beta + c^2\cot\gamma = 4\,\mathrm{area}$ for a triangle with the sides $a$, $b$, $c$ opposite to the angles $\alpha$, $\beta$, $\gamma$.
2. Show that for an equilateral triangle the Voronoi area of a vertex is a third of the area of the triangle, as in @alg:gcv-discrete.
3. A regular icosahedron is inscribed in the unit sphere. Find the angle defect at a vertex and $D_i/A_i$, and compare it with $K = 1$. Find the sum of the angle defects.
:::

::: exercise exr:gcv-torus-mesh-compute {level=2 compute=true}
Use `Torus` and `Curvatures` of the package `examples/G3/mesh` with $A = 2$ and $R = 0.8$ and grids of $n \times n/2$ points.

1. Reproduce the table of @sec:gcv-discrete for the regular meshes, and find the circle of the torus on which the error in $K$ is largest.
2. On the alternating meshes, find the largest error in $K$ at the vertices with four triangles and at those with eight.
3. On the alternating meshes, replace $D_i/A_i$ by $(D_i + D_j)/(A_i + A_j)$, where $j$ is the next vertex in the $u$-direction. Find the largest error for $n = 32$, $64$, $128$, and explain the result.
:::

::: exercise exr:gcv-lean {level=2 lean=true}
The factor of @eq:gcv-parallel-area is the determinant of $I - tW$, and the principal curvatures are $H \pm \sqrt{H^2 - K}$. Complete the proof of the matrix identity and of the product of the two roots. The lemmas `Matrix.det_fin_two`, `Matrix.trace_fin_two`, `Matrix.det_fin_two_of` and `Real.sq_sqrt` help.

```lean
example (a b c d t H K : ℝ) (hK : K ≤ H ^ 2) :
    Matrix.det (1 - t • !![a, b; c, d])
        = 1 - t * Matrix.trace !![a, b; c, d] + t ^ 2 * Matrix.det !![a, b; c, d] ∧
      (H + Real.sqrt (H ^ 2 - K)) * (H - Real.sqrt (H ^ 2 - K)) = K := by
  sorry
```
:::

::: lean exr:gcv-lean
:::
