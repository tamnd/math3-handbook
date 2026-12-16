---
title: Solutions
---

## Check yourself

::: answer chk:gcv-definitions
1. $K = 3 \cdot (-1) = -3$ and $H = (3 - 1)/2 = 1$. The opposite normal changes the signs of both principal curvatures, so $K = -3$ again and $H = -1$.
2. By @eq:gcv-principal-from-kh, $k_{1,2} = -2 \pm \sqrt{4 - 4} = -2$. So $k_1 = k_2$, the point is an umbilic, and $W_{\mathbf{p}} = -2I$.
:::

::: answer chk:gcv-graphs
1. The gradient of $h$ is $\mathbf{0}$ at the origin, and its Hessian matrix has the rows $(2, 1)$ and $(1, 4)$. By @prop:gcv-graph, $K = 8 - 1 = 7$ and $H = (2 + 4)/2 = 3$. Since $K > 0$ and $H > 0$, by @thm:gcv-local-shape the graph lies above its tangent plane $z = 0$ near the origin, on the side of the upward normal.
2. The gradient $(\cos x\sin y, \ \sin x\cos y)$ is $\mathbf{0}$ at both points. At $(\pi/2, \pi/2)$ the Hessian matrix is $-I$, so $K = 1$, and the graph has a top there. At $(0, 0)$ it has the rows $(0, 1)$ and $(1, 0)$, so $K = -1$, and the graph has a saddle there.
:::

::: answer chk:gcv-revolution
1. The cap has $\varphi(v) = \cos v$ for $v_0 \le v \le \pi/2$. By @eq:gcv-revolution-total its total curvature is $-2\pi\big(-\sin(\pi/2) + \sin v_0\big) = 2\pi(1 - \sin v_0)$. This is its area in @ex:ffm-cap, since $K = 1$.
2. The function $x \mapsto 0.5x/(1.2 + 0.5x)$ increases, so $K$ is largest where $\sin s = 1$, at $s = \pi/2$, on the widest circle of the bulge. There $K = 0.5/1.7 \approx 0.294$.
:::

::: answer chk:gcv-area-ratio
1. The sphere of radius $2$ has $K = 1/4$. By @thm:gcv-area-ratio and @lem:gcv-normal-cross the Gauss image has the area $\iint K\,dA = 0.1/4 = 0.025$.
2. By the proof of @prop:gcv-torus-total the total curvature is $\int_0^{2\pi}\!\int_0^{\pi/2}\cos v\,dv\,du = 2\pi$. The outward normal at $\mathbf{x}(u, v)$ is $(\cos v\cos u, \ \cos v\sin u, \ \sin v)$. For $0 \le v \le \pi/2$ these points fill the upper half of $S^2$ once, with the area $2\pi$.
:::

::: answer chk:gcv-compact
1. The farthest points are $(\pm a, 0, 0)$, with $r = a$, and @thm:gcv-compact-elliptic gives $K \ge 1/a^2$. The formula gives $K = a^2/(b^2c^2)$, and $a^2/(b^2c^2) \ge 1/a^2$ because $a^4 > b^2c^2$.
2. The farthest points are those of the outer equator $v = 0$, with $r = A + R$. There @eq:gcv-torus gives $K = 1/(R(A + R))$, and this is larger than $1/(A + R)^2$ because $R < A + R$.
:::

::: answer chk:gcv-parallel
1. The cylinder has $k_1 = -1/r$ and $k_2 = 0$, so $K = 0$ and $H = -1/(2r)$. By @eq:gcv-parallel, $K^t = 0$ and $H^t = H/(1 - 2Ht) = -1/(2(r + t))$ for $t > -r$. The parallel surface is the cylinder of radius $r + t$ on the same axis.
2. With $\iint H\,dA = -4\pi r$ and $\iint K\,dA = 4\pi$, @eq:gcv-steiner-volume gives $V(t) = 4\pi r^2t + 4\pi rt^2 + \frac{4\pi}{3}t^3 = \frac{4\pi}{3}\big((r + t)^3 - r^3\big)$. This is the volume of the shell for all $t > 0$, since the normal lines of the sphere do not meet outside it.
:::

