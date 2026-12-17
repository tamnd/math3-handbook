---
title: Solutions
---

## Check yourself

::: answer chk:geo-covariant
1. The normal of the plane is $(0, 0, 1)$ at all points. The field $\mathbf{w}$ lies in the $xy$-plane, so $\mathbf{w}'$ does too, and its normal part is zero. So $D\mathbf{w}/dt = \mathbf{w}'$.
2. The field $\mathbf{x}_v$ has $a = 0$ and $b = 1$. On the equator $v_0 = 0$, the system of @ex:geo-transport-latitude gives $a' = \tan 0 = 0$ and $b' = 0$, so $\mathbf{x}_v$ is parallel. On $v = \pi/4$ it gives $a' = \tan(\pi/4) = 1 \ne 0$, so $\mathbf{x}_v$ is not parallel there.
3. The vector turns by $-2\pi\sin v_0$. It becomes its negative when $2\pi\sin v_0 = \pi$, that is, at the latitude $v_0 = \pi/6$.
:::

::: answer chk:geo-geodesic-curvature
1. The acceleration of the circle lies in the plane, so $k_n = 0$. Then $\kappa_g = \pm 1/r$, with $+1/r$ when the circle runs counterclockwise as seen from $(0, 0, 1)$, since $\mathbf{N} \times \mathbf{T}$ then points to the centre.
2. Every curve on the unit sphere has $\lvert k_n \rvert = 1$. By @eq:geo-split, $\kappa_g^2 = \kappa^2 - k_n^2 = 4 - 1 = 3$, so $\lvert \kappa_g \rvert = \sqrt{3}$.
3. Here $u = r$, $v = \theta$, $E = 1$ and $G = r^2$, and the chart normal is $(0, 0, 1)$. The rays are the $u$-lines, and $E_v = 0$ gives $\kappa_g = 0$. The circles are the $v$-lines, and $\kappa_g = 2r/(2r^2) = 1/r$.
:::

::: answer chk:geo-geodesics
1. No. Its speed $2t$ is not constant, so it is not a geodesic by @prop:geo-constant-speed. Its track is the equator, which is the track of the geodesic $(\cos t, \sin t, 0)$.
2. With $\Gamma^1_{22} = -r$ and $\Gamma^2_{12} = 1/r$ the equations are $r'' - r\theta'^2 = 0$ and $\theta'' + 2r'\theta'/r = 0$. For $r = \sqrt{1 + t^2}$ we get $r' = t/r$ and $r'' = (r^2 - t^2)/r^3 = 1/r^3$. Also $\theta' = -1/(1 + t^2) = -1/r^2$, so $r\theta'^2 = 1/r^3 = r''$.
3. All of them. The circle $(\cos t, \sin t, c)$ has the acceleration $-(\cos t, \sin t, 0)$, which is normal to the cylinder, and its speed is $1$.
:::

::: answer chk:geo-clairaut
1. Here $r = \cos v$. The latitude is highest where $\theta = 0$, so $\cos v = 1/2$ and $v = \pi/3$. The geodesic is a great circle whose plane makes the angle $\pi/3$ with the plane of the equator.
2. On the cylinder $r = 1$ at all points, so $\cos\theta$ is constant. A geodesic meets all parallels at the same angle, so it is a circle, a line or a helix.
3. At the start $r = A + R = 2.8$, so $c = 2.8\cos\theta$. The geodesic stays where $r \ge \lvert c \rvert$, and the inner equator has $r = A - R = 1.2$. It reaches the inner equator exactly when $\lvert \cos\theta \rvert < 1.2/2.8 = 3/7$. For $\lvert \cos\theta \rvert = 3/7$ it would be tangent to the inner equator, which is a geodesic, so by uniqueness it only comes closer and closer to it.
:::

::: answer chk:geo-exponential
1. The geodesics of the plane are the lines $\mathbf{p} + t\mathbf{w}$, so $\exp_{\mathbf{p}}(\mathbf{w}) = \mathbf{p} + \mathbf{w}$ on all of $T_{\mathbf{p}}S$. The geodesic polar coordinates are the polar coordinates about $\mathbf{p}$, with $G = \rho^2$.
2. By @eq:geo-exp-sphere, $\exp_{\mathbf{p}}(\pi/2, 0, 0) = \cos(\pi/2)\,\mathbf{p} + \sin(\pi/2)\,(1, 0, 0) = (1, 0, 0)$, and $\exp_{\mathbf{p}}(2\pi, 0, 0) = \mathbf{p}$.
3. Two. A geodesic from $\mathbf{p}$ is a helix, a circle or a line. To end at the same height it must be the circle, and it can run along it in two directions.
:::

