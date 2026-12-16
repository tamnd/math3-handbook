---
title: Solutions
---

## Check yourself

::: answer chk:gmap-gauss-map
1. The plane is the zero set of $z - 2x + y$, with the gradient $(-2, 1, 1)$. So $\mathbf{N} = (-2, 1, 1)/\sqrt6$ at all points, and the image of the Gauss map is this one point.
2. At the points with $x^2 + y^2 = 3$ the normal $(-x, -y, 1)/\sqrt{1 + x^2 + y^2}$ has the $z$-coordinate $1/2$. So the image is the circle $z = 1/2$ of $S^2$, at the angle $60^\circ$ from the north pole.
:::

::: answer chk:gmap-shape-operator
1. The gradient of $h = 3x^2 - xy + y^2$ is $\mathbf{0}$ at the origin, so @prop:gmap-height applies, and $B$ is the Hessian matrix. So $e = 6$, $f = -1$, $g = 2$.
2. The chart $r\,\mathbf{x}$ has the same unit normal as $\mathbf{x}$ and the derivatives $r\,\mathbf{x}_\theta$, $r\,\mathbf{x}_\varphi$. So $E = r^2\cos^2\varphi$, $F = 0$, $G = r^2$, and by @ex:gmap-forms $e = -r\cos^2\varphi$, $f = 0$, $g = -r$. This is $B = -M/r$.
:::

::: answer chk:gmap-normal-curvature
1. The helix has $\boldsymbol{\alpha}'' = (-r\cos t, -r\sin t, 0)$ and the speed $\sqrt{r^2 + c^2}$, and the outward normal is $(\cos t, \sin t, 0)$. So $k_n = \langle \boldsymbol{\alpha}'', \mathbf{N} \rangle/(r^2 + c^2) = -r/(r^2 + c^2)$.
2. The unit sphere has $k_n = \pm 1$ in all directions, so $2\lvert\cos\theta\rvert = 1$ and $\theta = 60^\circ$ or $120^\circ$. The osculating plane contains $\mathbf{n}$, and $\mathbf{n}$ makes the angle $60^\circ$ with the normal line.
:::

::: answer chk:gmap-principal
1. $k_n = 3\cos^2 60^\circ + \sin^2 60^\circ = 3/4 + 3/4 = 3/2$. The equation $3\cos^2\theta + \sin^2\theta = 2$ gives $\cos^2\theta = 1/2$, so the directions are at $\pm 45^\circ$ from $\mathbf{e}_1$.
2. By Euler's formula $k_n(\theta) = m + a\cos 2\theta$ with $a = (k_1 - k_2)/2 \ge 0$. If $a > 0$, the function $\cos 2\theta$ takes each value at most at two values of $\theta$ in $[0, \pi)$, so $k_n$ cannot be equal in three different directions. So $a = 0$ and $k_1 = k_2$.
:::

::: answer chk:gmap-lines
1. By @prop:gmap-asymptotic, $\tan^2\theta_0 = 3$, so the asymptotic directions are at $\pm 60^\circ$ from $\mathbf{e}_1$.
2. By @exr:gmap-graph the sign of $k_1k_2$ is the sign of $h_{xx}h_{yy} - h_{xy}^2 = 2 \cdot 6y - 0 = 12y$. So the points with $y > 0$ are elliptic and those with $y < 0$ are hyperbolic. On the line $y = 0$ the matrix $B$ has the entry $e = 2/w \ne 0$, so these points are parabolic, and there is no planar point.
:::

::: answer chk:gmap-coordinates
1. By @ex:gmap-forms, $E = r^2$, $F = 0$, $G = 1$ and $e = -r$, $f = g = 0$. So @eq:gmap-principal-equation is $r^2k^2 + rk = 0$, with the roots $k = 0$ and $k = -1/r$.
2. By @eq:gmap-torus the parallel has $-\cos v/(A + R\cos v)$ and the meridian $-1/R$. They are equal when $R\cos v = A + R\cos v$, that is $A = 0$. Since $A > 0$, they are never equal, and the torus has no umbilics.
:::

## Exercises