::: answer chk:gcv-discrete
1. Four equilateral triangles meet at each vertex, so $D_i = 2\pi - 4\pi/3 = 2\pi/3$. The sum over the six vertices is $4\pi$.
2. The six angles at the centre are $\pi/3$, so $D_i = 0$. All angles of the triangles are $\pi/3$, so each edge has the weight $\frac12(\cot\frac\pi3 + \cot\frac\pi3) = 1/\sqrt3$. Then $\mathbf{L}_i = \frac{1}{\sqrt3}\sum_j(\mathbf{x}_j - \mathbf{x}_i)$, and this is $\mathbf{0}$ because the six outer vertices of a regular hexagon have the centre $\mathbf{x}_i$ as their mean.
:::

## Exercises

::: solution exr:gcv-ellipsoid-vertices
1. Write $h = c\sqrt{1 - s}$ with $s = x^2/a^2 + y^2/b^2$. At the origin $h_x = h_y = 0$, $h_{xx} = -c/a^2$, $h_{yy} = -c/b^2$ and $h_{xy} = 0$.
2. The upward normal is the outward one at $(0, 0, c)$. By @prop:gcv-graph, $K = c^2/(a^2b^2)$ and $H = -\frac{c}{2}\big(\frac{1}{a^2} + \frac{1}{b^2}\big)$. The reflection $z \mapsto -z$ maps the ellipsoid to itself and outward normals to outward normals, so $(0, 0, -c)$ has the same values. By the same argument with the axes exchanged, $(\pm a, 0, 0)$ has $K = a^2/(b^2c^2)$ and $H = -\frac{a}{2}\big(\frac{1}{b^2} + \frac{1}{c^2}\big)$, and $(0, \pm b, 0)$ has $K = b^2/(a^2c^2)$ and $H = -\frac{b}{2}\big(\frac{1}{a^2} + \frac{1}{c^2}\big)$.
:::

::: solution exr:gcv-hyperbolic-paraboloid
1. Here $h_x = y$, $h_y = x$, $h_{xx} = h_{yy} = 0$ and $h_{xy} = 1$, and $w^2 = 1 + x^2 + y^2$. By @eq:gcv-graph, $K = -1/w^4$ and $H = -2xy/(2w^3) = -xy/w^3$.
2. $\lvert K \rvert = 1/(1 + x^2 + y^2)^2$ is largest at the origin, where it is $1$, and it tends to $0$ as $x^2 + y^2 \to \infty$. Far from the origin the surface is close to its asymptotic lines.
:::

::: solution exr:gcv-cylinder-mean
1. $\mathbf{x}_u = (-r\sin u, r\cos u, 0)$ and $\mathbf{x}_v = (0, 0, 1)$, so $E = r^2$, $F = 0$, $G = 1$, and the chart normal $(\cos u, \sin u, 0)$ points outward. $\mathbf{x}_{uu} = (-r\cos u, -r\sin u, 0)$ and $\mathbf{x}_{uv} = \mathbf{x}_{vv} = \mathbf{0}$ give $e = -r$, $f = g = 0$. By @eq:gcv-formulas, $K = 0$ and $H = -r/(2r^2) = -1/(2r)$.
2. Let $D = \sqrt{a^2\sin^2 u + b^2\cos^2 u}$. Then $\mathbf{x}_u \times \mathbf{x}_v = (b\cos u, a\sin u, 0)$ has the length $D$, $E = D^2$, $F = 0$, $G = 1$, and $e = \langle (-a\cos u, -b\sin u, 0), \mathbf{N} \rangle = -ab/D$, $f = g = 0$. So $K = 0$ and $H = e/(2E) = -ab/(2D^3)$. The ellipse $(a\cos u, b\sin u)$ has the curvature $ab/D^3$, so $H$ is minus half the curvature of the cross section, as for the circle.
:::