::: answer chk:geo-shortest
1. $d(\mathbf{p}, -\mathbf{p}) = \pi$. Each half great circle from $\mathbf{p}$ to $-\mathbf{p}$ is a shortest curve, so there are infinitely many, one for each unit vector of $T_{\mathbf{p}}S$.
2. The length is $1 + 2 = 3$. The energy is $\frac12(1 + 4) = 5/2$. Then $L^2 = 9 < 2 \cdot 2 \cdot 5/2 = 10$, since the speed is not constant.
3. If the ends may move, the length changes with the ends too, even along a geodesic. In the proof, the integration by parts gives terms $\langle \mathbf{W}, \boldsymbol{\alpha}' \rangle$ at $a$ and at $b$, which vanish only when $\mathbf{W}(a) = \mathbf{W}(b) = \mathbf{0}$. For example, a segment of the plane gets longer at the first order when we move one end along it.
:::

::: answer chk:geo-polar-curvature
1. $g_{\rho\rho} = -\sin\rho$ and $K = 1$, so $g_{\rho\rho} + Kg = 0$. Also $g(0) = 0$ and $g_\rho(0) = 1$.
2. Here $2\pi r = 0.628319$. By @eq:geo-circumference, $K(\mathbf{p}) \approx \frac{3}{\pi} \cdot \frac{0.628319 - 0.6280}{0.001} \approx 0.30$.
3. Here $g = \rho + \rho^2$, so $g_{\rho\rho} = 2$. In geodesic polar coordinates $g_{\rho\rho}(0, \theta) = 0$ by @eq:geo-g-taylor. Equally, @eq:geo-jacobi would give $K = -2/(\rho + \rho^2)$, which is not bounded near $\mathbf{p}$.
:::

::: answer chk:geo-numeric
1. One step needs four values of $\mathbf{f}$, so four evaluations of the symbols. One iteration of @alg:geo-shooting integrates five geodesics, at $\mathbf{w}$ and at $\mathbf{w} \pm \delta\mathbf{e}_j$, so it needs $20n$ evaluations.
2. A geodesic has constant speed by @prop:geo-constant-speed. The exact solution is not known, but the drift of the speed along the computed curve shows the error of the integration. A wrong symbol usually destroys the constant speed too.
3. Then $\mathbf{F}(\mathbf{0}) = \mathbf{0}$, so the method stops at once with $\mathbf{w} = \mathbf{0}$ and the miss $0$. The geodesic is the constant curve at $\mathbf{p}$.
:::

## Exercises