::: solution exr:gmap-cylinder
1. The normal at $(x, y, z)$ is orthogonal to the rulings and to the circles, so it is the unit vector $(x, y, 0)/r$, pointing out. Its image is the set of $(\cos u, \sin u, 0)$, the equator.
2. Along the circle the normal turns with the point: $d\mathbf{N}_{\mathbf{p}}((-y, x, 0)/r) = (-y, x, 0)/r^2$. Along the ruling the normal is constant, so $d\mathbf{N}_{\mathbf{p}}(0, 0, 1) = \mathbf{0}$. The image of $d\mathbf{N}_{\mathbf{p}}$ is a line, so its rank is $1$.
3. $W = -d\mathbf{N}$ has the eigenvalue $-1/r$ on the parallel and $0$ on the ruling. So $k_1 = 0$ along the ruling, $k_2 = -1/r$ along the parallel, and by Euler's formula $k_n = -\cos^2\theta/r$ at the angle $\theta$ from the parallel.
:::

::: solution exr:gmap-graph
1. $\mathbf{x}_u = (1, 0, h_u)$ and $\mathbf{x}_v = (0, 1, h_v)$ give $\mathbf{x}_u \times \mathbf{x}_v = (-h_u, -h_v, 1)$, with the length $w$. The second derivatives $(0, 0, h_{uu})$, $(0, 0, h_{uv})$, $(0, 0, h_{vv})$ give $e$, $f$, $g$ by @eq:gmap-efg.
2. By @eq:gmap-det-trace, $k_1k_2 = (eg - f^2)/(EG - F^2)$. Here $eg - f^2 = (h_{uu}h_{vv} - h_{uv}^2)/w^2$, and $EG - F^2 = \lVert \mathbf{x}_u \times \mathbf{x}_v \rVert^2 = w^2$ by @eq:ffm-gram.
3. Where $\nabla h = \mathbf{0}$ we have $w = 1$, so $B$ is the matrix of second derivatives of $h$.
:::

::: solution exr:gmap-sphere-radius
1. The vector $\mathbf{p} - \mathbf{c}$ is orthogonal to $S$ at $\mathbf{p}$ and has the length $r$, so $\mathbf{N}(\mathbf{p}) = (\mathbf{p} - \mathbf{c})/r$. This is the restriction of an affine map, so $d\mathbf{N}_{\mathbf{p}} = \frac{1}{r}\,\mathrm{id}$ and $W_{\mathbf{p}} = -\frac{1}{r}\,\mathrm{id}$. Every vector is an eigenvector with the eigenvalue $-1/r$.
2. By @eq:gmap-kn, $\kappa\cos\theta = -1/r$, so $\kappa = 1/(r\lvert\cos\theta\rvert) \ge 1/r$. A circle on $S$ has $\kappa = 1/r$ when $\lvert\cos\theta\rvert = 1$, that is when its plane contains the normal line, which passes through $\mathbf{c}$. These are the great circles.
:::

::: solution exr:gmap-torus-meridian
1. The meridian $u = u_0$ is the circle of radius $R$ about the point $A(\cos u_0, \sin u_0, 0)$, in the plane of the $z$-axis and this point. Its principal normal points to the centre, so $\mathbf{n} = -\mathbf{N}$ and $\theta = \pi$. So $k_n = \kappa\cos\theta = -1/R$.
2. The parallel $v = v_0$ is a circle of radius $A + R\cos v_0$ about the point $(0, 0, R\sin v_0)$, and $\mathbf{n} = -(\cos u, \sin u, 0)$. So $\cos\theta = \langle \mathbf{n}, \mathbf{N} \rangle = -\cos v_0$ and $k_n = -\cos v_0/(A + R\cos v_0)$. This is $e/E$ in @eq:gmap-torus.
3. The normal curvature of the parallel is $0$ exactly when $\cos v_0 = 0$. So the top circle $v = \pi/2$ and the bottom circle $v = -\pi/2$ are asymptotic curves.
:::

