---
title: Solutions
---

## Check yourself

::: answer chk:egr-christoffel
1. Both charts have $E = G = 1$ and $F = 0$, with constant coefficients. So the right sides of @eq:egr-christoffel-systems are zero, and all six symbols are $0$ for both. For the cylinder, $\mathbf{x}_{uu} = (-\cos u, -\sin u, 0)$ is normal and $\mathbf{x}_{uv} = \mathbf{x}_{vv} = \mathbf{0}$, which agrees.
2. By @eq:egr-christoffel-orthogonal with $E = G = \lambda$: $\Gamma^1_{11} = \lambda_u/(2\lambda)$, $\Gamma^2_{11} = -\lambda_v/(2\lambda)$, $\Gamma^1_{12} = \lambda_v/(2\lambda)$, $\Gamma^2_{12} = \lambda_u/(2\lambda)$, $\Gamma^1_{22} = -\lambda_u/(2\lambda)$ and $\Gamma^2_{22} = \lambda_v/(2\lambda)$.
:::

::: answer chk:egr-compatibility
1. The only symbols that are not zero are $\Gamma^2_{12} = 1/r$ and $\Gamma^1_{22} = -r$. The left side of @eq:egr-gauss is $(1/r)_r + (1/r)^2 = -1/r^2 + 1/r^2 = 0$, and the right side is $-E \cdot 0 = 0$.
2. All Christoffel symbols are zero, so @eq:egr-codazzi says $e_v = f_u$ and $f_v = g_u$.
:::

::: answer chk:egr-theorem
1. Here $\sqrt{EG} = r$, $E_v = 0$ and $G_u/\sqrt{EG} = 2r/r = 2$. The derivative of $2$ is $0$, so $K = 0$, as for the plane in polar coordinates.
2. With $\lambda = e^{2\mu}$, $\log\lambda = 2\mu$, and @eq:egr-isothermal gives $K = -e^{-2\mu}\Delta\mu$. So $K = 0$ exactly when $\Delta\mu = 0$, that is, when $\mu$ is a harmonic function.
:::

::: answer chk:egr-consequences
1. No. By @eq:gcv-torus, $K = 0$ on the torus only on the two circles $v = \pm\pi/2$. So each open set of the torus has points with $K \ne 0$, but the cylinder has $K = 0$ at all points. A local isometry would keep $K$.
2. $k_1k_2 = 0$, so one of them is $0$, and the other is $k_1 + k_2 = 2H$.
:::

::: answer chk:egr-bonnet
1. Let $\rho$ be a reflection in a plane through the origin. For an orthogonal matrix $Q$, $Q\mathbf{a} \times Q\mathbf{b} = (\det Q)\,Q(\mathbf{a} \times \mathbf{b})$. So the chart $\rho \circ \mathbf{x}$ has the same $E$, $F$, $G$ as $\mathbf{x}$, the chart normal $-\rho\mathbf{N}$, and the coefficients $-e$, $-f$, $-g$. By @thm:egr-bonnet-unique the second chart is $T \circ \rho \circ \mathbf{x}$ for a rigid motion $T$: it is a mirror image of the first, moved in space.
2. The set $A$ of the proof is still open and closed, but it can be one of the two discs. On each disc there is a rigid motion, and the two motions can differ. For example, let $\mathbf{x}(u, v) = (u, v, 0)$ on both discs, and let $\bar{\mathbf{x}} = \mathbf{x}$ on the first disc and $\bar{\mathbf{x}} = \mathbf{x} + (0, 0, 1)$ on the second.
:::

::: answer chk:egr-intrinsic
1. Both are intrinsic. The boundary is a curve, and lengths of curves are intrinsic. The integral is $\iint K\sqrt{EG - F^2}\,du\,dv$, and $K$ and $E$, $F$, $G$ are kept by a local isometry.
2. For $E = 1$ and $F = 0$, @eq:egr-orthogonal becomes $K = -(\sqrt G)_{uu}/\sqrt G$, since $G_u/\sqrt G = 2(\sqrt G)_u$. With $\sqrt G = \cosh u$ this gives $K = -1$, and with $\sqrt G = \sin u$ it gives $K = 1$.
:::

## Exercises