::: solution exr:geo-sphere-equations
1. The symbols that are not zero are $\Gamma^1_{12} = -\tan v$ and $\Gamma^2_{11} = \sin v\cos v$. So @eq:geo-equations is $u'' - 2\tan v\,u'v' = 0$ and $v'' + \sin v\cos v\,u'^2 = 0$.
2. On $(t, 0)$, $u'' = v'' = 0$ and $\sin 0 = 0$. On $(u_0, t)$, $u' = 0$ and $v'' = 0$. Both equations hold.
3. $(u'\cos^2 v)' = \cos^2 v\,u'' - 2\sin v\cos v\,u'v' = \cos^2 v\,(u'' - 2\tan v\,u'v')$. So the first equation says that $u'\cos^2 v = \varphi^2 u'$ is constant. This is Clairaut's relation @eq:geo-clairaut-integral for $\varphi = \cos v$.
:::

::: solution exr:geo-torus-kg
1. Let $\varphi = A + R\cos v$. Then $E = \varphi^2$, $G = R^2$ and $E_v = -2R\varphi\sin v$. By @eq:geo-kg-lines, $\kappa_g = 2R\varphi\sin v_0/(2\varphi^2R) = \sin v_0/(A + R\cos v_0)$.
2. The parallels with $\sin v_0 = 0$: the outer equator $v_0 = 0$ and the inner equator $v_0 = \pi$.
3. $\kappa = 1/(A + R\cos v_0)$, so $k_n^2 = \kappa^2 - \kappa_g^2 = \cos^2 v_0/(A + R\cos v_0)^2$. So $\lvert k_n \rvert = \lvert \cos v_0 \rvert/(A + R\cos v_0)$. The parallels are lines of curvature of the torus, and this is the absolute value of the principal curvature in the direction of the parallels.
:::

::: solution exr:geo-cylinder-transport
1. $E = G = 1$ and $F = 0$ are constant, so all symbols are zero by @prop:egr-christoffel-formulas. Directly, $\mathbf{x}_{uu} = -(\cos u, \sin u, 0)$ is normal and $\mathbf{x}_{uz} = \mathbf{x}_{zz} = \mathbf{0}$.
2. With zero symbols @eq:geo-transport-system says $a' = b' = 0$. So a field is parallel exactly when its components are constant. Around the circle the basis $\mathbf{x}_u$, $\mathbf{x}_z$ returns to its start, so each vector returns to itself.
3. The helix is $\mathbf{x}(t, t)$, with the tangent $\mathbf{x}_u + \mathbf{x}_z$, that is, $a = b = 1$. The field $\mathbf{x}_z$ has $a = 0$ and $b = 1$. Both have constant components, so both are parallel. The first fact says again that the helix is a geodesic.
:::

::: solution exr:geo-helix
1. A geodesic $(\cos(u_0 + at), \sin(u_0 + at), z_0 + bt)$ with $\boldsymbol{\gamma}(0) = \mathbf{p}$ has $z_0 = 0$ and $u_0 \in 2\pi\mathbb{Z}$, and we can take $u_0 = 0$. Then $\boldsymbol{\gamma}(1) = \mathbf{q}$ gives $b = h$ and $a = 2\pi k$ with $k \in \mathbb{Z}$. The speed is $\sqrt{a^2 + b^2}$, so $L(\boldsymbol{\gamma}_k) = \sqrt{4\pi^2k^2 + h^2}$.
2. Let $\boldsymbol{\alpha} = (\cos u, \sin u, z)$ with $u$ continuous and piecewise smooth. Its speed is $\sqrt{u'^2 + z'^2} \ge \lvert z' \rvert$, so $L(\boldsymbol{\alpha}) \ge \int \lvert z' \rvert \ge z(b) - z(a) = h$. Since $L(\boldsymbol{\gamma}_0) = h$, the segment $\boldsymbol{\gamma}_0$ is shortest, and the others are longer. So only $\boldsymbol{\gamma}_0$ is a shortest curve.
3. Now $a = (2k + 1)\pi$, and the lengths are $\sqrt{(2k + 1)^2\pi^2 + h^2}$. The least is $\sqrt{\pi^2 + h^2}$, for $k = 0$ and $k = -1$. For a curve $\boldsymbol{\alpha}$ from $\mathbf{p}$ to $\mathbf{q}'$ the plane curve $(u, z)$ goes from $(0, 0)$ to $((2m + 1)\pi, h)$ for some $m \in \mathbb{Z}$. It has the same length as $\boldsymbol{\alpha}$, so $L(\boldsymbol{\alpha}) \ge \sqrt{(2m + 1)^2\pi^2 + h^2} \ge \sqrt{\pi^2 + h^2}$. Equality needs a segment with $m \in \{0, -1\}$, so there are exactly two shortest curves, the halves of the two helices.
:::

::: solution exr:geo-holonomy
1. Let $\boldsymbol{\gamma}$ be a geodesic and $\mathbf{w}$ parallel along it. Both $\boldsymbol{\gamma}'$ and $\mathbf{w}$ are parallel, so $\langle \mathbf{w}, \boldsymbol{\gamma}' \rangle$, $\lVert \mathbf{w} \rVert$ and $\lVert \boldsymbol{\gamma}' \rVert$ are constant by @thm:geo-transport-isometry. So the angle between them is constant.
2. On the first arc $(\sin t, 0, \cos t)$, the vector $(1, 0, 0)$ is the tangent at $\mathbf{n}$, so it stays the unit tangent and arrives at $\mathbf{a}$ as $(0, 0, -1)$. The second arc $(\cos t, \sin t, 0)$ has the tangent $(0, 1, 0)$ at $\mathbf{a}$, and $(0, 0, -1)$ is orthogonal to it. By part 1 the field stays a unit vector orthogonal to the tangent, and by continuity it stays $(0, 0, -1)$, which is tangent to the sphere along the equator. On the third arc $(0, \cos t, \sin t)$ the vector $(0, 0, -1)$ is minus the tangent at $\mathbf{b}$. So it stays minus the tangent, and at $\mathbf{n}$ it is $-(0, -1, 0) = (0, 1, 0)$.
3. It has turned by $\pi/2$. The triangle is one eighth of the sphere, so its area is $4\pi/8 = \pi/2$ too. Chapter 9 shows that this is not an accident.
:::

::: solution exr:geo-cone-clairaut
1. Here $\varphi = v\sin\alpha$ and $G = 1$, so @eq:geo-clairaut-integral is $v\sin\alpha\cos\theta = v^2\sin^2\alpha\,u' = c$. If $c = 0$, then $u' = 0$ at all times, and the geodesic is a ruling. By @exr:geo-clairaut-region part 1, or since $\lvert \cos\theta \rvert \le 1$, we get $v\sin\alpha \ge \lvert c \rvert$.
2. $E\,du^2 = v^2\sin^2\alpha\,du^2 = v^2\,d\psi^2$, and $G = 1$. So the map $(v, \psi) \mapsto (v\cos\psi, v\sin\psi)$ is a local isometry from this abstract surface to the plane without the origin. By @prop:geo-isometry it takes geodesics to geodesics, which are lines. A geodesic that is not a ruling goes to a line that does not pass through the origin. In polar coordinates such a line is $v\cos(\psi - \psi_0) = d$, where $d > 0$ is its distance from the origin, and along it $\psi - \psi_0$ fills $(-\pi/2, \pi/2)$.
3. Two times of the geodesic give the same point of the cone when they have the same $v$ and their values of $u$ differ by $2\pi k$ with $k \ne 0$. Equal $v$ means $\psi = \psi_0 \pm \delta$, so the values of $u$ differ by $2\delta/\sin\alpha$. So the geodesic meets itself when $\delta = \pi k\sin\alpha < \pi/2$ for an integer $k \ge 1$, that is, when $k < 1/(2\sin\alpha)$. Such a $k$ exists if and only if $\sin\alpha < 1/2$. The geodesic meets itself once for each such $k$, so as often as there are integers $k$ with $1 \le k < 1/(2\sin\alpha)$.
:::

::: solution exr:geo-parallels
1. $E = \varphi^2$, $G = 1$ and $E_v = 2\varphi\varphi'$. By @eq:geo-kg-lines, $\kappa_g = -2\varphi\varphi'/(2\varphi^2) = -\varphi'(v_0)/\varphi(v_0)$. The curve has constant speed, so it is a geodesic exactly when $\varphi'(v_0) = 0$, by @prop:geo-constant-speed.
2. Here $u' = 1$ and $v' = 0$, and the symbols are $\Gamma^1_{12} = \varphi'/\varphi$ and $\Gamma^2_{11} = -\varphi\varphi'$. So @eq:geo-transport-system is $a' = -(\varphi'/\varphi)\,b$ and $b' = \varphi\varphi'\,a$. With $A = \varphi a$ and $B = b$ we get $A' = -\varphi' B$ and $B' = \varphi' A$. For $\varphi = \cos v$ this is the system of @ex:geo-transport-latitude.
3. The solution is the rotation of $(A(0), B(0))$ by the angle $\varphi'(v_0)\,t$. At $t = 2\pi$ the basis has returned to its start, so the vector has turned by $2\pi\varphi'(v_0)$. The parallel has the length $2\pi\varphi(v_0)$, so $-\int \kappa_g\,ds = 2\pi\varphi(v_0) \cdot \varphi'(v_0)/\varphi(v_0) = 2\pi\varphi'(v_0)$.
:::