::: solution exr:gmap-hyperbolic-paraboloid
1. At the origin $\nabla h = \mathbf{0}$ and the Hessian matrix is $\begin{pmatrix} 2 & 0 \\ 0 & -2 \end{pmatrix}$. So $k_1 = 2$ along the $x$-axis and $k_2 = -2$ along the $y$-axis, and by @prop:gmap-asymptotic the asymptotic directions are $(1, \pm 1, 0)/\sqrt2$.
2. By @exr:gmap-graph, $e = 2/w$, $f = 0$, $g = -2/w$. So @eq:gmap-asymptotic-equation is $u'^2 - v'^2 = 0$, that is $u' = v'$ or $u' = -v'$. The solutions are the curves with $u - v$ or $u + v$ constant.
3. On the curve $x - y = c$ we have $z = (x - y)(x + y) = c(x + y)$. With $y = t$ it is $(t + c, \ t, \ c(2t + c))$, which is linear in $t$, so it is a line. The curves $x + y = c$ are lines in the same way. Through each point $(x_0, y_0, z_0)$ pass the line with $c = x_0 - y_0$ and the line with $c = x_0 + y_0$.
:::

::: solution exr:gmap-all-parabolic
1. By @exr:gmap-graph, $e = h''/w \ne 0$ and $f = g = 0$. So $eg - f^2 = 0$ and $B \ne 0$, and every point is parabolic.
2. $\mathbf{x}_u = v(-\sin u, \cos u, 0)$ and $\mathbf{x}_v = (\cos u, \sin u, 1)$ give $\mathbf{x}_u \times \mathbf{x}_v = v(\cos u, \sin u, -1)$, with the length $v\sqrt2$. The second derivatives are $\mathbf{x}_{uu} = -v(\cos u, \sin u, 0)$, $\mathbf{x}_{uv} = (-\sin u, \cos u, 0)$ and $\mathbf{x}_{vv} = \mathbf{0}$. So $e = -v/\sqrt2$ and $f = g = 0$, and every point is parabolic.
3. In both cases @eq:gmap-asymptotic-equation is $e\,u'^2 = 0$ with $e \ne 0$, so $u$ is constant. The asymptotic curves are the lines $v \mapsto (u_0, v, h(u_0))$ and the rulings $v \mapsto v(\cos u_0, \sin u_0, 1)$ of the cone.
:::

::: solution exr:gmap-meusnier-circle
1. The plane is not tangent to $S$, so it cuts $S$ in a circle through $\mathbf{p}$ with the tangent $\mathbf{T}$. The plane of the circle contains $\mathbf{n}$, so $\mathbf{n}$ makes the angle $\theta$ with $\mathbf{N}$ or with $-\mathbf{N}$. By @thm:gmap-meusnier and @exr:gmap-sphere-radius, $\kappa\lvert\cos\theta\rvert = \lvert k_n \rvert = 1$. So the radius is $1/\kappa = \cos\theta$.
2. Let $\boldsymbol{\nu}$ be a unit normal of the plane. The plane makes the angle $\theta$ with $\mathbf{N}(\mathbf{p}) = \mathbf{p}$, so $\lvert\langle \mathbf{p}, \boldsymbol{\nu} \rangle\rvert = \sin\theta$. This is the distance from the centre $\mathbf{0}$ to the plane, and the radius of the circle is $\sqrt{1 - \sin^2\theta} = \cos\theta$.
3. The circle $t \mapsto (\cos\varphi\cos t, \cos\varphi\sin t, \sin\varphi)$ has the radius $\cos\varphi$, so $\kappa = 1/\cos\varphi$, and $\mathbf{n} = -(\cos t, \sin t, 0)$ points to the $z$-axis. The normal is the point itself, so $\cos\theta = \langle \mathbf{n}, \mathbf{N} \rangle = -\cos\varphi$, and $\kappa\cos\theta = -1$.
:::

::: solution exr:gmap-revolution-lines
1. By @ex:gmap-revolution, $F = f = 0$, so by @sec:gmap-coordinates the coordinate curves are lines of curvature. These are the parallels ($v$ constant) and the meridians ($u$ constant).
2. A parallel is asymptotic where its principal curvature $e/E = -\psi'/\varphi$ is $0$, that is where $\psi' = 0$.
3. A meridian is asymptotic on an interval exactly when $g = \varphi''\psi' - \varphi'\psi'' = 0$ there. This is minus the signed curvature of the unit speed profile, and a plane curve with curvature $0$ on an interval is a segment of a line there.
:::