::: solution exr:gcv-catenoid-helicoid
1. $\mathbf{x}_u \times \mathbf{x}_v = \cosh v\,(\cos u, \sin u, -\sinh v)$, so $\mathbf{N} = (\cos u, \sin u, -\sinh v)/\cosh v$. With $\mathbf{x}_{uu} = (-\cosh v\cos u, -\cosh v\sin u, 0)$, $\mathbf{x}_{uv} = (-\sinh v\sin u, \sinh v\cos u, 0)$ and $\mathbf{x}_{vv} = (\cosh v\cos u, \cosh v\sin u, 0)$ we get $e = -1$, $f = 0$, $g = 1$. With $E = G = \cosh^2 v$ and $F = 0$, @eq:gcv-formulas gives $K = -1/\cosh^4 v$ and $H = (-\cosh^2 v + \cosh^2 v)/(2\cosh^4 v) = 0$.
2. $\mathbf{y}_u = (-w\sin u, w\cos u, 1)$ and $\mathbf{y}_w = (\cos u, \sin u, 0)$ give $E = 1 + w^2$, $F = 0$, $G = 1$ and $\mathbf{y}_u \times \mathbf{y}_w = (-\sin u, \cos u, -w)$. Then $e = 0$, $f = 1/\sqrt{1 + w^2}$ and $g = 0$. So $K = -f^2/(EG) = -1/(1 + w^2)^2$ and $H = (eG - 2fF + gE)/(2EG) = 0$.
3. At $w = \sinh v$, $1 + w^2 = \cosh^2 v$, so the helicoid has $K = -1/\cosh^4 v$ at $\mathbf{y}(u, \sinh v)$, the value of the catenoid at $\mathbf{x}(u, v)$. The two surfaces are locally isometric by @prop:ffm-helicoid-catenoid, but the catenoid is a surface of revolution and the helicoid is ruled. Chapter 7 proves that a local isometry keeps $K$.
:::

::: solution exr:gcv-level-set
1. On $S$ near $\mathbf{p}$, $F(x, y, h(x, y)) = c$. The derivative in $x$ is $F_x + F_zh_x = 0$, and $F_x = 0$ at $\mathbf{p}$, so $h_x = 0$; in the same way $h_y = 0$. The second derivative in $x$ is $F_{xx} + 2F_{xz}h_x + F_{zz}h_x^2 + F_zh_{xx} = 0$, so $h_{xx} = -F_{xx}/F_z$ at $\mathbf{p}$. The mixed and the $y$ derivatives are the same.
2. By @prop:gcv-graph at the critical point, $K = h_{xx}h_{yy} - h_{xy}^2 = (F_{xx}F_{yy} - F_{xy}^2)/F_z^2$. The right side of the formula is $F_z^2$ times the $(3, 3)$ entry of the adjugate, which is $F_{xx}F_{yy} - F_{xy}^2$, divided by $F_z^4$. So both are equal. Let $G(\mathbf{y}) = F(Q\mathbf{y})$ for a rotation $Q$. Then $\nabla G = Q^{\mathsf T}\nabla F$ and $D^2G = Q^{\mathsf T}(D^2F)Q$, and $\operatorname{adj}(Q^{\mathsf T}D^2F\,Q) = Q^{\mathsf T}(\operatorname{adj}D^2F)\,Q$ since $\operatorname{adj}Q = Q^{-1} = Q^{\mathsf T}$. So the numerator and $\lVert \nabla F \rVert$ do not change, and $K$ is a property of $S$. So the formula holds in all axes.
3. $\nabla F = 2(x/a^2, y/b^2, z/c^2)$ and $D^2F = \operatorname{diag}(2/a^2, 2/b^2, 2/c^2)$, with the adjugate $4\operatorname{diag}(1/(b^2c^2), 1/(a^2c^2), 1/(a^2b^2))$. The numerator is $\frac{16}{a^2b^2c^2}\big(\frac{x^2}{a^2} + \frac{y^2}{b^2} + \frac{z^2}{c^2}\big) = \frac{16}{a^2b^2c^2}$ on $S$, and the denominator is $16\big(x^2/a^4 + y^2/b^4 + z^2/c^4\big)^2$.
:::

