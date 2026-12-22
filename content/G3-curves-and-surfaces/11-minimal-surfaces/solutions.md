---
title: Solutions
---

## Check yourself

::: answer chk:msf-variation
1. Here $\mathbf{x}^t(u, v) = (u, v, t)$, a parallel plane. Each $\mathbf{x}^t$ has the same area element $1$, so $A(t)$ is constant and $A'(0) = 0$, in agreement with $H = 0$.
2. In the chart $(r\cos u, r\sin u, v)$ with $N = (\cos u, \sin u, 0)$ we get $E = r^2$, $F = 0$, $G = 1$, $e = -r$ and $f = g = 0$. So $H = -r/(2r^2) = -1/(2r)$. Then $A'(0) = \iint \sqrt{EG - F^2} \, du \, dv / r > 0$, so $t < 0$ makes the area smaller: the cylinder shrinks.
3. For $h = x^2 - y^2$ the left side of @eq:msf-minimal-equation is $2(1 + 4y^2) - 2(1 + 4x^2) = 8(y^2 - x^2)$. It is $0$ at the origin and $-8$ at $(1, 0)$, so the graph is not minimal.
:::

::: answer chk:msf-examples
1. The cylinder is the surface of revolution of $\rho = 1$, and $\rho\rho'' - 1 - \rho'^2 = -1 \ne 0$. By @lem:msf-revolution-mean, $H = -\frac12$.
2. At $z = 0$ the radius is $a$, so $a = 2$. For $z = 1$ we need $a\cosh(1/a) = 2$. Divide by $2$: the number $a/2$ is a parameter of a catenoid through rings of radius $1$ at the heights $\pm\frac12$. By @sec:msf-plateau, $a/2 = 0.848338$ or $0.235095$, so $a \approx 1.6967$ or $a \approx 0.4702$.
3. The sum is $\log(\cos y/\cos x) + \log(\cos x/\cos y) = 0$.
:::

::: answer chk:msf-isothermal
1. The chart has $E = G = \lambda^2 = 4/(1 + r^2)^2$ by @eq:rsf-stereo-metric. A computation gives $\Delta\mathbf{x} = -8\mathbf{x}/(1 + r^2)^2 = -2\lambda^2 \mathbf{x}$. The normal $\mathbf{x}_u \times \mathbf{x}_v / \lVert \mathbf{x}_u \times \mathbf{x}_v \rVert$ is the inner normal $-\mathbf{x}$, for which $H = 1$. So $2\lambda^2 H N = -2\lambda^2\mathbf{x}$, as @eq:msf-laplace says.
2. Then $p = q = 0$, $W = 1$, $F_1 = x$ and $F_2 = y$ up to constants, so $\boldsymbol{\psi}(x, y) = (2x, 2y)$. The new chart has $E = G = \frac14$, which agrees with $W^2/(2W + 2)$.
3. On the unit sphere $\Delta\ell = 4\lambda^2 + 2\langle \mathbf{x}, \Delta\mathbf{x} \rangle = 4\lambda^2 - 4\lambda^2 = 0$, since $\Delta\mathbf{x} \ne \mathbf{0}$. So $\ell$ is constant, and there is no contradiction.
:::

::: answer chk:msf-weierstrass
1. Here $\phi = (1, i, 0)$ and $\Phi = (z, iz, 0)$, so $\mathbf{x}(u, v) = (u, -v, 0)$. This is the plane $z = 0$.
2. The conjugate surface comes from the data $(2i, 0)$, with $\Phi = (iz, -z, 0)$ and $\mathbf{x}^*(u, v) = (-v, -u, 0)$. It is the same plane with another chart.
3. The sum is $1^2 + i^2 + 0^2 = 0$. The chart $(u, -v, 0)$ of question 1 has these $\phi_k$.
:::

::: answer chk:msf-gauss-map
1. At $z = 0$, @eq:msf-curvature with $f = 1$, $g = z$ gives $K = -16$.
2. The helicoid $(v\cos u, v\sin u, cu)$ is mapped onto itself by the screw motion that turns by $2\pi$ about the axis and moves by $2\pi c$ along it. This motion does not change the normal, so the points $(u, v)$ and $(u + 2\pi, v)$ have the same normal.
3. We need $4\pi R^2/(1 + R^2) = 2\pi$, that is $R = 1$.
:::