::: solution exr:gmap-umbilical-proof
1. At each point, $W = \lambda\,\mathrm{id}$ for a number $\lambda$, the common principal curvature. So $\mathbf{N}_u = -W(\mathbf{x}_u) = -\lambda\,\mathbf{x}_u$ and $\mathbf{N}_v = -\lambda\,\mathbf{x}_v$. Since $\lambda = -\langle \mathbf{N}_u, \mathbf{x}_u \rangle/E$, it is smooth.
2. We get $\mathbf{N}_{uv} = -\lambda_v\,\mathbf{x}_u - \lambda\,\mathbf{x}_{uv}$ and $\mathbf{N}_{vu} = -\lambda_u\,\mathbf{x}_v - \lambda\,\mathbf{x}_{vu}$. The two left sides are equal, so $\lambda_v\,\mathbf{x}_u = \lambda_u\,\mathbf{x}_v$. Since $\mathbf{x}_u$ and $\mathbf{x}_v$ are linearly independent, $\lambda_u = \lambda_v = 0$, and $\lambda$ is constant on the connected set $U$.
3. If $\lambda = 0$, then $\mathbf{N}$ is a constant $\mathbf{N}_0$, and $\langle \mathbf{x}, \mathbf{N}_0 \rangle$ has the derivatives $\langle \mathbf{x}_u, \mathbf{N}_0 \rangle = \langle \mathbf{x}_v, \mathbf{N}_0 \rangle = 0$. So it is constant, and $\mathbf{x}(U)$ lies in a plane. If $\lambda \ne 0$, then $(\mathbf{x} + \mathbf{N}/\lambda)_u = \mathbf{x}_u - \mathbf{x}_u = \mathbf{0}$, and also in $v$. So $\mathbf{x} + \mathbf{N}/\lambda$ is a point $\mathbf{c}$, and $\lVert \mathbf{x} - \mathbf{c} \rVert = 1/\lvert\lambda\rvert$.
4. A change of the normal changes the sign of $\lambda$ but not $\lvert\lambda\rvert$. By part 2, $\lvert k_1 \rvert$ is constant on a neighbourhood of each point, so it is constant on the connected surface $S$. If it is $0$, the plane through $\mathbf{p}$ orthogonal to $\mathbf{N}(\mathbf{p})$ is locally constant by part 3, so it is the same plane for all $\mathbf{p}$. Otherwise the point $\mathbf{p} + \mathbf{N}(\mathbf{p})/k_1(\mathbf{p})$ does not change with the sign of $\mathbf{N}$, and it is locally constant by part 3. So it is one point $\mathbf{c}$, and $S$ lies on the sphere of radius $1/\lvert k_1 \rvert$ about $\mathbf{c}$.
:::

::: solution exr:gmap-rodrigues-proof
1. By the chain rule, $(\mathbf{N} \circ \boldsymbol{\alpha})'(t) = d\mathbf{N}(\boldsymbol{\alpha}'(t)) = -W(\boldsymbol{\alpha}'(t))$. So the equation $(\mathbf{N} \circ \boldsymbol{\alpha})' = \lambda\boldsymbol{\alpha}'$ says $W(\boldsymbol{\alpha}') = -\lambda\boldsymbol{\alpha}'$. This holds exactly when $\boldsymbol{\alpha}'(t)$ is an eigenvector of $W$, that is a principal direction, with the principal curvature $-\lambda(t)$.
2. By part 1, $(\mathbf{N} \circ \boldsymbol{\alpha})' = -k\boldsymbol{\alpha}'$. So $(\boldsymbol{\alpha} + \mathbf{N}/k)' = \boldsymbol{\alpha}' - \boldsymbol{\alpha}' = \mathbf{0}$, and $\boldsymbol{\alpha} + \mathbf{N}/k$ is a point $\mathbf{c}$. Then $\lVert \boldsymbol{\alpha} - \mathbf{c} \rVert = 1/\lvert k \rvert$.
3. If $\boldsymbol{\alpha}' + s(\mathbf{N} \circ \boldsymbol{\alpha})' = \mathbf{0}$, then $s \ne 0$ since $\boldsymbol{\alpha}' \ne \mathbf{0}$, and $(\mathbf{N} \circ \boldsymbol{\alpha})' = -\boldsymbol{\alpha}'/s$, so $\boldsymbol{\alpha}'$ is principal by part 1. Conversely, if $\boldsymbol{\alpha}'$ is principal with the curvature $k$, then $k \ne 0$ because $(\mathbf{N} \circ \boldsymbol{\alpha})' = -k\boldsymbol{\alpha}' \ne \mathbf{0}$, and $s = 1/k$ works. By Taylor's formula, the difference of the two points is $h(\boldsymbol{\alpha}' + s(\mathbf{N} \circ \boldsymbol{\alpha})')(t) + O(h^2) = O(h^2)$. The common point $\boldsymbol{\alpha}(t) + \mathbf{N}/k$ is the centre of curvature of the normal section.
:::