::: solution exr:gcv-torus-regions
1. $K = c/(R(A + Rc))$ with $c = \cos v$, and $\frac{d}{dc}\frac{c}{A + Rc} = \frac{A}{(A + Rc)^2} > 0$. So $K$ is largest at $v = 0$, the outer equator, with $K = 1/(R(A + R))$, and smallest at $v = \pi$, the inner equator, with $K = -1/(R(A - R))$.
2. By @eq:gcv-torus, $H = 0$ when $\cos v = -A/(2R)$. This has a solution exactly when $A/(2R) \le 1$. Then the points are the two circles $v = \pm\arccos(-A/(2R))$ on the inner half, which are one circle, the inner equator, when $A = 2R$.
3. $\int_0^{2\pi}\!\int_0^{\pi/2}\cos v\,dv\,du = 2\pi$, by the proof of @prop:gcv-torus-total.
:::

::: solution exr:gcv-revolution-flat
1. $K = 0$ means $\varphi'' = 0$, so $\varphi(v) = \alpha v + \beta$ with $\lvert\alpha\rvert \le 1$, and $\psi' = \pm\sqrt{1 - \alpha^2}$ is constant. If $\alpha = 0$, $\varphi$ is constant and the surface is a cylinder. If $\lvert\alpha\rvert = 1$, $\psi$ is constant and the surface is a piece of a plane $z = \psi$. Otherwise the profile is a segment of a line that meets the axis at an angle in $(0, \pi/2)$, and the surface is a piece of a cone.
2. With $\varphi'' = \psi'' = 0$, @eq:gcv-revolution gives $H = -\psi'/(2\varphi)$, and $\psi' \ne 0$ on a cone.
3. $\varphi' = \alpha$ at both ends, so $-2\pi(\alpha - \alpha) = 0$.
:::

::: solution exr:gcv-polyhedron-corners
1. Three squares meet at a corner of a cube, so $D = 2\pi - 3\pi/2 = \pi/2$. Three equilateral triangles meet at a corner of a tetrahedron, so $D = 2\pi - \pi = \pi$.
2. Each corner of the prism has one triangle and two squares, so $D = 2\pi - \pi/3 - \pi = 2\pi/3$.
3. $8 \cdot \pi/2 = 4 \cdot \pi = 6 \cdot 2\pi/3 = 4\pi$. Chapter 10 proves that the sum is $4\pi$ for each convex polyhedron.
:::

::: solution exr:gcv-area-ratio-proof
1. Let the matrix $M^{-1}B$ of @eq:gmap-matrix have the columns $(a, c)$ and $(b, d)$, so $W\mathbf{x}_u = a\mathbf{x}_u + c\mathbf{x}_v$ and $W\mathbf{x}_v = b\mathbf{x}_u + d\mathbf{x}_v$. Then $\mathbf{N}_u \times \mathbf{N}_v = (a\mathbf{x}_u + c\mathbf{x}_v) \times (b\mathbf{x}_u + d\mathbf{x}_v) = (ad - bc)\,\mathbf{x}_u \times \mathbf{x}_v$, and $ad - bc = \det W = K$.
2. The unit normal of $S^2$ at $\mathbf{N}$ is $\mathbf{N}$. So by part 1 the signed area of $\mathbf{N}(R_n)$ is $\iint_{Q_n} \langle \mathbf{N}_u \times \mathbf{N}_v, \mathbf{N} \rangle\,du\,dv = \iint_{Q_n} K\sqrt{EG - F^2}\,du\,dv$, when $\mathbf{N}$ is one to one on $R_n$. The ratio to $\iint_{Q_n}\sqrt{EG - F^2}\,du\,dv$ lies between the smallest and the largest value of $K$ on $R_n$, and both tend to $K(\mathbf{p})$ by continuity.
3. $\lVert \mathbf{N}_u \times \mathbf{N}_v \rVert = \lvert K \rvert\sqrt{EG - F^2}$, so the quotient lies between $0$ and the largest value of $\lvert K \rvert$ on $R_n$, which tends to $\lvert K(\mathbf{p}) \rvert = 0$. The integral is at least the area of $\mathbf{N}(R_n)$, so this area divided by $A(R_n)$ tends to $0$.
:::

