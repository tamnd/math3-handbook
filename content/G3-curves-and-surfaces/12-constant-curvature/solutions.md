---
title: Solutions
---

## Check yourself

::: answer chk:ccs-revolution
1. At $s = \pi/2$ the velocity of the profile is $(\varphi', \psi') = (-\frac12, \frac{\sqrt3}{2})$. Its angle with the axis direction $(0, 1)$ has the cosine $\frac{\sqrt3}{2}$, so it is $\pi/6$.
2. The ends are at $s = \pm\operatorname{arsinh} 1$, where $\varphi = \cosh(\operatorname{arsinh} 1) = \sqrt{1 + 1} = \sqrt2$.
3. The half with $z \ge 0$ is the part with $\pi/2 \le v < \pi$. There $x = \sin v$ and $\cos v = -\sqrt{1 - x^2}$. Also $\tan\frac{v}{2} = (1 - \cos v)/\sin v = (1 + \sqrt{1 - x^2})/x$, and its logarithm is $\operatorname{arcosh}(1/x)$, since $\operatorname{arcosh} y = \log(y + \sqrt{y^2 - 1})$.
:::

::: answer chk:ccs-minding
1. The geodesics from the north pole are the meridians, and $\rho$ is the angle from the pole. The point is $(\sin\rho\cos\theta, \ \sin\rho\sin\theta, \ \cos\rho)$, with the metric $d\rho^2 + \sin^2\rho\,d\theta^2$. So $\sqrt{G} = \sin\rho$, the case $K = 1$ of @eq:ccs-polar-metric.
2. The sphere of radius $2$ has $K = \frac14$ and the unit sphere has $K = 1$. An isometry keeps $K$ by the Theorema Egregium.
3. The circle is $\rho = \text{const}$ in polar coordinates, with the length $\int_0^{2\pi} \sqrt{G}\,d\theta = 2\pi\sinh\rho$. This is more than the length $2\pi\rho$ in the plane.
:::

::: answer chk:ccs-hyperbolic-plane
1. On the segment $v = 1$, so its length is $\int_0^a du = a$.
2. The centre $(c, 0)$ has the same distance from both points, so $c = 1$. The geodesic is the half-circle $(u - 1)^2 + v^2 = 2$.
3. The area is $\pi - (\frac{\pi}{2} + \frac{\pi}{4} + \frac{\pi}{6}) = \pi - \frac{11\pi}{12} = \frac{\pi}{12}$.
:::

::: answer chk:ccs-liebmann
1. The spindle without its vertices is not compact, and with its vertices it is not a regular surface. The cylinder is not compact.
2. Here $k_2 = \cos v/(2 + \cos v)$ is largest at $v = 0$, on the outer equator, where $k_2 = \frac13$ and $K = k_1k_2 = \frac13$. The lemma needs a minimum of $k_2$, and this is a maximum. The minimum of $k_2$ is at $v = \pi$, where $K = -1 \le 0$, as the lemma says.
3. If $H$ were constant, the ellipsoid would be a sphere. So $H$ is not constant on it.
:::

::: answer chk:ccs-hilbert
1. All four fail. For condition 3, the geodesic from $p \ne \mathbf{0}$ toward the origin is a segment that stops at the origin, so $\exp_p$ is not defined on all of $T_pS$, for each $p$.
2. If $\theta$ were constant, then $\theta_{uv} = 0$, while $\sin\theta > 0$ for $0 < \theta < \pi$.
3. The map $\mathbf{x}$ is a diffeomorphism, so $\mathbf{x}^{-1}$ is continuous and maps the compact disc to a compact set of $\mathbb{R}^2$. A compact set is bounded, so it lies in some square.
:::

::: answer chk:ccs-beyond
1. The curvature tends to $0$ as $v \to \pm\infty$, so there is no $\delta > 0$ with $K \le -\delta$ on the whole helicoid.
2. By @thm:gcv-compact-elliptic a compact surface of class $C^2$ has a point with $K > 0$. An isometric image of the flat torus has $K = 0$ at each point, by the Theorema Egregium.
3. No. Each curve has the length $2\pi$, and the circle has the length $2\pi r < 2\pi$. Length is not continuous under uniform convergence.
:::