::: solution exr:egr-sphere-symbols
1. $\mathbf{x}_u = r\cos v\,(-\sin u, \cos u, 0)$ and $\mathbf{x}_v = r(-\sin v\cos u, -\sin v\sin u, \cos v)$, so $E = r^2\cos^2 v$, $F = 0$, $G = r^2$. Only $E_v = -2r^2\sin v\cos v$ is not zero among the derivatives. By @eq:egr-christoffel-orthogonal, $\Gamma^2_{11} = -E_v/(2G) = \sin v\cos v$ and $\Gamma^1_{12} = E_v/(2E) = -\tan v$, and the other four symbols are $0$.
2. The left side of @eq:egr-gauss is $-(\sin v\cos v)_v + (-\tan v)\sin v\cos v = -\cos^2 v + \sin^2 v - \sin^2 v = -\cos^2 v$. So $-\cos^2 v = -r^2\cos^2 v\,K$, and $K = 1/r^2$.
3. $\sqrt{EG} = r^2\cos v$, $E_v/\sqrt{EG} = -2\sin v$ and $G_u = 0$. So $K = -\frac{1}{2r^2\cos v}(-2\cos v) = 1/r^2$.
:::

::: solution exr:egr-half-plane-symbols
1. Here $\lambda = v^{-2}$, $\lambda_u = 0$ and $\lambda_v/\lambda = -2/v$. By @chk:egr-christoffel, $\Gamma^2_{11} = 1/v$, $\Gamma^1_{12} = -1/v$, $\Gamma^2_{22} = -1/v$, and $\Gamma^1_{11} = \Gamma^2_{12} = \Gamma^1_{22} = 0$.
2. The left side of @eq:egr-gauss is $-(1/v)_v + (-1/v)(1/v) - (1/v)(-1/v) = 1/v^2$. So $1/v^2 = -K/v^2$, and $K = -1$.
3. With $E = 1$, $F = 0$ and $\sqrt G = e^u$, @chk:egr-intrinsic gives $K = -e^u/e^u = -1$. If $w = e^{-u}$, then $dw = -w\,du$, so $du^2 = dw^2/w^2$, and $e^{2u} = 1/w^2$. The metric becomes $(dw^2 + dv^2)/w^2$, and $w$ runs over all of $(0, \infty)$ when $u$ runs over $\mathbb{R}$.
:::

::: solution exr:egr-parabolic
1. $\mathbf{x}_u = (2u, 2v, 0)$ and $\mathbf{x}_v = (-2v, 2u, 0)$, so $E = G = 4(u^2 + v^2)$ and $F = -4uv + 4uv = 0$.
2. Let $\rho = u^2 + v^2$. Then $\lambda = 4\rho$, $\lambda_u/(2\lambda) = u/\rho$ and $\lambda_v/(2\lambda) = v/\rho$. By @chk:egr-christoffel, $\Gamma^1_{11} = \Gamma^2_{12} = u/\rho$, $\Gamma^1_{22} = -u/\rho$, $\Gamma^1_{12} = \Gamma^2_{22} = v/\rho$ and $\Gamma^2_{11} = -v/\rho$. None of them is zero on all of $U$, although the surface is a plane.
3. $\log\lambda = \log 4 + \log\rho$, and $(\log\rho)_{uu} = 2(v^2 - u^2)/\rho^2$, $(\log\rho)_{vv} = 2(u^2 - v^2)/\rho^2$. So $\Delta(\log\lambda) = 0$ and $K = 0$, as it must be for a piece of the plane.
:::