::: solution exr:gcv-local-shape-proof
1. $f_u = \langle \mathbf{x}_u, \mathbf{N}(\mathbf{p}) \rangle$ and $f_v = \langle \mathbf{x}_v, \mathbf{N}(\mathbf{p}) \rangle$ are $0$ at $(u_0, v_0)$. The second derivatives are $\langle \mathbf{x}_{uu}, \mathbf{N}(\mathbf{p}) \rangle$ and so on, which at $(u_0, v_0)$ are $e$, $f$ and $g$.
2. $\det B = \det M \det(M^{-1}B) = (EG - F^2)\,K(\mathbf{p})$. If $K(\mathbf{p}) > 0$, then $eg > f^2 \ge 0$, so $B$ is definite, positive when $e > 0$ and negative when $e < 0$. The eigenvalues of $M^{-1}B$ are those of $M^{-1/2}BM^{-1/2}$, which is definite of the same sign as $B$. So $2H = k_1 + k_2$ has the sign of $e$.
3. If $K(\mathbf{p}) > 0$ and $H(\mathbf{p}) > 0$, $f$ has a strict local minimum by @thm:second-derivative-test-rn. So near $(u_0, v_0)$, $f > 0$ except at $(u_0, v_0)$, and these points lie on the side of $P$ to which $\mathbf{N}(\mathbf{p})$ points. The chart maps a neighbourhood of $(u_0, v_0)$ onto a neighbourhood of $\mathbf{p}$ in $S$. The case $H(\mathbf{p}) < 0$ is the same with a maximum. If $K(\mathbf{p}) < 0$, $\det B < 0$, so $(u_0, v_0)$ is a saddle point of $f$, and $f$ takes both signs near it.
:::

::: solution exr:gcv-total-at-least
1. The differential of $\mathbf{N}$ at $\mathbf{p}$ is $-W_{\mathbf{p}}$, with the determinant $K(\mathbf{p}) \ne 0$. By the inverse function theorem in charts, @thm:rsf-inverse-function, $\mathbf{N}$ is a diffeomorphism near $\mathbf{p}$.
2. By part 1 each point of $\mathbf{N}(S)$ has a neighbourhood in $\mathbf{N}(S)$, so $\mathbf{N}(S)$ is open. It is the continuous image of a compact set, so it is compact and closed. Since $S^2$ is connected and $\mathbf{N}(S)$ is not empty, $\mathbf{N}(S) = S^2$.
3. Each point has a neighbourhood on which $\mathbf{N}$ is one to one, and by compactness finitely many of them cover $S$. Cut $S$ along curves into pieces $R_1, \ldots, R_m$, each inside one of these neighbourhoods. By @thm:change-of-variables and part 1 of @exr:gcv-area-ratio-proof, $\iint_{R_k} K\,dA$ is the area of $\mathbf{N}(R_k)$. The sets $\mathbf{N}(R_k)$ cover $S^2$, so the sum of their areas is at least $4\pi$.
4. By @prop:gcv-graph, $K = 4/(1 + 4x^2 + 4y^2)^2 > 0$. The normal $(-2x, -2y, 1)/w$ determines $(x, y)$, so $\mathbf{N}$ is one to one, and its image is the open upper half of $S^2$. So the total curvature is $2\pi$. Here part 2 fails: the paraboloid is not compact, and its Gauss image is not closed.
:::