::: answer chk:msf-plateau
1. The plane region inside the circle. Two circles are not one closed curve, and the films that join them, the catenoids, are of the type of an annulus, not of a disc.
2. The wide catenoid for $c = 0.6$ has $a = 0.745071$ and the area $6.99964$, which is more than the area $2\pi \approx 6.28319$ of the two discs. So the discs have the smaller area.
3. Then $p = q = 0$ and $d^2 h_{xy} = 0$, so $A = C = 1$, and @eq:msf-relax gives $\frac14(h_{i+1,j} + h_{i-1,j} + h_{i,j+1} + h_{i,j-1})$.
:::

## Exercises

::: solution exr:msf-helicoid
1. We have $\mathbf{x}_u = (-v\sin u, v\cos u, c)$ and $\mathbf{x}_v = (\cos u, \sin u, 0)$, so $E = v^2 + c^2$, $F = 0$ and $G = 1$.
2. The cross product is $\mathbf{x}_u \times \mathbf{x}_v = (-c\sin u, c\cos u, -v)$, of length $\sqrt{v^2 + c^2}$. With $\mathbf{x}_{uu} = (-v\cos u, -v\sin u, 0)$, $\mathbf{x}_{uv} = (-\sin u, \cos u, 0)$ and $\mathbf{x}_{vv} = \mathbf{0}$ we get $e = \langle \mathbf{x}_{uu}, N \rangle = 0$, $f = c/\sqrt{v^2 + c^2}$ and $g = 0$.
3. Then $H = (eG - 2fF + gE)/(2(EG - F^2)) = 0$ and $K = (eg - f^2)/(EG - F^2) = -c^2/(v^2 + c^2)^2$. The value $\lvert K \rvert$ is largest on the axis $v = 0$, where it is $1/c^2$.
:::

::: solution exr:msf-catenoid-isothermal
1. We have
$$ \begin{gathered} \mathbf{x}_u = (-a\cosh(z/a)\sin u, a\cosh(z/a)\cos u, 0) , \\ \mathbf{x}_z = (\sinh(z/a)\cos u, \sinh(z/a)\sin u, 1) . \end{gathered} $$
So $E = a^2\cosh^2(z/a)$, $F = 0$ and $G = 1 + \sinh^2(z/a) = \cosh^2(z/a)$. Then $E = G$ exactly when $a = 1$.
2. With $z = av$ the chart is $a(\cosh v\cos u, \cosh v\sin u, v)$, the chart $\mathbf{c}$ of @exr:msf-catenoid-harmonic times $a$. So $E = G = a^2\cosh^2 v$ and $F = 0$.
3. The chart $\mathbf{x}(u, \zeta(v))$ has $E = \rho(\zeta)^2$, $F = 0$ and $G = (1 + \rho'(\zeta)^2)\zeta'^2$. It is isothermal when $\zeta' = \rho(\zeta)/\sqrt{1 + \rho'(\zeta)^2}$.
:::

::: solution exr:msf-scherk-graph
1. The cosine is even, so $h(-x, y) = h(x, -y) = h(x, y)$, and $h(y, x) = \log(\cos x/\cos y) = -h(x, y)$.
2. On the diagonals $\lvert y \rvert = \lvert x \rvert$, so $\cos y = \cos x$ and $h = 0$. The graph contains the two lines $y = \pm x$, $z = 0$ over $Q$. At the origin $h_x = \tan 0 = 0$ and $h_y = 0$, so the tangent plane is $z = 0$.
3. At the middle of the sides $x = \pm\pi/2$, $\cos x \to 0$ and $\cos y \to 1$, so $h \to +\infty$. At the middle of the sides $y = \pm\pi/2$, $h \to -\infty$. Along a diagonal $h = 0$, so the limit at a corner along a diagonal is $0$.
:::