::: solution exr:gmap-joachimsthal
1. Along $\boldsymbol{\alpha}$, $\langle \mathbf{N}_1, \mathbf{N}_2 \rangle' = \langle \mathbf{N}_1', \mathbf{N}_2 \rangle + \langle \mathbf{N}_1, \mathbf{N}_2' \rangle$. By @thm:gmap-rodrigues, $\mathbf{N}_1' = \lambda_1\boldsymbol{\alpha}'$, and $\boldsymbol{\alpha}'$ is tangent to $S_2$, so the first term is $0$. If $\boldsymbol{\alpha}$ is a line of curvature of $S_2$, then also $\mathbf{N}_2' = \lambda_2\boldsymbol{\alpha}'$, and the second term is $0$. Conversely, if the inner product is constant, then $\langle \mathbf{N}_1, \mathbf{N}_2' \rangle = 0$. Also $\langle \mathbf{N}_2, \mathbf{N}_2' \rangle = 0$, since $\mathbf{N}_2$ has length $1$. So $\mathbf{N}_2'$ is orthogonal to $\mathbf{N}_1$ and $\mathbf{N}_2$, and so is $\boldsymbol{\alpha}'$. The two normals are independent, so $\mathbf{N}_2'$ is a multiple of $\boldsymbol{\alpha}'$, and @thm:gmap-rodrigues finishes the proof.
2. Each curve on a plane or a sphere is a line of curvature of it, by @ex:gmap-forms. So part 1 applies with $S_1$ the plane or the sphere.
3. A horizontal plane meets a surface of revolution in parallels. By the rotation symmetry the angle between the normals is the same at all points of a parallel. Where the plane is transversal, part 2 shows that the parallel is a line of curvature.
:::

::: solution exr:gmap-ellipsoid-umbilics
1. The derivatives of $F(\boldsymbol{\alpha}(t)) = 1$ are $\langle \nabla F, \boldsymbol{\alpha}' \rangle = 0$ and $\boldsymbol{\alpha}'^{\mathsf T} D^2F\,\boldsymbol{\alpha}' + \langle \nabla F, \boldsymbol{\alpha}'' \rangle = 0$, with $D^2F = 2\,\mathrm{diag}(1/a^2, 1/b^2, 1/c^2)$. Divide by $\lVert \nabla F \rVert$. By @thm:gmap-meusnier, $\langle \boldsymbol{\alpha}''(0), \mathbf{N} \rangle = II_{\mathbf{p}}(\mathbf{w})$, so $II_{\mathbf{p}}(\mathbf{w}) = -2Q(\mathbf{w})/\lVert \nabla F(\mathbf{p}) \rVert$.
2. By part 1, $II_{\mathbf{p}}$ is a multiple of $\lVert \mathbf{w} \rVert^2$ exactly when $Q$ is. The quotient $Q(\mathbf{w})/\lVert \mathbf{w} \rVert^2$ on $\mathbb{R}^3$ takes values between $1/a^2$ and $1/c^2$. Each plane through $\mathbf{0}$ meets the plane $w_3 = 0$ and the plane $w_1 = 0$ in nonzero vectors. On the first plane the quotient is at most $1/b^2$, and on the second at least $1/b^2$. If the quotient is constant on $T_{\mathbf{p}}S$, this forces $\mu = 1/b^2$.
3. We have $Q(\mathbf{w}) - \lVert \mathbf{w} \rVert^2/b^2 = \gamma w_3^2 - \beta w_1^2$ with $\beta = 1/b^2 - 1/a^2 > 0$ and $\gamma = 1/c^2 - 1/b^2 > 0$. It is the product $(\sqrt\gamma\,w_3 - \sqrt\beta\,w_1)(\sqrt\gamma\,w_3 + \sqrt\beta\,w_1)$, so it vanishes on the union of two planes through the $y$-axis. A tangent plane on which it vanishes is one of them, so $\nabla F(\mathbf{p})/2 = (x/a^2, y/b^2, z/c^2)$ is a multiple $t(\pm\sqrt\beta, 0, \sqrt\gamma)$. So $y = 0$, $x = \pm a^2 t\sqrt\beta$ and $z = c^2 t\sqrt\gamma$. The equation of $S$ gives $t^2(a^2\beta + c^2\gamma) = 1$, with $a^2\beta + c^2\gamma = (a^2 - c^2)/b^2$. Then $x^2 = a^4\beta b^2/(a^2 - c^2) = a^2(a^2 - b^2)/(a^2 - c^2)$, and in the same way $z^2 = c^2(b^2 - c^2)/(a^2 - c^2)$. Conversely, at these four points $T_{\mathbf{p}}S$ is one of the two planes, and the point is an umbilic.
:::