::: solution exr:gcv-steiner-polyhedron
1. Each point $\mathbf{q}$ of $P_t$ outside $P$ has one nearest point $\mathbf{q}'$ in $P$, since $P$ is convex. If $\mathbf{q}'$ is inside a face, $\mathbf{q}$ lies in the prism over this face. If $\mathbf{q}'$ is inside an edge, $\mathbf{q} - \mathbf{q}'$ is orthogonal to the edge and lies between the normals of the two faces, so $\mathbf{q}$ lies in the wedge. If $\mathbf{q}'$ is a corner, $\mathbf{q}$ lies in the ball of radius $t$ about it, inside the cone of directions that make an obtuse or right angle with all edges from the corner.
2. The normals of the two faces at $e$ make the angle $\pi - \beta_e$. The wedge is the part of the cylinder of radius $t$ and length $\ell_e$ between them, with the volume $\frac{\pi - \beta_e}{2\pi}\,\pi t^2\ell_e$.
3. Up to a set of volume $0$, each direction $\mathbf{d}$ lies in the cone of part 1 of exactly one corner. It is the corner where the function $\langle \mathbf{x}, \mathbf{d} \rangle$ on $P$ has its largest value. So the corner pieces, moved to one centre, fill a ball of radius $t$ with the volume $\frac{4\pi}{3}t^3$. The sum of the volumes of $P$, the prisms, the wedges and the corner pieces is the formula.
4. The unit cube has $V = 1$, $A = 6$, and twelve edges of length $1$ with $\beta_e = \pi/2$. So $\operatorname{vol}(P_t) = 1 + 6t + 3\pi t^2 + \frac{4\pi}{3}t^3$. In @eq:gcv-steiner-volume the coefficient $-\iint H\,dA$ of $t^2$ becomes $\frac12\sum_e\ell_e(\pi - \beta_e)$: the mean curvature of a polyhedron is on its edges. The total curvature $4\pi$ is on its corners, where each corner has the area $D_i$ of its piece of the unit sphere.
:::

::: solution exr:gcv-gauss1827
1. With $t = h_x$, $u = h_y$, $T = h_{xx}$, $U = h_{xy}$, $V = h_{yy}$, @eq:gcv-graph gives $K = (TV - U^2)/(1 + t^2 + u^2)^2$, which is Gauss's $k$.
2. A similar position means that $\mathbf{N}$ keeps the orientation of a small figure, and an inverse one that it reverses it. By @lem:gcv-normal-cross, $\mathbf{N}_u \times \mathbf{N}_v = K\,\mathbf{x}_u \times \mathbf{x}_v$, so the orientation is kept where $K > 0$ and reversed where $K < 0$. If $\mathbf{N}$ is replaced by $-\mathbf{N}$, the image figure goes to its antipodal figure, and $(-\mathbf{N})_u \times (-\mathbf{N})_v = \mathbf{N}_u \times \mathbf{N}_v$. The orientation of the image and of the surface change together, so the sign is the same.
3. At the origin $t = u = U = 0$. The section by the $xz$-plane is the curve $z = \frac12 Tx^2 + \cdots$, with the curvature $T$ at $x = 0$ and the radius $1/T$; the $yz$-plane gives $V$ and $1/V$. Since $U = 0$ and $M = I$ there, $B = \operatorname{diag}(T, V)$ is the matrix of $W$, so $T$ and $V$ are the principal curvatures and $k = TV$.
:::

::: solution exr:gcv-steiner1840
1. With $k_i = -1/r_i$, $(1 + h/r)(1 + h/r_1) = (1 - hk_1)(1 - hk_2) = 1 - 2Hh + Kh^2$, the factor of @eq:gcv-parallel-area at the distance $h$.
2. The cube has twelve edges of length $1$ with the exterior angle $\pi/2$, so $k = 6\pi$. Its eight corners have the polar solid angles $4\pi/8 = \pi/2$, so $e = 4\pi$, and $B = 6 + 6\pi h + 4\pi h^2$. This is the derivative of $1 + 6h + 3\pi h^2 + \frac{4\pi}{3}h^3$, the volume of @exr:gcv-steiner-polyhedron.
3. $H = 0$ gives $A(S^h) = A(S) + h^2\iint K\,dA$ by @eq:gcv-steiner-area, while the parallel surfaces are regular. Since $K = -k_1^2 \le 0$, $A(S^h) \le A(S)$, so $S$ has the largest area among its parallel surfaces. The formula is even in $h$, so the areas at $h$ and $-h$ are equal.
:::