::: solution exr:msf-catenoid-harmonic
1. For $\cosh v\cos u$ the second derivatives are $-\cosh v\cos u$ in $u$ and $\cosh v\cos u$ in $v$, with the sum $0$. The same holds for $\cosh v\sin u$, and $v$ is harmonic.
2. We have $\Delta\mathbf{x} = (-\cos u, -\sin u, 0)$ and $\lambda = 1$. With $N = (\cos u, \sin u, 0)$, $H = -\frac12$ by @lem:msf-revolution-mean, and $2\lambda^2 H N = -N = \Delta\mathbf{x}$.
3. If $\mathbf{x}$ is minimal, its third coordinate $\zeta(v)$ is harmonic, so $\zeta'' = 0$ and $\zeta = bv + b_0$. If $b = 0$, the surface lies in a plane $z = b_0$. If $b \ne 0$, the condition of @exr:msf-catenoid-isothermal says that $\rho/\sqrt{1 + \rho'^2} = \zeta' = b$ is constant along the profile. By @exr:msf-catenoid-proof the profile is a catenary.
:::

::: solution exr:msf-catenoid-data
1. With $\sin w = \sin u\cosh v + i\cos u\sinh v$ and $\cos w = \cos u\cosh v - i\sin u\sinh v$, the formula for $\phi^{\mathbf c}$ in @sec:msf-weierstrass is $(-\sin w, \cos w, -i)$.
2. From @eq:msf-weierstrass, $\phi_1 - i\phi_2 = \frac12 f(1 - g^2) + \frac12 f(1 + g^2) = f$ and $\phi_3/f = g$. Conversely, let $\phi$ satisfy @eq:msf-isotropic and put $f = \phi_1 - i\phi_2$, $g = \phi_3/f$. Then $(\phi_1 - i\phi_2)(\phi_1 + i\phi_2) = \phi_1^2 + \phi_2^2 = -\phi_3^2$, so $\phi_1 + i\phi_2 = -fg^2$. Adding and subtracting gives $\phi_1 = \frac12 f(1 - g^2)$ and $\phi_2 = \frac{i}{2} f(1 + g^2)$.
3. Here $f = -\sin w - i\cos w = -i(\cos w - i\sin w) = -ie^{-iw}$ and $g = -i/f = e^{iw} = e^{-v}e^{iu}$. Then @eq:msf-normal is $(2e^{-v}\cos u, 2e^{-v}\sin u, e^{-2v} - 1)/(1 + e^{-2v}) = (\cos u, \sin u, -\sinh v)/\cosh v$. This vector has length $1$ and is perpendicular to $\mathbf{c}_u$ and to $\mathbf{c}_v = (\sinh v\cos u, \sinh v\sin u, 1)$.
4. We have $\lvert f \rvert = e^v$, $\lvert g \rvert = \lvert g' \rvert = e^{-v}$, so $4\lvert g' \rvert / (\lvert f \rvert (1 + \lvert g \rvert^2)^2) = 4e^{-2v}/(1 + e^{-2v})^2 = 1/\cosh^2 v$ and $K = -1/\cosh^4 v$. The total curvature is $\int_0^{2\pi} \int_{-\infty}^{\infty} -\cosh^{-4} v \cdot \cosh^2 v \, dv \, du = -2\pi \big[ \tanh v \big]_{-\infty}^{\infty} = -4\pi$.
:::

::: solution exr:msf-critical-distance
1. We have $\tau'(t) = (\cosh t - t\sinh t)/\cosh^2 t$, which has the sign of $1 - t\tanh t$. The function $t\tanh t$ increases from $0$ to $\infty$ on $[0, \infty)$, so $\tau' > 0$ before $t^*$ and $\tau' < 0$ after it. Also $\tau(0) = 0$ and $\tau(t) \to 0$ as $t \to \infty$.
2. A catenoid $a\cosh(z/a)$ through the rings has $a\cosh(c/a) = 1$, that is $\tau(c/a) = c$. By part 1 this has two solutions $t$ for $0 < c < c^* = \tau(t^*)$, one for $c = c^*$ and none for $c > c^*$.
3. Scale by $1/R$. The rings have radius $1$ and the half distance $\ell/(2R)$, so a catenoid exists only if $\ell/(2R) \le c^*$.
4. From $a^*\cosh(c^*/a^*) = 1$ and $c^*/a^* = t^*$ we get $a^* = 1/\cosh t^* = c^*/t^* \approx 0.5524$. This is the radius of the waist at $z = 0$.
:::

::: solution exr:msf-graph-equation
1. With $r = h_{xx}$, $s = h_{xy}$, $t = h_{yy}$ we have $W_x = (pr + qs)/W$, so $\partial_x(p/W) = (rW^2 - p^2 r - pqs)/W^3 = ((1 + q^2)r - pqs)/W^3$. In the same way $\partial_y(q/W) = ((1 + p^2)t - pqs)/W^3$. The sum is $M/W^3$.
2. Differentiate under the integral: $J'(0) = \iint_D (p\psi_x + q\psi_y)/W \, dx \, dy$. Since $\psi = 0$ near the boundary, the divergence theorem moves the derivatives to $p/W$ and $q/W$ and gives the claim.
3. If $M = 0$, then $J'(0) = 0$ for each $\psi$. If $M(x_0, y_0) \ne 0$, take $\psi \ge 0$ with a small support near $(x_0, y_0)$ and $\psi(x_0, y_0) > 0$. Then $J'(0) \ne 0$. The exercise uses vertical variations $(x, y, h + s\psi)$, not normal ones.
:::

::: solution exr:msf-catenoid-proof
1. With $w = \sqrt{1 + \rho'^2}$, $(\rho/w)' = \rho'/w - \rho\rho'\rho''/w^3 = \rho'(w^2 - \rho\rho'')/w^3 = 0$.
2. The constant is $a = \rho/w > 0$. Then $\rho^2 = a^2(1 + \rho'^2)$, so $\rho'^2 = (\rho^2 - a^2)/a^2$.
3. The equation gives $\rho'' = (1 + \rho'^2)/\rho > 0$, so $\rho'$ increases strictly and is $0$ at most at one point $z_0$. By part 2, $\rho = a$ exactly where $\rho' = 0$. On an interval where $\rho' > 0$, $dz = a \, d\rho/\sqrt{\rho^2 - a^2}$, so $z - b = a\operatorname{arcosh}(\rho/a)$ and $\rho = a\cosh((z - b)/a)$. Where $\rho' < 0$ the same computation gives $\rho = a\cosh((z - b')/a)$ with $z < b'$. If $z_0$ exists, both formulas give $\rho = a$ at $z_0$, so $b = b' = z_0$.
4. On the catenoid $r = a\cosh(z/a)$ the curvature is $K = -1/(a^2\cosh^4(z/a)) = -a^2/r^4$. Near a point where the plane piece meets the catenoid piece, $r$ stays bounded, so $K \le -\delta < 0$ on the catenoid side, while $K = 0$ on the plane side. This contradicts the continuity of $K$.
:::

::: solution exr:msf-no-compact-proof
1. The function $\lVert \mathbf{p} \rVert^2$ has a maximum on $S$ at $\mathbf{p}_0$, so its differential $2\langle \mathbf{p}_0, \cdot \rangle$ is $0$ on $T_{\mathbf{p}_0}S$.
2. The function $\lVert \alpha(s) \rVert^2$ has a maximum at $s = 0$, so its second derivative $2\lVert \alpha'(0) \rVert^2 + 2\langle \alpha''(0), \mathbf{p}_0 \rangle = 2 + 2\langle \alpha''(0), \mathbf{p}_0 \rangle$ is at most $0$.
3. The normal curvature in the direction $\alpha'(0)$ is $\langle \alpha''(0), N \rangle = -\langle \alpha''(0), \mathbf{p}_0 \rangle/R \ge 1/R$. So $k_1, k_2 \ge 1/R$ and $K = k_1 k_2 \ge 1/R^2$.
4. A minimal surface has $K \le 0$ by @prop:msf-nonpositive, so $S$ is not minimal.
:::

::: solution exr:msf-gauss-map-proof
1. Write $g' = \alpha + i\beta$. By @eq:msf-polynomial the matrix of partial derivatives of $(\operatorname{Re} g, \operatorname{Im} g)$ is $\begin{pmatrix} \alpha & -\beta \\ \beta & \alpha \end{pmatrix}$, which is $\lvert g' \rvert$ times a rotation.
2. By @eq:rsf-stereo-metric, $\boldsymbol{\sigma}$ multiplies lengths by $2/(1 + \lvert w \rvert^2)$ and keeps angles. The composition $N \circ \mathbf{x} = \boldsymbol{\sigma} \circ g$ multiplies them by $\nu = 2\lvert g' \rvert/(1 + \lvert g \rvert^2)$. The chart $\mathbf{x}$ has $E = G = \lambda^2$ and $F = 0$, so it multiplies lengths by $\lambda$.
3. For $\mathbf{a} = a_1\mathbf{x}_u + a_2\mathbf{x}_v$ we have $dN(\mathbf{a}) = a_1(N \circ \mathbf{x})_u + a_2(N \circ \mathbf{x})_v$. So $\langle dN(\mathbf{a}), dN(\mathbf{b}) \rangle = \nu^2 (a_1 b_1 + a_2 b_2) = (\nu/\lambda)^2 \langle \mathbf{a}, \mathbf{b} \rangle$. A linear map that multiplies inner products by $\mu^2$ has a determinant $\pm\mu^2$. The Gauss curvature is $\det dN$, and part 4 shows the sign $-$, so $K = -(\nu/\lambda)^2$. This gives @eq:msf-gauss-conformal and @eq:msf-curvature.
4. A computation gives $\boldsymbol{\sigma}_u \times \boldsymbol{\sigma}_v = -\frac{4}{(1 + r^2)^2} \boldsymbol{\sigma}$. The map $g$ keeps the orientation of the plane, since its determinant is $\alpha^2 + \beta^2 > 0$. So $(N \circ \mathbf{x})_u \times (N \circ \mathbf{x})_v$ is a negative multiple of $\boldsymbol{\sigma}(g) = N$, while $\mathbf{x}_u \times \mathbf{x}_v = \lambda^2 N$.
:::

::: solution exr:msf-associate-isometry
1. We have $\partial_u \phi = \mathbf{x}_{uu} - i\mathbf{x}_{uv}$, so $\langle \partial_u \phi, N \rangle = e - if$. Since $\mathbf{x}_{uu} + \mathbf{x}_{vv} = \mathbf{0}$ by @thm:msf-harmonic, $g = \langle \mathbf{x}_{vv}, N \rangle = -e$.
2. The chart $\mathbf{x}_t$ has $\phi_t = e^{it}\phi$ and the same normal $N$ by @prop:msf-associate-family. So $e_t - if_t = \langle \partial_u \phi_t, N \rangle = e^{it}(e - if)$. For $t = \pi/2$ this is $i(e - if) = f + ie$, so $e_{\pi/2} = f$ and $f_{\pi/2} = -e$.
3. Since $E = G$, the direction at the angle $\theta$ to $\mathbf{x}_u$ has the normal curvature $(e\cos 2\theta + f\sin 2\theta)/\lambda^2$. It is extremal where $-e\sin 2\theta + f\cos 2\theta = 0$. For the conjugate surface the normal curvature is $(f\cos 2\theta - e\sin 2\theta)/\lambda^2$, which is $0$ for the same $\theta$. So principal directions of $\mathbf{x}$ are asymptotic directions of the conjugate surface. The conjugate of the conjugate surface is $-\mathbf{x}$, which gives the converse.
4. The meridians $u = \text{const}$ and the parallels $v = \text{const}$ are the lines of curvature of the catenoid. On the helicoid $\mathbf{h}$ the curves $u = \text{const}$ are the rulings and the curves $v = \text{const}$ are helices. Both are asymptotic curves, since $e = g = 0$ for $\mathbf{h}$.
:::

::: solution exr:msf-lagrange-source
1. A form $P\,dx + Q\,dy$ is closed when $\partial_y P = \partial_x Q$. For $P = q/W$ and $Q = -p/W$ this is $\partial_y(q/W) = -\partial_x(p/W)$, the divergence form. Lagrange finds the critical condition by the method of variations, and states it as the condition that an expression of this kind is an exact differential.
2. With $r^2 = x^2 + y^2$ we have $h_x = -y/r^2$, $h_y = x/r^2$, $h_{xx} = 2xy/r^4$, $h_{yy} = -2xy/r^4$ and $h_{xy} = (y^2 - x^2)/r^4$. The left side of @eq:msf-minimal-equation is $\frac{2xy}{r^4}\big( (1 + \frac{x^2}{r^4}) - (1 + \frac{y^2}{r^4}) \big) + \frac{2xy}{r^4} \cdot \frac{y^2 - x^2}{r^4} = 0$. The graph is the half of the helicoid $(v\cos u, v\sin u, u)$ with $v > 0$ and $\lvert u \rvert < \pi/2$.
3. A continuous extension would be a continuous choice of the polar angle on $\mathbb{R}^2 \setminus \{ \mathbf{0} \}$, which does not exist: the angle grows by $2\pi$ along a circle about the origin. The helicoid is not a graph over the whole plane, so it does not contradict @thm:msf-bernstein.
:::

::: solution exr:msf-meusnier-source
1. For $\rho = a\cosh(z/a)$ the curvature of the profile is $\lvert \rho'' \rvert/(1 + \rho'^2)^{3/2} = 1/(a\cosh^2(z/a))$, so the radius of curvature is $a\cosh^2(z/a)$. The normal line meets the axis after the length $\rho\sqrt{1 + \rho'^2} = a\cosh^2(z/a)$.
2. The parallel is a circle of radius $\rho$, and its plane makes with the normal of the surface the angle whose cosine is $1/\sqrt{1 + \rho'^2}$. By Meusnier's theorem the normal curvature in its direction is $1/(\rho\sqrt{1 + \rho'^2})$ in absolute value, the inverse of the length of part 1. The profile bends away from the axis and the parallel bends towards it, so the two principal curvatures have opposite signs and the same absolute value.
3. For $h = F(r)$, $\nabla h = F'(r) \, (x, y)/r$, and $\operatorname{div}(\nabla h/W) = \frac1r \big( rF'/\sqrt{1 + F'^2} \big)'$. By @exr:msf-graph-equation the graph is minimal if and only if $rF'/\sqrt{1 + F'^2} = a$ is constant. Then $F'^2(r^2 - a^2) = a^2$, so $F' = a/\sqrt{r^2 - a^2}$ and $F = a\operatorname{arcosh}(r/a)$ up to a constant. This is the upper half of the catenoid $r = a\cosh(z/a)$.
:::

::: solution exr:msf-douglas-source
1. We have $\sqrt{EG - F^2} \le \sqrt{EG} \le \frac12(E + G)$, with equality in the first step exactly when $F = 0$ and in the second exactly when $E = G$. Integrate.
2. If $m$ is conformal with the factor $\mu$, then $\mathbf{x} \circ m$ has $E + G$ equal to $\mu^2$ times the value of $E + G$ of $\mathbf{x}$ at $m$, and $\mu^2$ is the Jacobian of $m$. The change of variables gives $D(\mathbf{x} \circ m) = D(\mathbf{x})$. The area is invariant under all diffeomorphisms by the same change of variables.
3. The conformal diffeomorphisms of the disc form a group with three real parameters, which is not compact. A sequence $\mathbf{x} \circ m_k$ can have the same energy and still collapse to a constant map inside the disc. Fixing the images of three points removes this freedom. If $\mathbf{x}_0$ minimizes $D$ and $\mathbf{y}$ is any competitor, reparametrize $\mathbf{y}$ to be isothermal. Then $A(\mathbf{x}_0) \le D(\mathbf{x}_0) \le D(\mathbf{y}) = A(\mathbf{y})$. Applied to an isothermal reparametrization of $\mathbf{x}_0$ itself, this gives $D(\mathbf{x}_0) = A(\mathbf{x}_0)$, so $\mathbf{x}_0$ is isothermal by part 1.
:::

::: solution exr:msf-costa-source
1. The plane has $\gamma = 0$ and one end with $I = 1$, and the formula gives $2\pi(2 - 2) = 0$. The catenoid has two ends with $I = 1$, and the formula gives $2\pi(2 - 4) = -4\pi$, as in @exr:msf-catenoid-data. Enneper's surface has one end with $I = 3$, and the formula gives $2\pi(2 - 4) = -4\pi$, as in @prop:msf-enneper-total.
2. With all $I_j = 1$ the formula gives $2\pi(2 - 2\gamma - 2r) = -4\pi(\gamma + r - 1)$. By the theorem of Osserman in @sec:msf-gauss-map the total curvature is $-4\pi m$ for the degree $m$ of the Gauss map, so $m = \gamma + r - 1$.
3. Costa's surface has $\gamma = 1$ and $r = 3$, so its total curvature is $-12\pi$, and its Gauss map has the degree $3$.
:::

::: solution exr:msf-relax-compute
1. On the boundary the two functions agree. The left side of @eq:msf-minimal-equation for $x^2 - y^2$ is $8(y^2 - x^2)$, which is not $0$ off the diagonals.
2. The program needs $734$, $2209$ and $4799$ sweeps for $n = 16$, $32$ and $64$. The largest difference is $0.1424$, $0.1432$ and $0.1433$ to four digits, at the grid points nearest to $(\pm 0.78, 0)$ and $(0, \pm 0.78)$. Near $(\pm 0.78, 0)$ the film lies lower than $x^2 - y^2$, with the value $0.467$ for $n = 64$ against $0.610$.
3. The frame does not change under $(x, y) \mapsto (-x, y)$ and $(x, y) \mapsto (x, -y)$, and it changes sign under $(x, y) \mapsto (y, x)$. The equation does not change under these maps and under $h \mapsto -h$. So $-h(y, x)$ solves the same problem. The problem has only one solution, a fact we do not prove here, so $h(y, x) = -h(x, y)$, and $h(0, 0) = 0$. The program gives $\lvert h(0, 0) \rvert < 10^{-5}$.
4. The differences change by $8 \cdot 10^{-4}$ from $n = 16$ to $32$ and by $10^{-4}$ from $32$ to $64$. They converge to about $0.143$, and the changes fall at least as fast as $d^2$, as for Scherk's surface in @sec:msf-plateau.
:::

::: solution exr:msf-lean
The first part reduces to $\cosh^2 = 1 + \sinh^2$ after `field_simp` cancels $a$. The second part is the chain rule for $t \mapsto t/a$ and $\cosh$.

```lean
example (a z : ℝ) (ha : a ≠ 0) :
    a * Real.cosh (z / a) * (Real.cosh (z / a) / a) = 1 + Real.sinh (z / a) ^ 2 ∧
    deriv (fun t => a * Real.cosh (t / a)) z = Real.sinh (z / a) := by
  refine ⟨?_, ?_⟩
  · have h := Real.cosh_sq_sub_sinh_sq (z / a)
    rw [show a * Real.cosh (z / a) * (Real.cosh (z / a) / a) = Real.cosh (z / a) ^ 2 by field_simp]
    linarith
  · have h1 : HasDerivAt (fun t : ℝ => t / a) (1 / a) z := (hasDerivAt_id z).div_const a
    have h2 := h1.cosh.const_mul a
    rw [h2.deriv]
    field_simp
```

The proof uses the import `Mathlib.Analysis.SpecialFunctions.Trigonometric.DerivHyp`. A statement of @thm:msf-harmonic would need a parametrized surface in $\mathbb{R}^3$, its unit normal and its mean curvature, and the condition $E = G$, $F = 0$. Mathlib has `InnerProductSpace.HarmonicOnNhd` for functions on an inner product space, which covers the harmonic coordinates, but it has no mean curvature of a surface.
:::