::: solution exr:geo-energy-length
1. By the inequality of Cauchy and Schwarz for the functions $\lVert \boldsymbol{\alpha}' \rVert$ and $1$, $L^2 = \big( \int_a^b \lVert \boldsymbol{\alpha}' \rVert \cdot 1\,dt \big)^2 \le (b - a)\int_a^b \lVert \boldsymbol{\alpha}' \rVert^2\,dt = 2(b - a)\,\mathcal{E}$. Equality holds if and only if $\lVert \boldsymbol{\alpha}' \rVert$ is a constant times $1$, except at the finitely many corners.
2. Let $\tilde{\boldsymbol{\alpha}}$ be the reparametrization of $\boldsymbol{\alpha}$ on $[a, b]$ with constant speed. It has the same length, so $\mathcal{E}(\tilde{\boldsymbol{\alpha}}) = L^2/(2(b - a)) \le \mathcal{E}(\boldsymbol{\alpha})$. Since $\boldsymbol{\alpha}$ has the least energy, equality holds, and by part 1 $\boldsymbol{\alpha}$ has constant speed. For each curve $\boldsymbol{\beta}$ from $\mathbf{p}$ to $\mathbf{q}$ with regular pieces, $L(\boldsymbol{\alpha})^2 = 2(b - a)\,\mathcal{E}(\boldsymbol{\alpha}) \le 2(b - a)\,\mathcal{E}(\tilde{\boldsymbol{\beta}}) = L(\boldsymbol{\beta})^2$.
3. For each curve $\boldsymbol{\beta}$ of part 2, $\mathcal{E}(\boldsymbol{\alpha}) = L(\boldsymbol{\alpha})^2/(2(b - a)) \le L(\boldsymbol{\beta})^2/(2(b - a)) \le \mathcal{E}(\boldsymbol{\beta})$, by part 1 twice.
:::