::: solution exr:gmap-euler1767
1. $k_n = \ell\cos^2\phi + 2m\cos\phi\sin\phi + n\sin^2\phi$. With the double angle formulas this is $L + M\cos 2\phi + N\sin 2\phi$ with $L = (\ell + n)/2$, $M = (\ell - n)/2$, $N = m$.
2. Write $(M, N) = \rho(\cos 2\phi_0, \sin 2\phi_0)$ with $\rho > 0$. Then $k_n = L + \rho\cos(2\phi - 2\phi_0)$, with the largest value at $\phi_0$ and the smallest at $\phi_0 + \pi/2$. For Euler's formula, measure $\phi$ from the section of greatest curvature. Then $1/r = (f + g + (f - g)\cos 2\phi)/(2fg) = \cos^2\phi/g + \sin^2\phi/f$. This is @eq:gmap-euler with $k_1 = 1/g$ and $k_2 = 1/f$.
3. The values of $2\phi$ are $0^\circ$, $120^\circ$, $240^\circ$. The sums of $\cos 2\phi$, of $\sin 2\phi$ and of $\cos 2\phi\sin 2\phi$ over them are $0$, and the sums of $\cos^2 2\phi$ and of $\sin^2 2\phi$ are $3/2$. So $L = (c_0 + c_1 + c_2)/3$, $M = (2c_0 - c_1 - c_2)/3$ and $N = (c_1 - c_2)/\sqrt3$.
:::

::: solution exr:gmap-meusnier1785
1. The oblique plane contains $\mathbf{T}$ and $\mathbf{n}$. Its angle with the tangent plane is the angle between $\mathbf{n}$ and the line of $T_{\mathbf{p}}S$ orthogonal to $\mathbf{T}$, which is $\pi/2 - \theta$ or $\theta - \pi/2$. So $\sin\omega = \lvert\cos\theta\rvert$. By @thm:gmap-meusnier, $\lvert k_n \rvert = \kappa\lvert\cos\theta\rvert$, that is $1/R' = \sin\omega/R$, which is $R = R'\sin\omega$.
2. The normal plane in the direction of the parallel is horizontal, and the section has the minor semi-axis $r$ along the horizontal lines of the oblique plane. The oblique plane makes the angle $\pi/2 - \omega$ with the horizontal plane, so the major semi-axis is $r/\cos(\pi/2 - \omega) = r/\sin\omega$. The point $\mathbf{p}$ is an end of the major axis, since the tangent there is parallel to the minor axis. An ellipse with the semi-axes $\alpha > \beta$ has the curvature $\alpha/\beta^2$ at the end of its major axis, so $R = \beta^2/\alpha = r\sin\omega$. The normal section is the circle of radius $R' = r$, and $R = R'\sin\omega$.
3. This is @thm:gmap-umbilical. The statement leaves out the plane, where both radii are infinite.
:::