::: solution exr:egr-torus-brioschi
1. Let $\varphi = A + R\cos v$. Then $\sqrt{EG} = R\varphi$, $E_v = 2\varphi\varphi' = -2R\varphi\sin v$ and $G_u = 0$. So $E_v/\sqrt{EG} = -2\sin v$, and @eq:egr-orthogonal gives $K = -\frac{1}{2R\varphi}(-2\cos v) = \cos v/(R\varphi)$. This is @eq:gcv-torus.
2. With $F = 0$, $E_u = 0$ and $G$ constant, the first determinant has the rows $(-\frac12E_{vv}, 0, -\frac12E_v)$, $(0, E, 0)$, $(0, 0, G)$, and its value is $-\frac12E_{vv}EG$. The second has the rows $(0, \frac12E_v, 0)$, $(\frac12E_v, E, 0)$, $(0, 0, G)$, and its value is $-\frac14E_v^2G$. So $K = -E_{vv}/(2EG) + E_v^2/(4E^2G)$. With $E_v = 2\varphi\varphi'$ and $E_{vv} = 2\varphi'^2 + 2\varphi\varphi''$ this is $-(\varphi'^2 + \varphi\varphi'')/(\varphi^2G) + \varphi'^2/(\varphi^2G) = -\varphi''/(\varphi G)$. Since $\varphi'' = -R\cos v$ and $G = R^2$, we get part 1 again.
3. $K = 0$ exactly where $\cos v = 0$, on the top circle $v = \pi/2$ and the bottom circle $v = -\pi/2$. On the circle $v = 0$, $K = 1/(R(A + R)) > 0$, and by continuity $K > 0$ near it. A local isometry onto an open set of the plane would give $K = 0$ there by @eq:egr-keeps-k.
:::

::: solution exr:egr-codazzi-revolution
1. $\mathbf{x}_u = \varphi(-\sin u, \cos u, 0)$ and $\mathbf{x}_v = (\varphi'\cos u, \varphi'\sin u, \psi')$ give $\mathbf{x}_u \times \mathbf{x}_v = \varphi(\psi'\cos u, \psi'\sin u, -\varphi')$, of length $\varphi$. So $\mathbf{N} = (\psi'\cos u, \psi'\sin u, -\varphi')$. With $\mathbf{x}_{uu} = -\varphi(\cos u, \sin u, 0)$, $\mathbf{x}_{uv} = \varphi'(-\sin u, \cos u, 0)$ and $\mathbf{x}_{vv} = (\varphi''\cos u, \varphi''\sin u, \psi'')$ we get $e = -\varphi\psi'$, $f = 0$ and $g = \varphi''\psi' - \varphi'\psi''$.
2. With $\Gamma^1_{12} = \varphi'/\varphi$ and $\Gamma^2_{11} = -\varphi\varphi'$, the first line reads
$$ -\varphi'\psi' - \varphi\psi'' = -\varphi'\psi' + \varphi\varphi'(\varphi''\psi' - \varphi'\psi'') . $$
Divide by $\varphi$ and use $1 - \varphi'^2 = \psi'^2$: it becomes $-\psi'^2\psi'' = \varphi'\varphi''\psi'$, that is, $\psi'(\varphi'\varphi'' + \psi'\psi'') = 0$. It holds because $\varphi'\varphi'' + \psi'\psi''$ is half the derivative of $\varphi'^2 + \psi'^2 = 1$.
3. $f = 0$, $g$ does not depend on $u$, and $\Gamma^1_{22} = \Gamma^2_{12} = 0$. So both sides of the second line are $0$.
:::

::: solution exr:egr-flat-metrics
1. $E$, $F$, $G$ are constant, so all Christoffel symbols are $0$, and @eq:egr-gauss gives $-EK = 0$. The chart has $\mathbf{x}_u = (1, 0, 0)$ and $\mathbf{x}_v = (\cos\alpha, \sin\alpha, 0)$, so $E = 1$, $F = \cos\alpha$, $G = 1$.
2. By @chk:egr-theorem, $K = 0$. Let $w = v/\sin a$. Then $\mathbf{x}_u = (\sin a\cos w, \sin a\sin w, \cos a)$ and $\mathbf{x}_v = u(-\sin w, \cos w, 0)$. So $E = \sin^2 a + \cos^2 a = 1$, $F = 0$ and $G = u^2$. The points satisfy $z = \cot a\,\sqrt{x^2 + y^2}$, a cone of half angle $a$.
3. $\log\lambda = 2u$ is harmonic, so $K = 0$ by @eq:egr-isothermal. The chart has $\mathbf{x}_u = e^u(\cos v, \sin v, 0)$ and $\mathbf{x}_v = e^u(-\sin v, \cos v, 0)$, so $E = G = e^{2u}$ and $F = 0$. It is the plane in polar coordinates with $r = e^u$.
:::

::: solution exr:egr-log-helicoid
1. $h_x = x/r^2$, $h_y = y/r^2$, $h_{xx} = (y^2 - x^2)/r^4$, $h_{yy} = (x^2 - y^2)/r^4$ and $h_{xy} = -2xy/r^4$. So $h_{xx}h_{yy} - h_{xy}^2 = -(x^2 + y^2)^2/r^8 = -1/r^4$, and $w^2 = 1 + 1/r^2$. By @prop:gcv-graph, $K = -1/(r^4(1 + 1/r^2)^2) = -1/(1 + r^2)^2$.
2. $\mathbf{y}_u \times \mathbf{y}_v = (\sin v, -\cos v, u)$ has the length $\sqrt{1 + u^2}$. With $\mathbf{y}_{uu} = \mathbf{0}$, $\mathbf{y}_{uv} = (-\sin v, \cos v, 0)$ and $\mathbf{y}_{vv} = -u(\cos v, \sin v, 0)$ we get $e = 0$, $f = -1/\sqrt{1 + u^2}$ and $g = 0$. With $EG - F^2 = 1 + u^2$, @eq:gcv-formulas gives $K = -f^2/(1 + u^2) = -1/(1 + u^2)^2$.
3. On $S_1$ the length is $\int_1^2 \sqrt{1 + 1/u^2}\,du = \big[\sqrt{1 + u^2} - \operatorname{arsinh}(1/u)\big]_1^2 = (\sqrt5 - \operatorname{arsinh}\tfrac12) - (\sqrt2 - \operatorname{arsinh}1) \approx 1.2220$. On the helicoid $E = 1$, so the length is $1$. A local isometry keeps the lengths of curves, so it cannot map the first curve onto a curve of length $1$.
:::

::: solution exr:egr-isothermal-gauss
1. This is @eq:egr-christoffel-orthogonal with $E = G = \lambda$, as in @chk:egr-christoffel.
2. The left side of @eq:egr-gauss is
$$ a_u - (-b)_v + b(-b) + a^2 - a \cdot a - (-b)\,b = a_u + b_v . $$
Since $a = \frac12(\log\lambda)_u$ and $b = \frac12(\log\lambda)_v$, $a_u + b_v = \frac12\Delta(\log\lambda)$. The Gauss equation says $\frac12\Delta(\log\lambda) = -\lambda K$, which is @eq:egr-isothermal.
3. The left side of @eq:egr-gauss-f is $b_u - a_v + ab - (-b)(-a) = b_u - a_v$. Both $b_u$ and $a_v$ are $\frac12(\log\lambda)_{uv}$, so the left side is $0$, and so is $FK$.
4. Here $\log\lambda = \log 4 - 2\log(1 - r^2)$ with $r^2 = u^2 + v^2$. As in @ex:egr-sphere-stereo, $\Delta\log(1 - r^2) = \frac1r\big( -2r^2/(1 - r^2) \big)' = -4/(1 - r^2)^2$. So $\Delta(\log\lambda) = 8/(1 - r^2)^2$, and $K = -\frac{8}{(1 - r^2)^2} \cdot \frac{(1 - r^2)^2}{8} = -1$. The change from $1 + r^2$ to $1 - r^2$ changes $K = 1$ into $K = -1$. This is the disc of Poincaré, which Chapter 12 names as a second picture of the half-plane of @ex:egr-half-plane.
:::

::: solution exr:egr-gradient-k
1. Write $\nabla K = \alpha\mathbf{x}_u + \beta\mathbf{x}_v$. Since $dK(\mathbf{x}_u) = K_u$ and $dK(\mathbf{x}_v) = K_v$, we have $E\alpha + F\beta = K_u$ and $F\alpha + G\beta = K_v$. So $\alpha = (GK_u - FK_v)/D$ and $\beta = (EK_v - FK_u)/D$ with $D = EG - F^2$, and
$$ \lVert \nabla K \rVert^2 = \langle \nabla K, \alpha\mathbf{x}_u + \beta\mathbf{x}_v \rangle = \alpha K_u + \beta K_v = \frac{GK_u^2 - 2FK_uK_v + EK_v^2}{D} . $$
If $\boldsymbol{\varphi}$ is a local isometry and $\mathbf{x}$ a chart, then $\boldsymbol{\varphi} \circ \mathbf{x}$ has the same $E$, $F$, $G$, and by @eq:egr-keeps-k the same function $K(u, v)$. So the formula gives the same value at corresponding points.
2. On both surfaces $K = -(1 + u^2)^{-2}$, $K_u = 4u/(1 + u^2)^3$, $K_v = 0$ and $F = 0$, so $\lVert \nabla K \rVert^2 = K_u^2/E$. On $S_1$, $E = (1 + u^2)/u^2$ and $\lVert \nabla K \rVert^2 = 16u^4/(1 + u^2)^7$. On $S_2$, $E = 1$ and $\lVert \nabla K \rVert^2 = 16u^2/(1 + u^2)^6$.
3. As in the proof of @prop:egr-same-k-not-isometric, a local isometry maps $\mathbf{x}(u, v)$ to a point $\mathbf{y}(u, b)$ with the same $u$, because it keeps $K$. By part 1 it also keeps $\lVert \nabla K \rVert^2$, so $16u^4/(1 + u^2)^7 = 16u^2/(1 + u^2)^6$, that is, $u^2 = 1 + u^2$. This is false at every point.
:::

::: solution exr:egr-constant-principal
1. By @ex:egr-codazzi-lines, $0 = (k_1)_v = \frac{E_v}{2E}(k_2 - k_1)$, and $k_2 \ne k_1$. So $E_v = 0$.
2. By @thm:gmap-weingarten with $F = f = 0$, $a_{11} = -e/E = -c$ and $a_{21} = 0$, so $\mathbf{N}_u = -c\,\mathbf{x}_u$. Then $(\mathbf{x} + \mathbf{N}/c)_u = \mathbf{x}_u - \mathbf{x}_u = \mathbf{0}$.
3. Since $E$ depends on $u$ only, $s = \int\sqrt{E}\,du$ is a new coordinate, and the chart in $s$, $v$ has $E = 1$, $F = 0$, $f = 0$, and still $e/E = c$. Now $E_u = E_v = 0$, so $\Gamma^1_{11} = \Gamma^2_{11} = 0$ by @eq:egr-christoffel-orthogonal, and @eq:egr-frame gives $\mathbf{x}_{uu} = e\mathbf{N} = c\mathbf{N}$. By part 2, $\mathbf{N} = c(\mathbf{m} - \mathbf{x})$, so $\mathbf{x}_{uu} = -c^2(\mathbf{x} - \mathbf{m})$. Let $\mathbf{y} = \mathbf{x} - \mathbf{m}$ along the curve. Then $\mathbf{y}'' = -c^2\mathbf{y}$, so $\mathbf{y}(u) = \mathbf{y}_0\cos cu + (\mathbf{y}_0'/c)\sin cu$. Here $\mathbf{y}_0 = -\mathbf{N}/c$ has the length $1/\lvert c \rvert$ and $\mathbf{y}_0' = \mathbf{x}_u$ is a unit vector orthogonal to it. So $\mathbf{y}$ runs on a circle of radius $1/\lvert c \rvert$ with centre $\mathbf{0}$, and $\mathbf{x}$ on the circle with centre $\mathbf{m}$.
4. By @eq:gmap-torus, $g/G = -1/R$ is constant and $e/E = -\cos v/(A + R\cos v)$ is never equal to it, since $A > 0$. With the roles of $u$ and $v$ exchanged, part 3 gives the circles $u = u_0$ of radius $R$, the meridians. Their centres $\mathbf{x} - R\mathbf{N}$ lie on the circle of radius $A$ in the $xy$-plane.
:::

::: solution exr:egr-normal-mixed
1. Differentiate $\langle \mathbf{N}_u, \mathbf{x}_u \rangle = -e$ in $v$ and $\langle \mathbf{N}_v, \mathbf{x}_u \rangle = -f$ in $u$:
$$ \langle \mathbf{N}_{uv}, \mathbf{x}_u \rangle = -e_v - \langle \mathbf{N}_u, \mathbf{x}_{uv} \rangle , \qquad \langle \mathbf{N}_{vu}, \mathbf{x}_u \rangle = -f_u - \langle \mathbf{N}_v, \mathbf{x}_{uu} \rangle . $$
By @eq:egr-frame and $\langle \mathbf{N}_u, \mathbf{N} \rangle = 0$, $\langle \mathbf{N}_u, \mathbf{x}_{uv} \rangle = -e\Gamma^1_{12} - f\Gamma^2_{12}$ and $\langle \mathbf{N}_v, \mathbf{x}_{uu} \rangle = -f\Gamma^1_{11} - g\Gamma^2_{11}$. The difference is the claimed expression.
2. In the same way, from $\langle \mathbf{N}_u, \mathbf{x}_v \rangle = -f$ and $\langle \mathbf{N}_v, \mathbf{x}_v \rangle = -g$,
$$ \langle \mathbf{N}_{uv} - \mathbf{N}_{vu}, \mathbf{x}_v \rangle = g_u - f_v + e\,\Gamma^1_{22} + f\,(\Gamma^2_{22} - \Gamma^1_{12}) - g\,\Gamma^2_{12} . $$
3. Differentiate $\langle \mathbf{N}_u, \mathbf{N} \rangle = 0$ in $v$: $\langle \mathbf{N}_{uv}, \mathbf{N} \rangle = -\langle \mathbf{N}_u, \mathbf{N}_v \rangle$. In the same way $\langle \mathbf{N}_{vu}, \mathbf{N} \rangle = -\langle \mathbf{N}_v, \mathbf{N}_u \rangle$, the same number. Since $\mathbf{x}_u$, $\mathbf{x}_v$, $\mathbf{N}$ are a basis, $\mathbf{N}_{uv} - \mathbf{N}_{vu} = \mathbf{0}$ holds exactly when the expressions of parts 1 and 2 are zero, and these are the two lines of @eq:egr-codazzi. So @thm:schwarz for $\mathbf{N}$ gives the Codazzi-Mainardi equations a second time and nothing more.
:::

::: solution exr:egr-gauss1827
1. With $F = 0$, Gauss's formula reads $4E^2G^2k = E(E_qG_q + G_p^2) + G(E_pG_p + E_q^2) - 2EG(E_{qq} + G_{pp})$. Divide by $4E^2G^2$ and put $p = u$, $q = v$:
$$ k = -\frac{E_{vv} + G_{uu}}{2EG} + \frac{E_vG_v + G_u^2}{4EG^2} + \frac{E_uG_u + E_v^2}{4E^2G} . $$
This is the second display in the proof of @thm:egr-orthogonal with the bracket multiplied out.
2. Let $D = EG - F^2$. Expand the first determinant of @eq:egr-brioschi along its first row:
$$ \big( -\tfrac12E_{vv} + F_{uv} - \tfrac12G_{uu} \big)D - \tfrac12E_u\big( (F_v - \tfrac12G_u)G - \tfrac12FG_v \big) + (F_u - \tfrac12E_v)\big( (F_v - \tfrac12G_u)F - \tfrac12EG_v \big) . $$
The second determinant is $-\frac14E_v^2G + \frac12FE_vG_u - \frac14EG_u^2$. Four times the difference is
$$ \begin{aligned} &{-2}D(E_{vv} - 2F_{uv} + G_{uu}) + E(E_vG_v - 2F_uG_v + G_u^2) \\ &\quad + G(E_uG_u - 2E_uF_v + E_v^2) + F(E_uG_v - E_vG_u - 2E_vF_v + 4F_uF_v - 2F_uG_u) . \end{aligned} $$
With $p = u$ and $q = v$ this is the right side of Gauss's formula, term by term.
3. Let $\boldsymbol{\varphi}$ be a local isometry that is one to one on a region $R = \mathbf{x}(Q)$ in a chart $\mathbf{x}$. Then $\boldsymbol{\varphi}(R) = (\boldsymbol{\varphi} \circ \mathbf{x})(Q)$, and the chart $\boldsymbol{\varphi} \circ \mathbf{x}$ has the same $E$, $F$, $G$. By @eq:egr-keeps-k it also has the same function $K(u, v)$. So $\iint_R K\,dA$ and $\iint_{\boldsymbol{\varphi}(R)} \bar K\,dA$ are the same integral $\iint_Q K\sqrt{EG - F^2}\,du\,dv$.
:::

::: solution exr:egr-brioschi1852
1. The chart normal is $\mathbf{N} = \mathbf{x}_u \times \mathbf{x}_v/\sqrt{EG - F^2}$, so $e = \langle \mathbf{x}_{uu}, \mathbf{x}_u \times \mathbf{x}_v \rangle/\sqrt{EG - F^2} = D/\sqrt{EG - F^2}$, and the same for $f$ and $g$. Then $(DD_1 - D'^2)/(EG - F^2)^2 = (eg - f^2)/(EG - F^2)$, which is $K$ by @eq:gcv-formulas. The radii of curvature are $1/\lvert k_i \rvert$, and $1/(R_1R_2)$ carries the sign of $K$.
2. For $\mathbf{x} = (u, v, h)$ the rows $\mathbf{x}_u = (1, 0, h_u)$ and $\mathbf{x}_v = (0, 1, h_v)$ and the second derivatives $(0, 0, h_{uu})$, $(0, 0, h_{uv})$, $(0, 0, h_{vv})$ give $D = h_{uu}$, $D' = h_{uv}$, $D_1 = h_{vv}$. Also $EG - F^2 = (1 + h_u^2)(1 + h_v^2) - h_u^2h_v^2 = 1 + h_u^2 + h_v^2 = w^2$. So $K = (h_{uu}h_{vv} - h_{uv}^2)/w^4$.
3. Since $s_u = s_v = 1/\sqrt2$ and $t_u = -t_v = 1/\sqrt2$, the plane chart has $\mathbf{x}_u = (1, 1, 0)/\sqrt2$ and $\mathbf{x}_v = (1, -1, 0)/\sqrt2$, and the cylinder chart has $\mathbf{y}_u = (-\sin s, \cos s, 1)/\sqrt2$ and $\mathbf{y}_v = (-\sin s, \cos s, -1)/\sqrt2$. Both have $E = G = 1$ and $F = 0$. The plane chart has all second derivatives zero, so $\langle \mathbf{x}_{uu}, \mathbf{x}_{vv} \rangle = \lvert \mathbf{x}_{uv} \rvert^2 = 0$. The cylinder chart has $\mathbf{y}_{uu} = \mathbf{y}_{uv} = \mathbf{y}_{vv} = -\frac12(\cos s, \sin s, 0)$, so both numbers are $\frac14$. The difference is $0$ for both charts, as the formula $-\frac12E_{vv} + F_{uv} - \frac12G_{uu} = 0$ says.
:::

::: solution exr:egr-codazzi1868
1. By @eq:egr-christoffel-orthogonal the right side of the first line of @eq:egr-codazzi is
$$ e\frac{E_v}{2E} + f\Big( \frac{G_u}{2G} - \frac{E_u}{2E} \Big) + g\frac{E_v}{2G} , $$
which is the first claimed line. The right side of the second line is $-e\frac{G_u}{2E} + f\big( \frac{G_v}{2G} - \frac{E_v}{2E} \big) - g\frac{G_u}{2G}$, and the second claimed line is this equation multiplied by $-1$.
2. With $f = 0$ the lines are $e_v = \frac{E_v}{2}(k_1 + k_2)$ and $g_u = \frac{G_u}{2}(k_1 + k_2)$. With $e = k_1E$ and $g = k_2G$ they become $(k_1)_v = \frac{E_v}{2E}(k_2 - k_1)$ and $(k_2)_u = \frac{G_u}{2G}(k_1 - k_2)$.
3. Since $k_1$ and $k_2$ are constant, part 2 gives $E_v(k_2 - k_1) = 0$ and $G_u(k_1 - k_2) = 0$, so $E_v = G_u = 0$. Then both terms of @eq:egr-orthogonal are zero, and $k_1k_2 = K = 0$. So one principal curvature is $0$ and the other is a constant $c \ne 0$. Now $E$ depends on $u$ only and $G$ on $v$ only, so new coordinates $\int\sqrt E\,du$ and $\int\sqrt G\,dv$ give $E = G = 1$, $F = 0$. Say $k_2 = 0$. Then $e = c$ and $f = g = 0$, which are the forms of a cylinder of radius $1/\lvert c \rvert$ (@exr:egr-bonnet1867). By @thm:egr-bonnet-unique such charts are pieces of circular cylinders.
:::

::: solution exr:egr-bonnet1867
1. $E$, $F$, $G$ are constant, so all Christoffel symbols are zero, and $eg - f^2 = 0$. So both sides of @eq:egr-gauss are $0$. The Codazzi-Mainardi equations reduce to $e_v = f_u = 0$ and $f_v = g_u$, which holds. So they hold exactly when $e_v = 0$, that is, when $e$ depends on $u$ only, since the disc meets each line $u = u_0$ in a segment.
2. By @thm:gmap-weingarten, $a_{11} = -c$ and $a_{12} = a_{21} = a_{22} = 0$. So the frame satisfies $\mathbf{x}_{uu} = c\mathbf{N}$, $\mathbf{x}_{uv} = \mathbf{x}_{vv} = \mathbf{0}$, $\mathbf{N}_u = -c\,\mathbf{x}_u$ and $\mathbf{N}_v = \mathbf{0}$. Since both derivatives of $\mathbf{x}_v$ are zero, $\mathbf{x}_v = \mathbf{b}$ is constant, with $\lvert \mathbf{b} \rvert^2 = G = 1$. Also $\mathbf{x}_{uuu} = c\mathbf{N}_u = -c^2\mathbf{x}_u$, and $\mathbf{x}_u$ depends on $u$ only. So $\mathbf{x}_u = \mathbf{p}\cos cu + \mathbf{q}\sin cu$, where $\mathbf{p}$ and $c\mathbf{q}$ are the values of $\mathbf{x}_u$ and $\mathbf{x}_{uu} = c\mathbf{N}$ at $u = 0$. Then $\mathbf{p}$, $\mathbf{q}$, $\mathbf{b}$ are orthonormal, and
$$ \mathbf{x}(u, v) = \mathbf{m} + \frac1c\big( \mathbf{p}\sin cu - \mathbf{q}\cos cu \big) + v\,\mathbf{b} $$
for a constant point $\mathbf{m}$. This is the cylinder of radius $1/\lvert c \rvert$ with the axis $\mathbf{m} + v\mathbf{b}$.
3. As in part 2, $\mathbf{x}_v = \mathbf{b}$ is a constant unit vector, $\mathbf{x}_u = \mathbf{T}(u)$ depends on $u$ only, $\mathbf{N}$ depends on $u$ only, and $\mathbf{T}' = e\mathbf{N}$, $\mathbf{N}' = -e\mathbf{T}$. So $\mathbf{x}(u, v) = \boldsymbol{\gamma}(u) + v\mathbf{b}$ with $\boldsymbol{\gamma}(u) = \mathbf{x}(u, 0)$. Since $\langle \boldsymbol{\gamma}, \mathbf{b} \rangle' = \langle \mathbf{T}, \mathbf{b} \rangle = F = 0$, the curve $\boldsymbol{\gamma}$ lies in a plane orthogonal to $\mathbf{b}$. It has unit speed, and $\mathbf{T}' = e\mathbf{N}$ with a unit vector $\mathbf{N}$ in that plane, so its curvature is $\lvert e(u) \rvert$. For $e(u) = u$ the curvature at arc length $u$ is $\lvert u \rvert$, and the curve is the clothoid.
:::

::: solution exr:egr-brioschi-compute
1. The errors are:

| $v$ | $h = 10^{-3}$ | $h = 10^{-4}$ | $h = 10^{-3}v$ |
|---|---|---|---|
| $1$ | $3.00 \cdot 10^{-6}$ | $3.16 \cdot 10^{-8}$ | $3.00 \cdot 10^{-6}$ |
| $0.1$ | $3.00 \cdot 10^{-4}$ | $3.00 \cdot 10^{-6}$ | $3.00 \cdot 10^{-6}$ |
| $0.01$ | $3.13 \cdot 10^{-2}$ | $3.00 \cdot 10^{-4}$ | $3.00 \cdot 10^{-6}$ |

They agree with $3(h/v)^2$. The map $(u, v) \mapsto (cu, cv)$ multiplies $E$ and $G$ by $1/c^2$ and keeps the form of the metric. The nine samples at $(0, cv)$ with the step $ch$ are the samples at $(0, v)$ with the step $h$ divided by $c^2$, and the formula of `BrioschiK` gives the same number for both, up to rounding. So the error depends on $h/v$ only. Near the edge $v = 0$ the step must shrink with $v$.

2. The exact value is $K = 0.2633693$. The errors are:

| $h_1$ | $h_2 = 10^{-2}$ | $h_2 = 10^{-3}$ | $h_2 = 10^{-4}$ |
|---|---|---|---|
| $10^{-3}$ | $2.1 \cdot 10^{-6}$ | $5.7 \cdot 10^{-8}$ | $8.1 \cdot 10^{-7}$ |
| $10^{-5}$ | $2.0 \cdot 10^{-6}$ | $5.1 \cdot 10^{-6}$ | $9.4 \cdot 10^{-4}$ |
| $10^{-7}$ | $3.4 \cdot 10^{-6}$ | $3.2 \cdot 10^{-4}$ | $5.5 \cdot 10^{-3}$ |

The best pair is $h_1 = h_2 = 10^{-3}$. `Induced` computes $\mathbf{x}_u$ and $\mathbf{x}_v$ by central differences, so the metric has an error of order $h_1^2$ that changes smoothly with the point, and a rounding error of order $\varepsilon/h_1$ that does not. The second differences of `BrioschiK` divide the second part by $h_2^2$, so it gives an error of order $\varepsilon/(h_1h_2^2)$, which grows as both steps shrink. For $h_2 = 10^{-2}$ the error $h_2^2$ of the second differences is larger than this. The shape operator of @alg:gcv-curvatures differentiates the chart only twice and has the error $4.9 \cdot 10^{-9}$ at this point. `BrioschiK` of an induced metric differentiates the chart three times in effect, and it loses accuracy for this reason.
:::

::: solution exr:egr-lean
In the first example, put both sides over the denominator $D = EG - F^2$ with `field_simp` and compare the numerators with `ring`. This is the computation in the proof of @thm:egr-gauss-equation and the identity $e\,a_{12} - f\,a_{11} = FK$ after it. In the second, `Matrix.det_fin_three` expands both determinants, and `ring` finishes.

```lean
example (E F G e f g : ℝ) (hD : E * G - F ^ 2 ≠ 0) :
    e * ((f * F - g * E) / (E * G - F ^ 2)) - f * ((e * F - f * E) / (E * G - F ^ 2))
        = -E * ((e * g - f ^ 2) / (E * G - F ^ 2)) ∧
      e * ((g * F - f * G) / (E * G - F ^ 2)) - f * ((f * F - e * G) / (E * G - F ^ 2))
        = F * ((e * g - f ^ 2) / (E * G - F ^ 2)) := by
  constructor
  · field_simp
    ring
  · field_simp
    ring

example (E G Eu Ev Gu Gv Evv Guu : ℝ) :
    Matrix.det !![-Evv / 2 - Guu / 2, Eu / 2, -Ev / 2; -Gu / 2, E, 0; Gv / 2, 0, G]
        - Matrix.det !![0, Ev / 2, Gu / 2; Ev / 2, E, 0; Gu / 2, 0, G]
      = -(Evv + Guu) * E * G / 2 + (Eu * Gu * G + Ev * Gv * E + Ev ^ 2 * G + Gu ^ 2 * E) / 4 := by
  simp [Matrix.det_fin_three]
  ring
```
:::