::: solution exr:geo-half-plane
1. The symbols are $\Gamma^2_{11} = 1/v$, $\Gamma^1_{12} = -1/v$ and $\Gamma^2_{22} = -1/v$, and the other three are zero. So the equations are $u'' - 2u'v'/v = 0$ and $v'' + (u'^2 - v'^2)/v = 0$. For $(u_0, e^t)$, $u' = 0$ and $v'' = e^t = v'^2/v$. Its speed is $\sqrt{v'^2/v^2} = 1$.
2. $(u'/v^2)' = (u''v - 2u'v')/v^3 = (u'' - 2u'v'/v)/v^2 = 0$.
3. Let $s = 1/\cosh t$. Then $u' = Rs^2$, $v = Rs$ and $v' = -Rs\tanh t$. Since $s^2 + \tanh^2 t = 1$, the speed is $\sqrt{u'^2 + v'^2}/v = Rs\sqrt{s^2 + \tanh^2 t}/(Rs) = 1$. Also $u'/v^2 = 1/R$ is constant, and $u'' = -2Rs^2\tanh t = 2u'v'/v$. For the second equation, $v'' = Rs(\tanh^2 t - s^2)$, $u'^2/v = Rs^3$ and $v'^2/v = Rs\tanh^2 t$, and the sum is zero. The track satisfies $(u - a)^2 + v^2 = R^2(\tanh^2 t + s^2) = R^2$. Through each point $(u_0, v_0)$ and each direction there passes one of these curves. A vertical direction gives the half line, and any other direction gives the half circle with its centre on the $u$-axis on the normal to the direction. By uniqueness in @thm:geo-existence each geodesic runs on one of them.
:::

::: solution exr:geo-coordinate-lines
1. The curve $\boldsymbol{\alpha}(t) = \mathbf{x}(t, v_0)$ has $\boldsymbol{\alpha}' = \mathbf{x}_u$ and $D\boldsymbol{\alpha}'/dt = \Gamma^1_{11}\mathbf{x}_u + \Gamma^2_{11}\mathbf{x}_v$, by @eq:geo-covariant-chart. Then $\kappa_g$ is a positive multiple of $\langle D\boldsymbol{\alpha}'/dt, \mathbf{N} \times \mathbf{x}_u \rangle = \Gamma^2_{11}\langle \mathbf{x}_v, \mathbf{N} \times \mathbf{x}_u \rangle$. The last product is $\pm\sqrt{EG - F^2} \ne 0$. So $\kappa_g = 0$ exactly where $\Gamma^2_{11} = 0$.
2. The symbols $\Gamma^k_{11}$ solve $E\Gamma^1_{11} + F\Gamma^2_{11} = E_u/2$ and $F\Gamma^1_{11} + G\Gamma^2_{11} = F_u - E_v/2$. With $E = 1$ these are $\Gamma^1_{11} = -F\Gamma^2_{11}$ and $(G - F^2)\Gamma^2_{11} = F_u$. The $u$-lines have unit speed, so by @prop:geo-constant-speed they are geodesics exactly when $\kappa_g = 0$, that is, when $F_u = 0$ everywhere.
3. For $F = 0$, $\Gamma^2_{11} = -E_v/(2G)$, and @eq:geo-kg-lines gives $\kappa_g = -E_v/(2E\sqrt{G})$. Both vanish exactly where $E_v = 0$. So all $u$-lines have $\kappa_g = 0$ exactly when $E$ depends on $u$ only.
:::

::: solution exr:geo-area-proof
1. The polar chart $\mathbf{x}(\rho, \theta)$ on $(0, r) \times (\theta_0, \theta_0 + 2\pi)$ covers the disc without $\mathbf{p}$ and one radial geodesic. Its area element is $\sqrt{EG - F^2} = \sqrt{G} = g$. The ray and the point are the image of a segment under a smooth map, so they have area zero, and $A(r) = \int_0^{2\pi}\!\int_0^r g\,d\rho\,d\theta$.
2. By @eq:geo-g-taylor, $\int_0^r g\,d\rho = r^2/2 - K(\mathbf{p})r^4/24 + O(r^5)$, uniformly in $\theta$. Integrate over $\theta$ to get $A(r) = \pi r^2 - \frac{\pi}{12}K(\mathbf{p})r^4 + O(r^5)$. Also $A'(r) = \int_0^{2\pi} g(r, \theta)\,d\theta = C(r)$, since $g = \lVert \mathbf{x}_\theta \rVert$. The derivative of the formula is $2\pi r - \frac{\pi}{3}K(\mathbf{p})r^3$, which is @eq:geo-circumference.
3. $2\pi(1 - \cos r) = 2\pi(r^2/2 - r^4/24 + \dots) = \pi r^2 - \pi r^4/12 + \dots$, which is the formula with $K = 1$.
:::

::: solution exr:geo-clairaut-region
1. By @eq:geo-clairaut-angle, $\lvert c \rvert = \varphi\lvert \cos\theta \rvert \le \varphi$. Equality holds exactly when $\cos\theta = \pm 1$, that is, when $\boldsymbol{\gamma}'$ is parallel to $\mathbf{x}_u$.
2. Here $\varphi = \cosh v$ and $G = \sinh^2 v + 1 = \cosh^2 v$. The unit speed gives $\varphi^2u'^2 + Gv'^2 = 1$, and $\varphi^2u'^2 = c^2/\varphi^2$. So $Gv'^2 = 1 - c^2/\cosh^2 v \ge 1 - c^2 > 0$ for $\lvert c \rvert < 1$. Then $v'$ never vanishes, and $v$ is monotone, say increasing. The catenoid is closed in $\mathbb{R}^3$, so the geodesic is defined for all $t$. If $v(t)$ had a finite limit $v_\infty$ as $t \to \infty$, then $v'^2 \ge (1 - c^2)/\cosh^2 v_\infty$ for large $t$, and $v$ would grow without bound. So $v \to \infty$, and in the same way $v \to -\infty$ as $t \to -\infty$.
3. For $\lvert c \rvert > 1$, part 1 gives $\cosh v \ge \lvert c \rvert > 1$, so $v$ never vanishes. Say $v \ge v_1 > 0$, with $\cosh v_1 = \lvert c \rvert$. By @eq:geo-equations and @eq:geo-revolution-symbols, $v'' = (\varphi\varphi'/G)\,u'^2 - (G'/2G)\,v'^2$. Where $v' = 0$, this is $\varphi\varphi'u'^2/G > 0$, so each zero of $v'$ is a strict minimum of $v$. Two strict minima would need a maximum between them, so $v'$ has at most one zero. If $v'$ had no zero, say $v' < 0$, then $v$ would tend to a limit $v_\infty \ge v_1$ as $t \to \infty$. For $v_\infty > v_1$ the relation of part 2 keeps $v'^2$ away from $0$. For $v_\infty = v_1$ we get $v' \to 0$ and $v'' \ge \delta > 0$ for large $t$. Both are impossible. So $v'$ changes its sign exactly once: the geodesic comes in from far away, turns once at the parallel $v = v_1$, and goes back. For $\lvert c \rvert = 1$, a geodesic that touches the neck is tangent to it, so it is the neck, which is a geodesic. Every other geodesic with $\lvert c \rvert = 1$ has $v' \ne 0$, and as in part 2 it comes closer and closer to the neck at one end while it winds round it.
:::

::: solution exr:geo-sphere-shortest
1. The vector $\mathbf{e} = (\boldsymbol{\alpha} - \cos\psi\,\mathbf{p})/\sin\psi$ is smooth on each piece. Then $\boldsymbol{\alpha}' = \psi'(-\sin\psi\,\mathbf{p} + \cos\psi\,\mathbf{e}) + \sin\psi\,\mathbf{e}'$. From $\langle \mathbf{e}, \mathbf{e} \rangle = 1$ and $\langle \mathbf{e}, \mathbf{p} \rangle = 0$ we get $\langle \mathbf{e}', \mathbf{e} \rangle = \langle \mathbf{e}', \mathbf{p} \rangle = 0$. So $\mathbf{e}'$ is orthogonal to the unit vector $-\sin\psi\,\mathbf{p} + \cos\psi\,\mathbf{e}$, and the formula follows.
2. Let $t_0$ be the last time with $\psi = 0$. If $\psi = \pi$ at a time after $t_0$, let $t_1$ be the first one. Between them $0 < \psi < \pi$, and part 1 gives $L(\boldsymbol{\alpha}) \ge \int_{t_0}^{t_1} \lvert \psi' \rvert\,dt \ge \pi > r$. If not, $0 < \psi < \pi$ on $(t_0, b]$, and $L(\boldsymbol{\alpha}) \ge \int_{t_0}^b \psi'\,dt = \psi(b) - \psi(t_0) = r$.
3. If $L(\boldsymbol{\alpha}) = r$, the second case of part 2 holds, $\boldsymbol{\alpha} = \mathbf{p}$ on $[a, t_0]$, and on $(t_0, b]$ we have $\mathbf{e}' = \mathbf{0}$ and $\psi' \ge 0$. So $\mathbf{e}$ is constant, and $\boldsymbol{\alpha} = \cos\psi\,\mathbf{p} + \sin\psi\,\mathbf{e}$ runs along the great circle through $\mathbf{p}$ and $\mathbf{e}$ with $\psi$ increasing from $0$ to $r$. That is the short arc to $\mathbf{q}$. For $r = \pi$ the same proof gives $L \ge \pi$, but the vector $\mathbf{e}$ is not fixed by $\mathbf{q} = -\mathbf{p}$, and each half great circle is a shortest curve.
:::

::: solution exr:geo-clairaut1733
1. The osculating plane is spanned by $\mathbf{T}$ and $\mathbf{n}$. If it contains $\mathbf{N}$, which is orthogonal to $\mathbf{T}$, then $\mathbf{n} = \pm\mathbf{N}$. So $\kappa\mathbf{n}$ is normal, and @eq:geo-split gives $\kappa_g = 0$. With unit speed the curve is a geodesic by @prop:geo-constant-speed.
2. The meridian direction $\mathbf{x}_v$ is orthogonal to $\mathbf{x}_u$. So for $0 \le \theta \le \pi/2$ the angle with the meridian is $\psi = \pi/2 - \theta$, and $r\cos\theta = r\sin\psi$.
3. Here $r = a\cos v$. At the start $\theta = 0$, so $c = a\cos v_0$. By @exr:geo-clairaut-region part 1, $a\cos v \ge a\cos v_0$, that is, $\lvert v \rvert \le v_0$. The parallel $v_0$ is not a geodesic since $\varphi'(v_0) \ne 0$, so the latitude decreases at once. While $\lvert v \rvert < v_0$ the speed relation $Gv'^2 = 1 - c^2/r^2$ keeps $v'$ away from zero, and the spheroid is compact, so the geodesic reaches the equator. There $r = a$ and $\cos\theta = a\cos v_0/a = \cos v_0$, so it crosses the equator at the angle $v_0$.
:::

::: solution exr:geo-gauss1827
1. Within a normal neighbourhood the radial geodesics from $\mathbf{p}$ are the shortest curves to their points, by @thm:geo-locally-shortest. Their ends at the length $r$ form the geodesic circle of radius $r$. By @thm:geo-gauss-lemma, $F = 0$ in geodesic polar coordinates, so the geodesic circle meets each radial geodesic at a right angle.
2. By the law of cosines, $CB'^2 = BC^2 + BB'^2 - 2\,BC \cdot BB'\sin\omega = BC^2 + BC^2\sin^2\omega - 2BC^2\sin^2\omega = BC^2\cos^2\omega$. So $AC + CB' = AB - BC + BC\cos\omega = AB' - BC(1 - \cos\omega)$, which is shorter than the shortest line $AB'$. The step that is not exact is the plane triangle $BB'C$. On the surface its sides differ from the plane values by terms of a higher order in $BB'$, while the gain $BC(1 - \cos\omega)$ is of the first order in $BB'$, since $BC = BB'/\sin\omega$ with $\omega$ fixed.
3. Gauss's $m$ is the function $g = \sqrt{G}$, and his formula is @eq:geo-jacobi. His conditions at $p = 0$ are $g(0, \theta) = 0$ and $g_\rho(0, \theta) = 1$, from the proof of @eq:geo-g-taylor. Then $\int_0^P k\,m\,dp = -\int_0^P m_{pp}\,dp = -(m_p(P, q) - m_p(0, q)) = 1 - m_p(P, q)$.
:::

::: solution exr:geo-bertrand1848
1. A radial geodesic $\boldsymbol{\gamma}$ has $\kappa_g = 0$, so $\boldsymbol{\gamma}'' = k_n\mathbf{N}$ at $O$ by @eq:geo-split, and $k_n$ depends only on the direction by @eq:gmap-kn-second. By Taylor, $\boldsymbol{\gamma}(s) = s\mathbf{T} + \frac{s^2}{2}k_n\mathbf{N} + \frac{s^3}{6}\boldsymbol{\gamma}'''(0) + O(s^4)$. Since $\langle \boldsymbol{\gamma}'', \mathbf{T} \rangle = 0$ at all times, $\langle \boldsymbol{\gamma}''', \mathbf{T} \rangle = -\lVert \boldsymbol{\gamma}'' \rVert^2 = -k_n^2$ at $O$. So the projection is $(s - k_n^2s^3/6)\mathbf{T} + \mu s^3\mathbf{b} + O(s^4)$, with $\mathbf{b} \perp \mathbf{T}$ in the tangent plane. Its length is $s - k_n^2s^3/6 + O(s^4)$, and its polar angle differs from $\omega$ by $O(s^2)$, which changes $\rho$ only at the order $s^5$.
2. The length is $\int \sqrt{\rho^2 + \rho_\omega^2 + h_\omega^2}\,d\omega$, and $\rho_\omega = O(s^3)$, so it is $\int (\rho + h_\omega^2/(2s))\,d\omega$ to this order. With $\int_0^{2\pi}\cos^4\omega\,d\omega = \int_0^{2\pi}\sin^4\omega\,d\omega = 3\pi/4$ and $\int_0^{2\pi}\cos^2\omega\sin^2\omega\,d\omega = \pi/4$, we get $\int k_n^2\,d\omega = \frac{3\pi}{4}(k_1^2 + k_2^2) + \frac{\pi}{2}k_1k_2$. Also $\partial_\omega k_n = (k_2 - k_1)\sin 2\omega$, and $\int (\partial_\omega k_n)^2\,d\omega = \pi(k_2 - k_1)^2$. So the length is $2\pi s - \frac{s^3}{6}\big( \frac{3\pi}{4}(k_1^2 + k_2^2) + \frac{\pi}{2}k_1k_2 \big) + \frac{\pi s^3}{8}(k_2 - k_1)^2 = 2\pi s - \frac{\pi}{3}k_1k_2\,s^3$. The squares cancel, and only the product $k_1k_2 = K$ remains.
3. $2\pi s - 2\pi\sin s = \frac{\pi}{3}s^3 - \frac{\pi}{60}s^5 + O(s^7)$, so the estimate is $1 - s^2/20 + O(s^4)$, and its error is $s^2/20 + O(s^4)$.
:::

::: solution exr:geo-shooting-compute
1. For the target $(1.5, 2.0 - 2\pi)$ Newton's method stops after $9$ steps at $\mathbf{w} = (0.499762000, -5.219585790)$, with a miss of $6.8 \cdot 10^{-15}$. This geodesic goes round the tube the other way, and its length is $4.398259$, longer than the $3.346648$ of the test. For the target $(1.5 - 2\pi, 2.0)$ the method does not converge from this guess: after $20$ steps the miss is still $2.10$. The guess asks for a geodesic that goes most of the way round the axis, and over such a range the end point is far from a linear function of $\mathbf{w}$, so Newton's steps jump.
2. The distances to the value for $n = 800$ are:

| $n$ | $25$ | $50$ | $100$ | $200$ | $400$ |
|---|---|---|---|---|---|
| error of $\mathbf{w}$ | $2.35 \cdot 10^{-6}$ | $1.49 \cdot 10^{-7}$ | $9.34 \cdot 10^{-9}$ | $5.83 \cdot 10^{-10}$ | $3.43 \cdot 10^{-11}$ |

The ratios are $15.8$, $15.9$, $16.0$ and $17.0$. The Runge-Kutta method has the order $4$, so the end point has an error of order $h^4 = n^{-4}$, and the root $\mathbf{w}$ of the computed $\mathbf{F}$ moves by the same order, since $\mathbf{F}'$ is invertible. The last ratio is off because the value for $n = 800$ has an error of its own, near $2 \cdot 10^{-12}$.
3. The geodesic has the speed $3.346648$, so the constant for the unit speed is $\varphi^2u'/\lVert \boldsymbol{\gamma}' \rVert = 1.570476$. At the $401$ points it varies by $2 \cdot 10^{-11}$, and the speed varies by $3 \cdot 10^{-11}$.
:::

::: solution exr:geo-lean
In both examples the derivative of the inner product is zero, by `HasDerivAt.inner` and the hypothesis `h`. Then `is_const_of_deriv_eq_zero` gives a constant function. In the first example the constant is $\lVert \mathbf{v} \rVert^2$, and `sq_eq_sq₀` takes the square root. The proofs below compile with Mathlib.

```lean
example (v a : ℝ → EuclideanSpace ℝ (Fin 3)) (hv : ∀ t, HasDerivAt v (a t) t)
    (h : ∀ t, inner ℝ (v t) (a t) = 0) (s t : ℝ) : ‖v s‖ = ‖v t‖ := by
  have hd : ∀ x, HasDerivAt (fun t => inner ℝ (v t) (v t)) 0 x := by
    intro x
    have := (hv x).inner ℝ (hv x)
    have h' : inner ℝ (a x) (v x) = 0 := by rw [real_inner_comm]; exact h x
    simp only [h x, h', add_zero] at this
    exact this
  have hc : ∀ x y, inner ℝ (v x) (v x) = inner ℝ (v y) (v y) := by
    intro x y
    exact is_const_of_deriv_eq_zero (fun x => (hd x).differentiableAt)
      (fun x => (hd x).deriv) x y
  have h2 : ‖v s‖ ^ 2 = ‖v t‖ ^ 2 := by
    rw [← real_inner_self_eq_norm_sq, ← real_inner_self_eq_norm_sq]
    exact hc s t
  exact (sq_eq_sq₀ (norm_nonneg _) (norm_nonneg _)).1 h2

example (v w a b : ℝ → EuclideanSpace ℝ (Fin 3)) (hv : ∀ t, HasDerivAt v (a t) t)
    (hw : ∀ t, HasDerivAt w (b t) t) (h : ∀ t, inner ℝ (a t) (w t) + inner ℝ (v t) (b t) = 0)
    (s t : ℝ) : inner ℝ (v s) (w s) = inner ℝ (v t) (w t) := by
  have hd : ∀ x, HasDerivAt (fun t => inner ℝ (v t) (w t)) 0 x := by
    intro x
    have := (hv x).inner ℝ (hw x)
    rwa [add_comm, h x] at this
  exact is_const_of_deriv_eq_zero (fun x => (hd x).differentiableAt) (fun x => (hd x).deriv) s t
```
:::