::: solution exr:gcv-meyer2003
1. Let $O$ be the centre of the circumscribed circle, inside the triangle since no angle is obtuse. The Voronoi cell of $P$ is the quadrilateral with the corners $P$, the midpoint of $PQ$, $O$ and the midpoint of $PR$. The angle $POQ$ is $2\angle R$, so $O$ has the distance $\frac12\lVert PQ \rVert\cot\angle R$ from $PQ$, and the triangle $P$, midpoint, $O$ has the area $\frac18\lVert PQ \rVert^2\cot\angle R$. The cells of the three vertices fill the triangle, and the sum of their areas is $\frac14(a^2\cot\alpha + b^2\cot\beta + c^2\cot\gamma)$. By the cosine rule, $\cot\alpha = (b^2 + c^2 - a^2)/(4\,\mathrm{area})$, and Heron's formula $16\,\mathrm{area}^2 = 2(a^2b^2 + b^2c^2 + c^2a^2) - a^4 - b^4 - c^4$ gives the identity.
2. With the side $s$ and $\cot\frac\pi3 = 1/\sqrt3$, the cell has the area $\frac18 \cdot 2s^2/\sqrt3 = s^2/(4\sqrt3)$. The triangle has $\sqrt3 s^2/4 = 3s^2/(4\sqrt3)$.
3. Five triangles meet at a vertex, so $D_i = 2\pi - 5\pi/3 = \pi/3 \approx 1.0472$. The edge is $4/\sqrt{10 + 2\sqrt5} \approx 1.05146$, so a face has the area $0.47873$ and $A_i = 5 \cdot 0.47873/3 \approx 0.79788$. Then $D_i/A_i \approx 1.3125$, about $31\%$ more than $K = 1$, because the $20$ flat faces have less area than the sphere. The sum is $12 \cdot \pi/3 = 4\pi$, exactly as for the sphere.
:::

::: solution exr:gcv-torus-mesh-compute
1. The table of @sec:gcv-discrete comes out again, with errors that fall by a factor of about $4$ when $n$ doubles. On each mesh the largest error in $K$ is on the inner equator $v = \pi$, where $\lvert K \rvert$ is largest.
2. The vertices with four triangles have the largest error $0.521$ for $n = 32$, $64$ and $128$. The vertices with eight triangles have $0.28$, $0.265$ and $0.262$. Neither goes to $0$.
3. The largest errors are $0.0171$, $0.00441$ and $0.00111$, the same as on the regular mesh. The sums $D_i + D_j$ and $A_i + A_j$ are parts of the total curvature and of the area of a small region. The alternating mesh assigns too much of the curvature of the region to one kind of vertex and too little to the other, but it loses none. So the discrete curvature is right on average and wrong at single vertices, and the total over the torus stays $0$ on all meshes.
:::

::: solution exr:gcv-lean
Expand the determinant of the $2 \times 2$ matrix with entries $1 - ta$, $-tb$, $-tc$, $1 - td$ and compare with $1 - t(a + d) + t^2(ad - bc)$. For the second part, $(H + s)(H - s) = H^2 - s^2$ and $s^2 = H^2 - K$ by `Real.sq_sqrt`, since $H^2 - K \ge 0$.

```lean
example (a b c d t H K : ℝ) (hK : K ≤ H ^ 2) :
    Matrix.det (1 - t • !![a, b; c, d])
        = 1 - t * Matrix.trace !![a, b; c, d] + t ^ 2 * Matrix.det !![a, b; c, d] ∧
      (H + Real.sqrt (H ^ 2 - K)) * (H - Real.sqrt (H ^ 2 - K)) = K := by
  constructor
  · rw [Matrix.det_fin_two, Matrix.trace_fin_two, Matrix.det_fin_two_of]
    simp
    ring
  · have h := Real.sq_sqrt (sub_nonneg.mpr hK)
    linear_combination (-1 : ℝ) * h
```
:::
