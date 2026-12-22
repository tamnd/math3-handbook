---
title: Solutions
---

## Check yourself

::: answer chk:pne-opening
1. For example $\partial_\nu w = -a w$ with $a \ge 0$, or $w = 0$ on one part of $\partial U$ and $\partial_\nu w = 0$ on the rest.
2. It is $-\int_U |\nabla w|^2 \, dx - \int_U w^2 \, dx$, so the energy falls faster than for heat.
3. Here $|\nabla w|^2 = x^2 + y^2 = r^2$, and the left side is $2\pi \int_0^1 r^3 \, dr = \frac\pi2$. For $r = 1$ we have $w = \frac12 \sin 2\theta$ and $\partial_\nu w = 2w$. The right side is $\int_0^{2\pi} \frac12 \sin^2 2\theta \, d\theta = \frac\pi2$.
:::

::: answer chk:pne-laplace
1. Two, one for each disc.
2. The harmonic function $u = x$, with $D(u) = 1$. For $v = x^2$ we have $D(v) = \frac43$ and $D(v - u) = \int_0^1 (2x - 1)^2 \, dx = \frac13$. Indeed $\frac43 = 1 + \frac13$.
3. By @eq:pne-pythagoras $\int_U |\nabla v - \nabla u|^2 \, dx = D(v) - D(u) \le \varepsilon$. The gradients are close in the mean.
:::

::: answer chk:pne-counterexample
1. The integral is $\pi \sum_k 2^k 2^{-2sk}$, which is finite exactly for $s > \frac12$.
2. $u = \frac12 x(1 - x)$. By part 1 of the theorem $D(u) = \int_0^1 u \, dx = \frac{1}{12}$, so $J(u) = \frac{1}{24} - \frac{1}{12} = -\frac{1}{24}$.
3. In part 1, in the Riesz-Fréchet theorem. In a space that is not complete a bounded functional need not have the form $D(u, \cdot)$.
:::

::: answer chk:pne-waves
1. $\frac12 \int_0^\pi (g'^2 + h^2) \, dx = \frac12 \big( 4 \cdot \frac\pi2 + \frac\pi2 \big) = \frac{5\pi}{4}$.
2. $E + \frac12 \kappa \int_{\partial U} u^2 \, dS$, since $E' = -\kappa \int_{\partial U} u \, u_t \, dS$. The added part is the energy of the spring.
3. No, except if $u = 0$ always. At rest with $u = 0$ the energy is $0$, and it is constant.
:::

::: answer chk:pne-cone
1. The speed is $2$, so they must agree on the closed disc with the center $0$ and the radius $6$.
2. Let $u = F(x + t) + G(x - t)$. The integrand is $(u_t - u_x)^2 = 4G'(x - t)^2$ at the right end and $(u_t + u_x)^2 = 4F'(x + t)^2$ at the left end. At the right end $x - t = x_0 + t_0 - 2t$, which runs through $(x_0 - t_0, x_0 + t_0)$. So $G$ is constant there, and in the same way $F$. These are all arguments that occur in the cone.
3. It is $5$. The constant $5$ is a solution with the same data on this ball.
:::

::: answer chk:pne-heat
1. $\lambda_1 = \frac{3\pi^2}{a^2}$, so the rate is $\frac{6\pi^2}{a^2}$. For $2a$ it is a quarter of this.
2. $\frac{d}{dt} \lVert u \rVert^2 = -2D(u) + 6 \lVert u \rVert^2 \le -2(\lambda_1 - 3) \lVert u \rVert^2$. So it works for $\lambda_1 > 3$.
3. In the last step: $D(s) \ge D(t)$ for $\varepsilon \le s \le t$.
:::

::: answer chk:pne-backward
1. $y = \frac12 e^{-2\pi^2 t}$, $y' = -\pi^2 e^{-2\pi^2 t}$ and $y'' = 2\pi^4 e^{-2\pi^2 t}$. So $(y')^2 = \pi^4 e^{-4\pi^2 t} = y \, y''$, with equality.
2. Yes. Then $\partial_\nu w = 0$ on $\partial U$, and all boundary integrals are $0$ again.
3. The bound is $\delta^{t}$. For $t = \frac12$ it is $10^{-3}$, and for $t = \frac{1}{10}$ it is $10^{-0.6} = 0.25$.
:::