## Exercises

::: solution exr:ccs-pseudosphere-curvature
1. Here $\mathbf{x}_v = (\cos v\cos\lambda, \ \cos v\sin\lambda, \ \cos^2 v/\sin v)$, since $-\sin v + 1/\sin v = \cos^2 v/\sin v$, and $\mathbf{x}_\lambda = \sin v\,(-\sin\lambda, \ \cos\lambda, \ 0)$. So $E = \cos^2 v + \cos^4 v/\sin^2 v = \cos^2 v/\sin^2 v = \cot^2 v$, $F = 0$ and $G = \sin^2 v$.
2. The vector $\mathbf{N}$ has length $1$, and $\mathbf{N} \cdot \mathbf{x}_v = \cos^2 v - \cos^2 v = 0$ and $\mathbf{N} \cdot \mathbf{x}_\lambda = 0$. The derivative of $\cos^2 v/\sin v$ is $-\cos v\,(1 + \sin^2 v)/\sin^2 v$. So
$$ e = \mathbf{x}_{vv} \cdot \mathbf{N} = -\sin v\cos v + \frac{\cos v\,(1 + \sin^2 v)}{\sin v} = \frac{\cos v}{\sin v} = \cot v . $$
Also $\mathbf{x}_{v\lambda} = \cos v\,(-\sin\lambda, \cos\lambda, 0)$ gives $f = 0$, and $\mathbf{x}_{\lambda\lambda} = -\sin v\,(\cos\lambda, \sin\lambda, 0)$ gives $g = -\sin v\cos v$.
3. $K = (eg - f^2)/(EG - F^2) = -\cos^2 v/(\cot^2 v\sin^2 v) = -1$.
:::

::: solution exr:ccs-tractrix-length
1. By the formula for $\boldsymbol{\beta}'$ in @sec:ccs-revolution, $\lVert \boldsymbol{\beta}' \rVert = \lvert \cos v \rvert/\sin v$, and $\int_{\pi/2}^{v} \cos t/\sin t\,dt = \log\sin v$. On both halves the length is $\lvert \log\sin v \rvert$.
2. The point is $v = 5\pi/6$, with the length $\log 2$. The height is $\cos\frac{5\pi}{6} + \log\tan\frac{5\pi}{12} = -\frac{\sqrt3}{2} + \log(2 + \sqrt3) \approx 0.451$.
3. Here $s = -\log\sin v$ and $\tan\frac{v}{2} = \sin v/(1 + \cos v)$. With $\sin^2 v = (1 - \cos v)(1 + \cos v)$,
$$ s - z = -2\log\sin v + \log(1 + \cos v) - \cos v = -\log(1 - \cos v) - \cos v , $$
which tends to $-\log 2 + 1$ as $\cos v \to -1$. So the tractrix comes close to its asymptote, and the length runs ahead of the height by a fixed amount.
:::

::: solution exr:ccs-pseudosphere-area
1. In the chart of @prop:ccs-pseudosphere, $\sqrt{EG - F^2} = e^{-s}$, so the area is $\int_0^{2\pi}\int_0^\infty e^{-s}\,ds\,d\theta = 2\pi$.
2. The radius is $\varphi = e^{-s}$ and the height grows by $dz = \psi'\,ds = \sqrt{1 - e^{-2s}}\,ds$. With $t = e^{-2s}$ and $ds = -dt/(2t)$,
$$ \int_0^\infty \pi e^{-2s}\sqrt{1 - e^{-2s}}\,ds = \frac{\pi}{2}\int_0^1 \sqrt{1 - t}\,dt = \frac{\pi}{3} . $$
3. The hemisphere has the area $2\pi$ and the volume $\frac{2\pi}{3}$. So the two surfaces have the same area, and the pseudosphere bounds half the volume.
:::