::: solution exr:gmap-dupin1813
1. By @prop:gmap-dupin the indicatrix meets the ray of $\mathbf{T}$ at the distance $1/\sqrt{\lvert k_n(\mathbf{T}) \rvert}$. Its square is the radius of curvature $1/\lvert k_n(\mathbf{T}) \rvert$ of the normal section.
2. Conjugacy is symmetric, since $W$ is self-adjoint. For the principal directions $\langle W\mathbf{e}_1, \mathbf{e}_2 \rangle = k_1\langle \mathbf{e}_1, \mathbf{e}_2 \rangle = 0$. An asymptotic direction has $\langle W\mathbf{T}, \mathbf{T} \rangle = II(\mathbf{T}) = 0$.
3. At $\mathbf{p}$ the form $\langle \mathbf{a}, \mathbf{b} \rangle_{II} = \langle W\mathbf{a}, \mathbf{b} \rangle$ is an inner product, since $k_1, k_2 > 0$. The vectors $\mathbf{w}_i/\sqrt{k_n(\mathbf{w}_i)}$ are orthonormal for it, and so are $\mathbf{e}_i/\sqrt{k_i}$. The map $W^{-1}$ is self-adjoint for this inner product, and $\langle W^{-1}\mathbf{a}, \mathbf{a} \rangle_{II} = \lVert \mathbf{a} \rVert^2$. The trace of $W^{-1}$ is the sum of $\langle W^{-1}\mathbf{a}_i, \mathbf{a}_i \rangle_{II}$ over any orthonormal basis $\mathbf{a}_1, \mathbf{a}_2$. With the two bases this gives $1/k_n(\mathbf{w}_1) + 1/k_n(\mathbf{w}_2) = 1/k_1 + 1/k_2$.
:::

::: solution exr:gmap-ellipsoid-compute
1. The largest difference between $k_1k_2$ and $K$ on the grid is $1.7 \cdot 10^{-7}$. This is the error of the second differences with $h = 10^{-4}$, as @alg:gmap-principal predicts.
2. The smallest value $k_1 - k_2 \approx 0.0070$ is at $u \approx 6.2753$, $v \approx 0.6519$, the point $(2.3848, -0.0125, 0.6067)$. The umbilic $(3\sqrt{5/8}, 0, \sqrt{3/8}) \approx (2.3717, 0, 0.6124)$ has $v \approx 0.6591$ and $k_1 = k_2 = -0.375$. The grid has the steps $0.0157$ in $u$ and $v$, so it does not hit the umbilic, and $k_1 - k_2$ grows linearly with the distance from it.
3. The smallest $k_2$ is $-2.99767$ and the largest $k_1$ is $-0.111114$. The chart normal points outward, so both curvatures are negative. At the end $(\pm 3, 0, 0)$ of the longest axis, the normal section in the $xz$-plane is the ellipse with the semi-axes $3$ and $1$, with the curvature $a/c^2 = 3$ at that end. At $(0, 0, \pm 1)$ the same ellipse has the curvature $c/a^2 = 1/9$. The grid comes close to these points but does not reach them.
:::

::: solution exr:gmap-lean
For a symmetric matrix the discriminant is $(a + c)^2 - 4(ac - b^2) = (a - c)^2 + 4b^2$, so `nlinarith` closes the first goal with these squares. For the second, $\cos(\theta + \pi/2) = -\sin\theta$ and $\sin(\theta + \pi/2) = \cos\theta$, and the rest is $(k_1 + k_2)(\sin^2\theta + \cos^2\theta - 1) = 0$.

```lean
example (a b c k₁ k₂ θ : ℝ) :
    0 ≤ (Matrix.trace !![a, b; b, c]) ^ 2 - 4 * Matrix.det !![a, b; b, c] ∧
      (k₁ * Real.cos θ ^ 2 + k₂ * Real.sin θ ^ 2)
        + (k₁ * Real.cos (θ + Real.pi / 2) ^ 2 + k₂ * Real.sin (θ + Real.pi / 2) ^ 2) = k₁ + k₂ := by
  constructor
  · simp only [Matrix.trace_fin_two_of, Matrix.det_fin_two_of]
    nlinarith [sq_nonneg (a - c), sq_nonneg b]
  · rw [Real.cos_add_pi_div_two, Real.sin_add_pi_div_two]
    linear_combination (k₁ + k₂) * Real.sin_sq_add_cos_sq θ
```
:::