::: answer chk:pne-damping
1. $\lambda_1 = 2\pi^2$, so $a = 2\sqrt2 \, \pi = 8.89$, and this is also the best rate (not attained, because the root is double).
2. The function is the real part of $e^{-zt} \sin \pi x$ with $z = \beta + i\omega$ and $z^2 - 3z + \pi^2 = 0$. So $\beta = \frac32$ and $\omega = \sqrt{\pi^2 - \frac94} = 2.760$. Since $3 < 2\pi$, the rate is $3$.
3. At $t = 0$ all the energy $\frac12 \int h^2$ is kinetic. At $t = R$ each half is $\frac14 \int h^2$.
:::

::: answer chk:pne-schemes
1. The product is $\lVert U^{k+1} - U^k \rVert^2 = -\frac\mu2 \langle D(U^{k+1} + U^k), D(U^{k+1} - U^k) \rangle = \frac\mu2 \big( \lVert DU^k \rVert^2 - \lVert DU^{k+1} \rVert^2 \big)$, and it is at least $0$.
2. $s = \sin^2 \frac{19\pi}{40} = 0.99384$, so the factor is $\frac{1 - 19.877}{1 + 19.877} = -0.904$.
3. With $V = U_1^k$ and $W = U_1^{k+1}$ the energy is $\frac{\delta}{2\tau^2} \big( (W - V)^2 + 2\lambda^2 VW \big) = \frac{\delta}{2\tau^2} \big( V^2 + W^2 - 2(1 - \lambda^2) VW \big)$. This is positive exactly for $|1 - \lambda^2| < 1$, that is for $\lambda < \sqrt2$. On a fine grid the bound comes near $1$.
:::