::: solution exr:ccs-half-circles
1. With $u = 0$ the first equation holds. With $v = e^t$, $v'' + (0 - v'^2)/v = e^t - e^{2t}/e^t = 0$.
2. The inversion is $w = 1/\bar z$. For $z = 1 + iy$ we get $w = (1 + iy)/(1 + y^2)$, and
$$ \Big\lvert w - \frac12 \Big\rvert^2 = \frac{(1 - y^2)^2 + 4y^2}{4(1 + y^2)^2} = \frac14 . $$
For $y > 0$ the point $w$ has $\operatorname{Im} w > 0$, and each point of the half-circle comes from one $y > 0$.
3. The translation by $1$ maps the geodesic $u = 0$ to the line $u = 1$, so the half-circle $\lvert z - \frac12 \rvert = \frac12$ carries a geodesic by part 2. The dilation by $2r$ maps it to the half-circle with centre $r$ and radius $r$, and the translation by $a - r$ moves the centre to $a$.
:::

::: solution exr:ccs-distance
1. Write $\boldsymbol{\alpha} = (u, v)$ on $[a, b]$. Then
$$ \int_a^b \frac{\sqrt{u'^2 + v'^2}}{v}\,dt \ge \int_a^b \frac{\lvert v' \rvert}{v}\,dt \ge \Big\lvert \int_a^b \frac{v'}{v}\,dt \Big\rvert = \log 2 . $$
Equality holds for $u' = 0$ and $v' \ge 0$, the vertical segment.
2. The geodesic is the half-circle with centre $(1, 0)$ and radius $\sqrt2$ (@chk:ccs-hyperbolic-plane). With $u = 1 + \sqrt2\cos\phi$ and $v = \sqrt2\sin\phi$, the points are at $\phi = 3\pi/4$ and $\phi = \pi/4$. The element of length is $d\phi/\sin\phi$, so the length is
$$ \Big[ \log\tan\frac{\phi}{2} \Big]_{\pi/4}^{3\pi/4} = \log\frac{\tan(3\pi/8)}{\tan(\pi/8)} = \log\frac{\sqrt2 + 1}{\sqrt2 - 1} = 2\log(1 + \sqrt2) \approx 1.763 . $$
The horizontal segment has the length $2$, so it is longer. The geodesic rises to larger $v$, where lengths are smaller.
:::

::: solution exr:ccs-spindle-axis
1. Each rotation $R$ about the $z$-axis fixes $\mathbf{p}$ and maps $S$ to $S$, so it maps $T_{\mathbf{p}}S$ to itself. A plane through $\mathbf{0}$ that is fixed by all these rotations is the horizontal plane, since a rotation by a small angle moves each other plane.
2. Near $\mathbf{p}$, $S$ is a graph $z = h(x, y)$ over its horizontal tangent plane with $h_x = h_y = 0$ at $\mathbf{p}$ (@prop:rsf-local-graph). The profile is the curve $z = h(x, 0)$ for $x > 0$, so its unit tangent tends to $(1, 0)$, and $\lvert \varphi' \rvert \to 1$. The profile $C\cos s$ reaches the axis at $s = \pm\pi/2$, where $\lvert \varphi' \rvert = C$. So $C = 1$.
3. The spindle has $C < 1$, so its vertices would contradict part 2 if they were regular points. As for the cone of @prop:rsf-cone, the surface near a vertex is not a graph over any plane through the vertex.
:::

::: solution exr:ccs-angle-sum
1. The geodesic through $A$ and $B$ is the line $u = 0$. The half-circle through $A$ and $C$ has its centre on the perpendicular bisector $u = \frac12$, so it has the centre $(\frac12, 0)$ and the radius $\frac{\sqrt5}{2}$. The centre $(c, 0)$ of the half-circle through $B$ and $C$ has $c^2 + 4 = (1 - c)^2 + 1$, so $c = -1$, and the radius is $\sqrt5$.
2. The tangent of a half-circle is orthogonal to the radius, and angles in $\mathbb{H}$ are Euclidean angles. At $A$ the radius is $(-\frac12, 1)$, the side toward $C$ has the direction $(1, \frac12)$, and the side toward $B$ has $(0, 1)$. The cosine of the angle is $\frac12/\sqrt{5/4} = 1/\sqrt5$, so the angle is $\arctan 2$. At $B$ the directions are $(0, -1)$ and $(2, -1)$, with the same cosine. At $C$ the directions are $(-1, \frac12)$ and $(-1, 2)$, with the cosine $2/(\frac{\sqrt5}{2}\sqrt5) = \frac45$.
3. Let $\alpha = \arctan 2$. Then $\tan 2\alpha = 4/(1 - 4) = -\frac43$, so $2\alpha = \pi - \arctan\frac43$. Also $\arccos\frac45 = \arctan\frac34$. The area is
$$ \pi - 2\alpha - \arctan\frac34 = \arctan\frac43 - \arctan\frac34 = \arctan\frac{4/3 - 3/4}{1 + 1} = \arctan\frac{7}{24} \approx 0.284 . $$
:::

::: solution exr:ccs-minding-explicit
1. Let $w(s) = \tanh s + i\operatorname{sech} s$. Then $\lvert w \rvert = 1$ and $w' = \operatorname{sech}^2 s - i\operatorname{sech} s\tanh s = -i\operatorname{sech} s\,w$. So $dz = e^t w\,(dt - i\operatorname{sech} s\,ds)$ and $\lvert dz \rvert^2 = e^{2t}(dt^2 + \operatorname{sech}^2 s\,ds^2)$. With $v = \operatorname{Im} z = e^t\operatorname{sech} s$ this gives $\lvert dz \rvert^2/v^2 = \cosh^2 s\,dt^2 + ds^2$, and $dt = C\,d\theta$.
2. A meridian has a fixed $t$, so it goes to an arc of the half-circle $\lvert z \rvert = e^t$, a geodesic. A parallel has a fixed $s$, so it goes to a part of a ray from the origin. The parallel $s = 0$, the narrowest circle, goes to the line $u = 0$. The point $z$ determines $t = \log\lvert z \rvert$ and $w = z/\lvert z \rvert$, so the map is one to one on $0 \le t < 2\pi C$. The points with $\theta = 0$ and $\theta = 2\pi$ have $z(s, 2\pi) = e^{2\pi C}z(s, 0)$.
3. The geodesics through $(0, 1)$ are the line $u = 0$ and the half-circles through $(0, 1)$. Two of them meet only at $(0, 1)$, each point of $\mathbb{H}$ lies on one, and they are defined for all $t$. So $\exp$ at $(0, 1)$ is one to one and onto, and geodesic polar coordinates $(\rho, \phi)$ exist for all $\rho > 0$, with the metric $d\rho^2 + \sinh^2\rho\,d\phi^2$ of @eq:ccs-polar-metric. The map $(s, \theta) \mapsto (\rho, \phi) = (s, C\theta)$ is a local isometry. It is one to one on $0 \le \theta < 2\pi$ when $2\pi C \le 2\pi$, which holds for all conic types, since they have $C < 1$. The image is a sector of angle $2\pi C$ about $(0, 1)$, whose two sides are glued by a rotation about $(0, 1)$.
:::

::: solution exr:ccs-codazzi-lines
1. For $F = 0$ the Christoffel symbols are $\Gamma^1_{12} = E_v/2E$, $\Gamma^2_{11} = -E_v/2G$, $\Gamma^1_{22} = -G_u/2E$ and $\Gamma^2_{12} = G_u/2G$. With $f = 0$ the Codazzi-Mainardi equations become $e_v = e\Gamma^1_{12} - g\Gamma^2_{11}$ and $-g_u = e\Gamma^1_{22} - g\Gamma^2_{12}$, which are @eq:ccs-codazzi-lines. With $e = k_1E$ the first one is $(k_1)_vE + k_1E_v = \frac12 E_v(k_1 + k_2)$, so $(k_1)_vE = -\frac12 E_v(k_1 - k_2)$. With $g = k_2G$ the second is $(k_2)_uG = \frac12 G_u(k_1 - k_2)$.
2. In the chart $(\bar u, \bar v)$, $\bar E = 1$, $\bar G = (2 + \cos\bar u)^2$, $k_1 = 1$ and $k_2 = \cos\bar u/(2 + \cos\bar u)$. The first formula says $0 = 0$. For the second, $\bar G_{\bar u} = -2\sin\bar u\,(2 + \cos\bar u)$, $(k_2)_{\bar u} = -2\sin\bar u/(2 + \cos\bar u)^2$ and $k_1 - k_2 = 2/(2 + \cos\bar u)$. So
$$ \frac{2\bar G\,(k_2)_{\bar u}}{k_1 - k_2} = 2(2 + \cos\bar u)^2 \cdot \frac{-2\sin\bar u}{(2 + \cos\bar u)^2} \cdot \frac{2 + \cos\bar u}{2} = -2\sin\bar u\,(2 + \cos\bar u) = \bar G_{\bar u} . $$
3. Each point of the sphere is umbilical, so $k_1 > k_2$ fails. Then there is no chart by lines of curvature with @eq:ccs-ev-gu, and the proof does not start.
:::

::: solution exr:ccs-net-angles
1. At $\mathbf{x}(u_1, v_1)$ the two sides leave in the directions $\mathbf{x}_u$ and $\mathbf{x}_v$, with the angle $\theta_{11}$. At $\mathbf{x}(u_2, v_1)$ they leave in the directions $-\mathbf{x}_u$ and $\mathbf{x}_v$, with the angle $\pi - \theta_{21}$. At $\mathbf{x}(u_2, v_2)$ the directions are $-\mathbf{x}_u$ and $-\mathbf{x}_v$, with the angle $\theta_{22}$, and at $\mathbf{x}(u_1, v_2)$ they are $\mathbf{x}_u$ and $-\mathbf{x}_v$, with the angle $\pi - \theta_{12}$.
2. The sum is $2\pi + \theta_{11} - \theta_{21} + \theta_{22} - \theta_{12} = 2\pi + A$. In the plane the sum is $2\pi$. A quadrilateral with geodesic sides on a surface with $K = -1$ has the sum $2\pi - A$, so the sides of the net are not geodesics.
3. The exterior angles are $\pi$ minus the interior ones, with the sum $4\pi - (2\pi + A) = 2\pi - A$, and $\iint K\,dA = -A$. So $\oint \kappa_g\,ds - A + 2\pi - A = 2\pi$, and $\oint \kappa_g\,ds = 2A$.
:::

::: solution exr:ccs-sine-gordon-gauss
1. Since $E = 1$, $\mathbf{x}_{uu} \cdot \mathbf{x}_u = \frac12 E_u = 0$, and $\mathbf{x}_{uu} \cdot \mathbf{x}_v = F_u - \frac12 E_v = -\theta_u\sin\theta$. Write $\mathbf{x}_{uu} = a\mathbf{x}_u + b\mathbf{x}_v + e\mathbf{N}$ with $e = 0$. Then $a + b\cos\theta = 0$ and $a\cos\theta + b = -\theta_u\sin\theta$, so $b\sin^2\theta = -\theta_u\sin\theta$, $b = -\theta_u/\sin\theta$ and $a = \theta_u\cot\theta$. For $\mathbf{N}_u = c\mathbf{x}_u + d\mathbf{x}_v$ we have $\mathbf{N}_u \cdot \mathbf{x}_u = -e = 0$ and $\mathbf{N}_u \cdot \mathbf{x}_v = -f = -\sin\theta$. The same steps give $d = -1/\sin\theta$ and $c = \cot\theta$.
2. By @eq:ccs-frame, $(\mathbf{x}_{uv})_u = \theta_u\cos\theta\,\mathbf{N} + \sin\theta\,\mathbf{N}_u = \cos\theta\,\mathbf{x}_u - \mathbf{x}_v + \theta_u\cos\theta\,\mathbf{N}$. In $(\mathbf{x}_{uu})_v$, the derivative of $\theta_u$ gives $\theta_{uv}(\cot\theta\,\mathbf{x}_u - \mathbf{x}_v/\sin\theta)$. The other terms are $\theta_u$ times
$$ -\frac{\theta_v}{\sin^2\theta}\,\mathbf{x}_u + \cot\theta\,\mathbf{x}_{uv} + \frac{\theta_v\cos\theta}{\sin^2\theta}\,\mathbf{x}_v - \frac{\mathbf{x}_{vv}}{\sin\theta} , $$
and with $\mathbf{x}_{uv} = \sin\theta\,\mathbf{N}$ and $\mathbf{x}_{vv} = \theta_v(\cot\theta\,\mathbf{x}_v - \mathbf{x}_u/\sin\theta)$ this is $\cos\theta\,\mathbf{N}$. So $(\mathbf{x}_{uu})_v = \theta_{uv}(\cot\theta\,\mathbf{x}_u - \mathbf{x}_v/\sin\theta) + \theta_u\cos\theta\,\mathbf{N}$. The two vectors are equal, and their components along $\mathbf{x}_v$ give $-\theta_{uv}/\sin\theta = -1$.
:::

::: solution exr:ccs-pseudosphere-net
1. Here $\psi' = \sqrt{1 - e^{-2s}}$, so $k_p = \sqrt{V^2 - 1}$, and $k_m = -1/\sqrt{V^2 - 1}$. In the chart, $\mathrm{II} = k_m\,ds^2 + k_p\varphi^2\,d\lambda^2$, and $\mathrm{II} = 0$ gives $(d\lambda/ds)^2 = V^2/(V^2 - 1) = 1/(1 - e^{-2s})$. With $ds = dV/V$ this is $d\lambda = \pm dV/\sqrt{V^2 - 1}$, so $\lambda = c \pm \operatorname{arcosh} V$.
2. Along the curve, $d\sigma^2 = ds^2 + V^{-2}\,d\lambda^2 = ds^2\,V^2/(V^2 - 1)$, so $d\sigma = dV/\sqrt{V^2 - 1}$, and the length from $V = 1$ is $\operatorname{arcosh} V$. The meridian has the unit tangent $\mathbf{x}_s$, so $\cos\alpha = ds/d\sigma = \sqrt{V^2 - 1}/V$ and $\sin\alpha = 1/V$.
3. On a curve $\lambda = c + \operatorname{arcosh} V$ the value $v = c/2$ is fixed and $du = -d\operatorname{arcosh} V = -d\sigma$. On a curve $\lambda = c - \operatorname{arcosh} V$ the value $u = -c/2$ is fixed and $dv = -d\sigma$. So $u$ and $v$ are arc lengths, and $u + v = -\operatorname{arcosh} V$. The vectors $\mathbf{x}_u$ and $\mathbf{x}_v$ both point toward the edge, at the angle $\alpha$ from the meridian on its two sides, so $\theta = 2\alpha$. Then $\sin\frac{\theta}{2} = 1/V = \operatorname{sech}(u + v)$, which is the value of the kink in @ex:ccs-kink. Both half-angles lie in $(0, \pi/2)$, so the angles are equal.
4. In the chart $(u, v)$ the pseudosphere has $E = G = 1$, $F = \cos\theta$, $e = g = 0$, and $f = \sin\theta$ for one normal, since $f^2 = EG - F^2$ when $K = -1$. The surface of the kink has the same six coefficients on the half-plane $u + v < 0$, which is connected. By @thm:egr-bonnet-unique the two differ by a rigid motion.
:::

::: solution exr:ccs-compute-net
1. With $z = uv$, $\theta_u = v\,g'(z)$ and $\theta_{uv} = g'(z) + z\,g''(z)$. At $z = 0$ the equation gives $g'(0) = \sin g(0) = 1$.
2. The program gives $\theta(1, 1) \approx 2.51883$, and the ordinary differential equation of part 1 gives the same value to five digits. On the diagonal, $\theta$ reaches $\pi$ at $u = v \approx 1.364$, that is, at $uv \approx 1.862$. Past the curve $uv \approx 1.862$ there is no surface, since @alg:ccs-surface needs $0 < \theta < \pi$, and the surface has an edge there.
3. On the line $v = 0$, $\theta = \pi/2$ is constant, so $\theta_u = 0$ and $\mathbf{x}_{uu} = 0$ by @eq:ccs-frame. So $\mathbf{x}_u$ is constant and the curve is a segment. The same holds on $u = 0$, and the two segments meet at the angle $\theta(0, 0) = \pi/2$. The program gives $\mathbf{x}(1.2, 0) = (1.2, 0, 0)$ and $\mathbf{x}(0, 1.2) = (0, 1.2, 0)$ up to rounding, and $\lvert K + 1 \rvert < 4 \cdot 10^{-4}$ at the sampled points. So a surface with $K = -1$ can contain straight lines, which are asymptotic curves.
:::

::: solution exr:ccs-lean
The two bounds are sums of the eight hypotheses, so `linarith` proves them. The identity is `Real.sin_two_mul` at $x/2$, after `ring_nf` writes $2 \cdot (x/2)$ as $x$.

```lean
example (a b c d : ℝ) (ha : 0 < a) (ha' : a < Real.pi) (hb : 0 < b) (hb' : b < Real.pi)
    (hc : 0 < c) (hc' : c < Real.pi) (hd : 0 < d) (hd' : d < Real.pi) :
    -(2 * Real.pi) < a - b - c + d ∧ a - b - c + d < 2 * Real.pi ∧
    ∀ x : ℝ, 2 * Real.sin (x / 2) * Real.cos (x / 2) = Real.sin x := by
  refine ⟨by linarith, by linarith, fun x => ?_⟩
  rw [← Real.sin_two_mul]
  ring_nf
```

The upper bound uses $a < \pi$, $d < \pi$, $b > 0$ and $c > 0$. The lower bound uses $a > 0$, $d > 0$, $b < \pi$ and $c < \pi$.
:::

::: solution exr:ccs-minding-source
In @thm:ccs-minding the point $\bar p$ is free in $\bar S$, which gives two parameters. For fixed $p$ and $\bar p$ the linear isometries $L$ are the rotations and the reflections of the plane, one angle and one choice of orientation. So the isometries of a neighbourhood of $p$ into $\bar S$ form a family with three parameters, as the rigid motions of the plane and the rotations of the sphere do. This is the meaning of "in infinitely many ways". For surfaces with a curvature that is not constant the family is smaller, since an isometry must map each curve $K = c$ to a curve with the same value. The surface of revolution of the tractrix is the case $\varphi = e^{-s}$ of @thm:ccs-revolution. Since @eq:ccs-profile is linear, each surface of revolution with $K = -1$ is of one of the three types, and Minding's examples are among them.
:::

::: solution exr:ccs-beltrami-source
1. The line $u = 0$ passes through the centre of $\gamma$, so it meets $\gamma$ at $(0, 1)$ at a right angle. The distance from $(0, 1)$ to $P$ along it is $\log(e^\delta/1) = \delta$, by @exr:ccs-distance.
2. The geodesic is a half-circle through $P$ and $(1, 0)$ with its centre $(c, 0)$ on the $u$-axis. Then $(1 - c)^2 = c^2 + e^{2\delta}$, so $c = (1 - e^{2\delta})/2 < 0$. Its radius at $P$ has the direction $(\lvert c \rvert, e^\delta)$, and the tangent toward $(1, 0)$ has the direction $(e^\delta, -\lvert c \rvert)$. Its angle $\Delta$ with the downward vertical has $\tan\Delta = e^\delta/\lvert c \rvert = 2/(e^\delta - e^{-\delta}) = 1/\sinh\delta$. With $t = e^{-\delta}$, $\tan 2\arctan t = 2t/(1 - t^2) = 1/\sinh\delta$ as well, so $\tan\frac{\Delta}{2} = e^{-\delta}$. The geodesics through $P$ at a smaller angle with the downward vertical meet $\gamma$, and those at a larger angle do not.
3. By @ex:ccs-pseudosphere-map the pseudosphere corresponds to the region $v > 1$ of $\mathbb{H}$, which is a part of the whole plane. The map $\Phi$ has $\Phi(u + 2\pi k, v) = \Phi(u, v)$ for each integer $k$, so each point of the pseudosphere corresponds to infinitely many points of this region.
:::

::: solution exr:ccs-liebmann-source
1. Let $S_t$ be a bending of the unit sphere $S_0$. Each $S_t$ is isometric to $S_0$, so it is compact and connected, and it has $K = 1$ by the Theorema Egregium (@thm:egr-theorema-egregium). By @thm:ccs-liebmann it is a sphere of radius $1$, so it differs from $S_0$ by a rigid motion. So the bending does not change the shape.
2. Let $P$ be the part of the unit sphere with $\lvert s \rvert < s_0$ and $0 < \lambda < \beta$, for some $s_0 < \pi/2$ and $\beta < 2\pi$. For $\beta/2\pi < C < 1/\sin s_0$, the map $\boldsymbol{\sigma}(s, \lambda) \mapsto \mathbf{x}(s, \lambda/C)$ of @ex:ccs-spindle is an isometry of $P$ onto a part of the spindle or the bulge with the parameter $C$. As $C$ moves away from $1$, these parts bend $P$. At $s = 0$ the meridian has the curvature $C$, so for $C \ne 1$ the part is not congruent to $P$.
3. By @thm:gcv-compact-elliptic each compact surface has a point with $K > 0$. So a constant curvature of a compact surface is $1/r^2$ for some $r > 0$. The homothety by $1/r$ gives $K = 1$, and by @thm:ccs-liebmann the surface is a sphere of radius $r$.
:::

::: solution exr:ccs-hilbert-source
1. Steps 1 and 2 use only the first fundamental form, through @thm:ccs-hadamard and @eq:ccs-polar-metric. Step 3 uses the map into $\mathbb{R}^3$: the asymptotic curves come from the second fundamental form, and @lem:ccs-global-net needs them. Step 4 uses @prop:ccs-net-area for this net. The plane $\mathbb{H}$ is complete with $K = -1$ (@thm:ccs-hyperbolic-geodesics), and it has no asymptotic net, so the proof stops at Step 3.
2. It needs a regular surface in the sense of @def:rsf-regular-surface, with charts that are smooth. The proof uses derivatives of the charts only up to a fixed order, in the Codazzi-Mainardi equations and the formulas for $K$.
3. The meridians are geodesics with the arc length $s$, and a meridian from the parallel $s_1$ reaches the edge $s = 0$ after the length $s_1$. So for each $p$ the geodesic from $p$ down the meridian is not defined for all $t$, condition 3 of @thm:ccs-hopf-rinow fails, and the pseudosphere is not complete. By @exr:ccs-pseudosphere-net the principal curvature $k_m = -1/\sqrt{V^2 - 1}$ tends to $-\infty$ at the edge. On a regular surface the principal curvatures are continuous, by @prop:gcv-principal-from-kh, so they are bounded near each point. So no regular surface contains the pseudosphere and a point of its edge.
:::

::: solution exr:ccs-flat-torus-source
1. By @thm:gcv-compact-elliptic a compact regular surface has a point with $K > 0$. An isometric image of the flat torus has $K = 0$ by the Theorema Egregium. The embedding of the paper is only of class $C^1$. The Gauss curvature needs second derivatives, so neither theorem applies to it.
2. A term $c\,\ell^2$ is a quadratic form of rank $1$. It is $0$ on the direction where $\ell = 0$, and $\varepsilon(du^2 + dv^2)$ is not. So one corrugation cannot correct this defect. The squares of three linear forms in fixed directions span the three-dimensional space of quadratic forms in $du$ and $dv$. So a positive defect close to a given one is a sum of three such terms with $c > 0$, and the authors corrugate in three directions at each stage.
3. The limit is of class $C^1$, so it has a tangent plane at each point, and its normal is continuous. Each stage adds corrugations of a smaller size, so the normal oscillates at all scales. It has no derivative, and its image has the look of a fractal.
:::