::: answer chk:pne-n11-link
1. Yes. For $0 < x < 1$ we have $u(x)^2 = \big( \int_0^x u' \, ds \big)^2 \le \int_0^1 u'^2 \, ds$.
2. $B(v, v) \ge a_0 D(v)$ needs $a_0 > 0$. For $A = 0$ and $f \ne 0$ there is no solution.
:::

## Exercises

::: solution exr:pne-sine-energy
The kinetic energy is $\frac12 \int_0^\pi \sin^2 x \sin^2 t \, dx = \frac\pi4 \sin^2 t$, and the potential energy is $\frac12 \int_0^\pi \cos^2 x \cos^2 t \, dx = \frac\pi4 \cos^2 t$. The sum is $\frac\pi4$. All of it is kinetic for $\cos t = 0$, when the string is straight.
:::

::: solution exr:pne-insulated
$m' = \int_0^1 u_{xx} \, dx = u_x(1, t) - u_x(0, t) = 0$. The function $w = u - m$ solves the same problem, and by @eq:pne-heat-energy $\frac{d}{dt} \frac12 \int_0^1 w^2 \, dx = -\int_0^1 w_x^2 \, dx \le 0$. The difference of two solutions with the same start solves the problem with the start $0$, so $m = 0$ and $\int_0^1 w^2 \, dx \le 0$. Hence it is $0$.
:::

::: solution exr:pne-saddle
$|\nabla u|^2 = 4(x^2 + y^2)$, so $D(u) = 2\pi \int_0^1 4r^3 \, dr = 2\pi$. On the circle $x^2 = 1 - y^2$, so $v = 1 - 2y^2$ has the same boundary values. We have $D(v) = 16 \int y^2 = 16 \cdot \frac\pi4 = 4\pi$. Finally $v - u = 1 - x^2 - y^2$ has $D(v - u) = 2\pi$, and $4\pi = 2\pi + 2\pi$.
:::

::: solution exr:pne-neumann-condition
By the divergence theorem $-\int_U f \, dx = \int_U \Delta u \, dx = \int_{\partial U} \partial_\nu u \, dS = \int_{\partial U} b \, dS$. In equilibrium the heat made in $U$ and the heat that flows in through $\partial U$ add up to $0$.
:::

::: solution exr:pne-robin
The difference $w$ has $\Delta w = 0$ and $\partial_\nu w = -aw$ on $\partial U$. By @eq:pne-laplace-energy $\int_U |\nabla w|^2 \, dx = -\int_{\partial U} a w^2 \, dS \le 0$. So both integrals are $0$, and $w$ is a constant $c$, since $U$ is connected. Then $c^2 \int_{\partial U} a \, dS = 0$. The integral is positive, because $a \ge 0$ is continuous and not $0$ everywhere. So $c = 0$. If $U$ has a component on whose boundary $a = 0$, then we can add a constant there.
:::

::: solution exr:pne-klein-gordon
Let $E = \frac12 \int_U (u_t^2 + |\nabla u|^2 + u^2) \, dx$. If $u_t = 0$ on $\partial U$, then by @eq:pne-by-ut $E' = \int_U u_t (u_{tt} - \Delta u + u) \, dx = 0$. The difference of two solutions with the same data has $E = 0$ at $t = 0$, so $E = 0$ for all $t$. The term $u^2$ gives directly that it is $0$.
:::

::: solution exr:pne-heat-decay
Let $y(t) = \lVert u(\cdot, t) \rVert^2$ and $D(t) = D(u(\cdot, t))$. For $t > 0$ @eq:pne-heat-energy gives $y' = -2D$. The function $u(\cdot, t)$ is of class $C^2$ on $\bar U$ and $0$ on $\partial U$, so it is in $V(U)$ by @prop:psv-classical. Let $c_k$ be its coefficients for the eigenfunctions $\varphi_k$. Then $D = \sum \lambda_k c_k^2 \ge \lambda_1 y$ by @thm:psv-eigenfunctions. So $(e^{2\lambda_1 t} y)' \le 0$ on $(0, T]$. Since $u$ is continuous on the compact set $\bar U \times [0, T]$, $y$ is continuous at $0$ with $y(0) = \lVert g \rVert^2$. This gives the first bound.

For $t > 0$ we have $u_t = 0$ on $\partial U$. By @eq:pne-by-ut $D' = -2 \int_U u_t \, \Delta u \, dx = -2 \int_U u_t^2 \, dx \le 0$. For $0 < \varepsilon < t$ this gives @eq:pne-heat-balance, so $2(t - \varepsilon) D(t) \le y(\varepsilon) \le \lVert g \rVert^2$. Let $\varepsilon \to 0$.
:::

::: solution exr:pne-density
Let $E = \frac12 \int_0^L (\rho u_t^2 + u_x^2) \, dx$. Then $E' = \int_0^L (u_t u_{xx} + u_x u_{xt}) \, dx = [u_t u_x]_0^L = 0$. The difference $w$ of two solutions with the same data has $E = 0$. So $w_t = 0$, and $w = 0$. The density is at least $\rho_0 = \min \rho > 0$, so $\int_0^L u_t^2 \, dx \le \frac{2E(0)}{\rho_0}$. Since $u(0, t) = 0$, we have $|u(x, t)| \le \int_0^L |u_x| \, dx \le \sqrt{2L \, E(0)}$.
:::

::: solution exr:pne-source
Let $\varphi = v - u$, so $\varphi = 0$ on $\partial U$. As in the proof of @thm:pne-dirichlet, $\int_U \nabla u \cdot \nabla\varphi \, dx = -\int_U \varphi \, \Delta u \, dx = \int_U f \varphi \, dx$. So $J(u + \varphi) = J(u) + \int_U \nabla u \cdot \nabla\varphi \, dx - \int_U f\varphi \, dx + \frac12 D(\varphi) = J(u) + \frac12 D(\varphi)$.
:::

::: solution exr:pne-equipartition
Let $H(x) = \int_{-R}^x h \, ds$, $F = \frac12 (g + H)$ and $G = \frac12 (g - H)$. D'Alembert's formula is $u = F(x + t) + G(x - t)$. By @cor:pne-support $u$ is $0$ for $|x| > R + t$, so the integrals are finite. We have
$$ u_x^2 - u_t^2 = (F' + G')^2 - (F' - G')^2 = 4 F'(x + t) \, G'(x - t) . $$
Since $F'$ and $G'$ are $0$ outside $(-R, R)$, the product is $0$ unless $|x + t| < R$ and $|x - t| < R$. Then $2t = (x + t) - (x - t) < 2R$. So for $t \ge R$ the product is $0$ for all $x$, and the two integrals are equal. Their sum is $2E$, which is constant.

For $h = 0$ the difference of the halves is $\frac12 \int g'(x + t) \, g'(x - t) \, dx$. Let $0 < s < R$, and let $g$ consist of two equal narrow bumps with the centers $\pm s$. At $t = s$ the difference is $\frac12 \int \psi'^2 \, dx > 0$, where $\psi$ is one bump, if the bumps are narrower than $s$. As $s$ can be near $R$, no smaller time works for all data.
:::

::: solution exr:pne-cubic
*Part 1.* Let $q = \frac12 u_t^2 + \frac12 |\nabla u|^2 + \frac14 u^4$. Then $q_t = u_t (\Delta u - u^3) + \nabla u \cdot \nabla u_t + u^3 u_t = \operatorname{div}(u_t \nabla u)$. As in the proof of @thm:pne-cone the derivative is $-\int_{\partial B} (q - u_t \, \partial_\nu u) \, dS$ with $B = B_{t_0 - t}$, and it is at most $0$ by @eq:pne-flux and $u^4 \ge 0$.

*Part 2.* Let $w = u - \tilde u$. Then $w_{tt} = \Delta w - pw$ with $p = u^2 + u\tilde u + \tilde u^2$, and $0 \le p \le M$ in the cone. Let $e(t) = \frac12 \int_{B_{t_0 - t}} (w_t^2 + |\nabla w|^2 + w^2) \, dx$. As before the terms on the edge are at most $0$, so for $0 < t < t_0$
$$ e'(t) \le \int_{B_{t_0 - t}} (1 - p) \, w \, w_t \, dx \le (1 + M) \int_{B_{t_0 - t}} |w \, w_t| \, dx \le (1 + M) \, e(t) . $$
So $e^{-(1 + M)t} e(t)$ does not increase. It is $0$ at $t = 0$, so $e = 0$, and $w = 0$ in the cone.
:::

::: solution exr:pne-damped
Let $z = u_t + \beta u$. The equation gives $z_t = \Delta u - (a - \beta) u_t = \Delta u - (a - \beta) z + \gamma u$. Also $z = 0$ on $\partial U$, and $u_t = z - \beta u$. So
$$ \frac{d}{dt} \, \tfrac12 \lVert z \rVert^2 = -\int_U \nabla z \cdot \nabla u \, dx - (a - \beta) \lVert z \rVert^2 + \gamma \langle z, u \rangle , $$
$$ \frac{d}{dt} \, \tfrac12 \big( D(u) - \gamma \lVert u \rVert^2 \big) = \int_U \nabla u \cdot \nabla z \, dx - \beta D(u) - \gamma \langle u, z \rangle + \beta\gamma \lVert u \rVert^2 . $$
The sum is $F' = -(a - \beta) \lVert z \rVert^2 - \beta D(u) + \beta\gamma \lVert u \rVert^2 = -2\beta F - (a - 2\beta) \lVert z \rVert^2 \le -2\beta F$. So $F(t) \le e^{-2\beta t} F(0)$.

Now compare. For each $t$ we have $u \in V(U)$ by @prop:psv-classical, so $\lambda_1 \lVert u \rVert^2 \le D(u)$ as in the solution of @exr:pne-heat-decay. Let $\theta = 1 - \frac{\gamma}{\lambda_1} \in (0, 1)$. Then $F \ge \frac12 \lVert z \rVert^2 + \frac\theta2 D(u)$. From $\beta \le a - \beta$ we get $\beta^2 \le \gamma < \lambda_1$. So $\lVert u_t \rVert^2 \le 2 \lVert z \rVert^2 + 2\beta^2 \lVert u \rVert^2 \le 2 \lVert z \rVert^2 + 2D(u)$, and
$$ E \le \lVert z \rVert^2 + \tfrac32 D(u) \le \tfrac3\theta F . $$
On the other side $\frac12 \lVert z \rVert^2 \le \lVert u_t \rVert^2 + \beta^2 \lVert u \rVert^2$ and $\beta^2 - \frac\gamma2 \le \frac{\beta^2}{2} \le \frac{\lambda_1}{2}$. So $F \le \lVert u_t \rVert^2 + \frac12 D(u) + \frac12 D(u) = 2E$. Together $E(t) \le \frac3\theta F(t) \le \frac3\theta e^{-2\beta t} F(0) \le \frac6\theta e^{-2\beta t} E(0)$.
:::

::: solution exr:pne-caccioppoli
*Part 1.* The field $\eta^2 u \nabla u$ is $0$ near the boundary of $B(x_0, 2R)$, and its divergence is $\eta^2 |\nabla u|^2 + 2\eta u \nabla u \cdot \nabla\eta$. The integral of the divergence is $0$, so
$$ \int \eta^2 |\nabla u|^2 \, dx = -2 \int \eta u \nabla u \cdot \nabla\eta \, dx \le \frac12 \int \eta^2 |\nabla u|^2 \, dx + 2 \int u^2 |\nabla\eta|^2 \, dx . $$
Hence $\int \eta^2 |\nabla u|^2 \, dx \le 4 \int u^2 |\nabla\eta|^2 \, dx \le \frac{16}{R^2} \int_{B(x_0, 2R)} u^2 \, dx$.

*Part 2.* Let $|u| \le M$. All derivatives of $u$ are harmonic. Let $v$ be a derivative of $u$ of the order $k$. Apply part 1 to the derivatives of the orders $k - 1, \dots, 0$ with the radii $R, 2R, \dots, 2^{k-1}R$. This gives
$$ \int_{B(0, R)} v^2 \, dx \le \frac{16^k}{R^{2k}} \int_{B(0, 2^k R)} u^2 \, dx \le 16^k \, M^2 \omega_n 2^{kn} R^{n - 2k} . $$
For $2k > n$ the right side tends to $0$ as $R \to \infty$, so $v = 0$. All derivatives of the order $k$ are $0$, and $u$ is a polynomial. A bounded polynomial is constant on each line, so $u$ is constant.
:::

::: solution exr:pne-maxwell
Let $q = \frac12 (|E|^2 + |B|^2)$. Then $q_t = E \cdot \operatorname{curl} B - B \cdot \operatorname{curl} E = -\operatorname{div}(E \times B)$. As in the proof of @thm:pne-cone the integral $e(t)$ of $q$ over $B_{t_0 - t}$ has the derivative $-\int_{\partial B_{t_0 - t}} \big( q + (E \times B) \cdot \nu \big) \, dS$. Since $|E \times B| \le |E| |B| \le q$, we get $e' \le 0$. From $e(0) = 0$ and $e \ge 0$ we get $e = 0$. So $E = B = 0$ in the cone. The equations $\operatorname{div} E = \operatorname{div} B = 0$ are not needed.
:::

::: solution exr:pne-weierstrass
*Part 1.* Let $A = \arctan \frac1\varepsilon$. Then $v_\varepsilon(-1) = 0$, $v_\varepsilon(1) = 1$ and $v_\varepsilon' = \frac{1}{2A} \cdot \frac{\varepsilon}{x^2 + \varepsilon^2}$. With $x^2 \le x^2 + \varepsilon^2$
$$ J(v_\varepsilon) \le \frac{1}{4A^2} \int_{-1}^1 \frac{\varepsilon^2}{x^2 + \varepsilon^2} \, dx = \frac{2 \varepsilon A}{4A^2} = \frac{\varepsilon}{2A} \le \frac{2\varepsilon}{\pi} , $$
since $A \ge \frac\pi4$. If $J(v) = 0$, then $v' = 0$ for $x \ne 0$, and by continuity everywhere. Then $v$ is constant, against $v(-1) \ne v(1)$.

*Part 2.* The difference is $\int_0^l \int_0^{l'} W_y \, dy \, dx$. From $\big( |W_y| - \frac12 \big)^2 \ge 0$ we get $|W_y| \le W_y^2 + \frac14$. Integrate over the rectangle, and use $\iint W_y^2 \le D$.

*Part 3.* The mean $\frac12 (v_j + v_k)$ is in $\mathcal{A}$, so its Dirichlet integral is at least $d$. By the parallelogram law for the form $\int \nabla v \cdot \nabla w \, dx$
$$ D(v_j - v_k) = 2D(v_j) + 2D(v_k) - 4D\big( \tfrac12 (v_j + v_k) \big) \le 2D(v_j) + 2D(v_k) - 4d \to 0 . $$
So the gradients form a Cauchy sequence in the mean. The class $\mathcal{A}$ is not complete, and one has to find the limit elsewhere. Hilbert found it with integrals over rectangles. The limit of the differences $v_j - v_1$ is in the space $V(U)$ by its definition.
:::

::: solution exr:pne-friedrichs-lewy
*Part 1.* We have $2u_t (u_{tt} - u_{xx}) = (u_t^2 + u_x^2)_t - (2u_t u_x)_x$. The region $G$ lies between the graph of $\varphi$ and that of $t_1 - |x - x_1|$, and by $|\varphi'| < 1$ each line through $P$ meets the graph only once. By Green's theorem (@thm:green-general), with the outward normal $(\nu_x, \nu_t)$,
$$ 0 = \int_{\partial G} \big( (u_t^2 + u_x^2) \, \nu_t - 2u_t u_x \, \nu_x \big) \, dS . $$
On the graph $u = 0$, so the derivative of $u$ along the graph is $u_x + \varphi' u_t = 0$. With $u_t = 0$ we get $u_x = 0$, and this part of the integral is $0$. On the left line the normal is $\frac{1}{\sqrt2} (-1, 1)$ and the integrand is $\frac{1}{\sqrt2} (u_t + u_x)^2$. On the right line it is $\frac{1}{\sqrt2} (u_t - u_x)^2$. So $u_t + u_x = 0$ on the left line. This is the derivative of $u$ in the direction $(1, 1)$ of the line. So $u$ is constant on it, and $u(P) = 0$.

*Part 2.* Let $I_t = (x_0 - t_0 + t, x_0 + t_0 - t)$ and $e(t) = \frac12 \int_{I_t} (u_t^2 + u_x^2 + u^2) \, dx$. As in @exr:pne-cubic the terms at the two ends are at most $0$. Let $M$ bound $|\alpha|$, $|\beta|$ and $|\gamma|$. Then
$$ e'(t) \le \int_{I_t} u_t \, (\alpha u_t + \beta u_x + \gamma u + u) \, dx \le (3M + 1) \int_{I_t} (u_t^2 + u_x^2 + u^2) \, dx = (6M + 2) \, e(t) . $$
Since $e(0) = 0$, it follows that $e = 0$, and $u = 0$ in the triangle.
:::

::: solution exr:pne-leapfrog-energy
Compute with `Energies` in `examples/N9/energy`. For $\lambda = 0.9$ the energy is $2.637867$, and for $\lambda = 1$ it is $2.631111$. In $10^5$ steps both change by less than $10^{-12}$. For $\lambda = 1.05$ it is $2.627467$ and constant to $10^{-7}$ for $20$ steps. After $40$ steps the program gives an energy of about $-330$. This value is rounding error, so another order of the operations gives another value. Soon the numbers are too large for the machine. The energy of the exact rows is constant. But it is a difference of large numbers here, since the rows grow, and rounding errors in these numbers are larger than the energy. A constant energy controls the rows only if it is positive.
:::

::: solution exr:pne-lean-energy
The function is antitone on $[0, \infty)$, because its derivative is at most $0$ in the interior. So $E(t) \le E(0) = 0$.

```lean
import Mathlib.Analysis.Calculus.Deriv.MeanValue

open Set

theorem energy_zero {E : ℝ → ℝ} (hd : Differentiable ℝ E)
    (h0 : E 0 = 0) (hpos : ∀ t, 0 ≤ E t) (h' : ∀ t, 0 < t → deriv E t ≤ 0) :
    ∀ t, 0 ≤ t → E t = 0 := by
  have hanti : AntitoneOn E (Ici 0) :=
    antitoneOn_of_deriv_nonpos (convex_Ici 0) hd.continuous.continuousOn
      hd.differentiableOn fun t ht => h' t (by simpa using ht)
  intro t ht
  have h1 : E t ≤ E 0 := hanti self_mem_Ici ht ht
  exact le_antisymm (h0 ▸ h1) (hpos t)
```
:::
