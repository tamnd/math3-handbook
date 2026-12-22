---
title: Solutions
---

## Check yourself

::: answer chk:nwtn-opening
1. Neither. The map $(t, \mathbf{x}) \mapsto (2t, \mathbf{x})$ doubles each time interval. The map $(t, \mathbf{x}) \mapsto (t, \mathbf{x} + (t^2, 0, 0))$ keeps time intervals and the distances of simultaneous events, but it is not affine, so it is not of the form @eq:nwtn-galilean.
2. Only for $\mathbf{u} = \mathbf{0}$. Applying the shift first and then the uniform motion gives $(t + 1, \mathbf{x} + \mathbf{u}(t + 1))$. The other order gives $(t + 1, \mathbf{x} + \mathbf{u}t)$.
3. No. By @ex:nwtn-inertia the force on a single point is $\mathbf{0}$ in every inertial frame. The force $-\mathbf{x}$ needs a second body at the origin, and then the system of one point is not closed.
:::

::: answer chk:nwtn-energy
1. $\mathbf{X} = (1 \cdot (0, 0, 0) + 3 \cdot (4, 0, 0))/4 = (3, 0, 0)$.
2. $U = x^2/2 + 2y^2$, since $-\nabla U = (-x, -4y, 0)$. The energy is $E = \frac12 \cdot 1 + U(1, 0, 0) = 1$.
3. No. The field $(P, Q) = (-y, x)$ has $\partial Q/\partial x - \partial P/\partial y = 2 \ne 0$, so it is not a gradient. On the circle the velocity is $s(-y, x, 0)$ with the speed $s > 0$, so $T' = \mathbf{F} \cdot \mathbf{x}' = s(x^2 + y^2) = s > 0$. The kinetic energy grows, by $2\pi$ in each turn by @eq:nwtn-work.
:::

::: answer chk:nwtn-one-degree
1. A motion with the energy $E > 0$ turns at $\pm\sqrt{E}$, and @eq:nwtn-period gives $T = \sqrt4 \int_{-\sqrt E}^{\sqrt E} dx/\sqrt{E - x^2} = 2\pi$, for every amplitude.
2. It turns where $x^4/4 = 1/4$, at $x = \pm 1$, where $U'(\pm1) = \pm1 \ne 0$. By @eq:nwtn-period and symmetry, $T = \sqrt2 \cdot 2 \int_0^1 dx/\sqrt{(1 - x^4)/4} = 4\sqrt2 \int_0^1 dx/\sqrt{1 - x^4} = 7.416299$. @exr:nwtn-quartic finds this value in closed form.
3. $K(k) \to \infty$, by @exr:nwtn-pendulum-elliptic. So the swings near the separatrix take longer and longer. On the separatrix the pendulum never reaches the upright position: that position is an equilibrium, and by @thm:exu-picard-lindelof no other solution meets it at a finite time.
:::

::: answer chk:nwtn-central
1. $\mathbf{M} = (2, 0, 0) \times (0, 0.5, 0.5) = (0, -1, 1)$. The motion lies in the plane $-y + z = 0$, that is $y = z$, by @prop:nwtn-central-planar.
2. The area is $\pi ab = 8.995992$, swept at the rate $M/(2m) = 0.6$, so the time is $14.99332$, the period $T$.
3. $U_{\mathrm{eff}} = -1/r + 1/(2r^2)$ has $U_{\mathrm{eff}}' = 1/r^2 - 1/r^3$, which vanishes at $r = 1$. The circular orbit there has $E = U_{\mathrm{eff}}(1) = -1/2$.
:::

::: answer chk:nwtn-two-body
1. $\mu = 1/2$. By @eq:nwtn-bodies, $\mathbf{x}_1 = \mathbf{x}/2$ and $\mathbf{x}_2 = -\mathbf{x}/2$.
2. The light body is at $-\frac34\mathbf{x}$, and $\lvert\mathbf{x}\rvert \le r_{\max} = 18/7$. So its largest distance is $\frac34 \cdot \frac{18}{7} = 27/14 = 1.928571$.
3. With $\mu = 1/2$ and $U' = 1/r^2$, @eq:nwtn-relative gives $\mathbf{x}'' = -2\mathbf{x}/\lvert\mathbf{x}\rvert^3$. For $m_1 = 2$, $\mu = 2/3$ and $\mathbf{x}'' = -\frac32 \mathbf{x}/\lvert\mathbf{x}\rvert^3$.
:::

::: answer chk:nwtn-kepler
1. $p = 1$, $e = \sqrt{1 - 1} = 0$, $a = 1/(2 \cdot 0.5) = 1$ and $T = 2\pi$. The orbit is the unit circle.
2. $r_{\min} = a(1 - e) = 0.1a = 0.5$, so $a = 5$, $r_{\max} = a(1 + e) = 9.5$ and $T = 2\pi \cdot 5^{3/2} = 70.248$.
3. The circle has $a = 2$ and $T = 2\pi \cdot 2^{3/2} = 17.772$. The other orbit has $E = 0.845 - 1 = -0.155$, so $a = 1/0.31 = 3.2258$ and $T = 36.403$. The second period is longer, since $T$ grows with $a$.
:::

::: answer chk:nwtn-runge-lenz
1. $\mathbf{M} = (0, 0, 1)$ and $\mathbf{x}' \times \mathbf{M} = (0, 1, 0) \times (0, 0, 1) = (1, 0, 0)$, so $\mathbf{A} = \mathbf{0}$. By @cor:nwtn-orbit-from-a the orbit is the circle $r = p = 1$.
2. $\mathbf{M} = (0, 0, 1.6)$ and $\mathbf{x}' \times \mathbf{M} = (2.56, 0, 0)$, so $\mathbf{A} = (1.56, 0, 0)$ and $e = 1.56$, a hyperbola.
3. No. The motion $\mathbf{x} = (\alpha\cos\omega t, \beta\sin\omega t, 0)$ with $\omega = \sqrt2$ solves $\mathbf{x}'' = -2\mathbf{x}$, and $\mathbf{M} = \alpha\beta\omega\mathbf{e}_3$. Then $\mathbf{x}' \times \mathbf{M} = \alpha\beta\omega^2(\beta\cos\omega t, \alpha\sin\omega t, 0)$. At $t = 0$ the vector is $(\alpha\beta^2\omega^2 - k, 0, 0)$, and at $\omega t = \pi/2$ it is $(0, \alpha^2\beta\omega^2 - k, 0)$. Both vanish only if $\alpha = \beta$. So for $\alpha \ne \beta$ no $k$ makes it constant.
:::

::: answer chk:nwtn-kepler-equation
1. $u = \pi$, since $\pi - e\sin\pi = \pi$, and the solution is unique by @prop:nwtn-kepler-unique. The point is $(-a(1 + e), 0)$, the farthest point, with $r = a(1 + e)$.
2. By the symmetries of @prop:nwtn-kepler-unique and @ex:nwtn-kepler-quarter, $u(-\pi/2) = -1.975289$ and $u(5\pi/2) = 2\pi + 1.975289 = 8.258475$.
3. At $t_0 + T/2$, $\ell = nT/2 = \pi$. By part 1, $u = \pi$, the farthest point.
:::

## Exercises

::: solution exr:nwtn-center-of-mass
The total mass is $6$. So $\mathbf{X}(0) = (1 \cdot (0, 0, 0) + 2 \cdot (3, 0, 0) + 3 \cdot (0, 2, 0))/6 = (1, 1, 0)$ and $\mathbf{P} = (1, 0, 0) + (0, 2, 0) + (0, 0, 3) = (1, 2, 3)$. In a closed system the internal forces come in pairs, so @prop:nwtn-momentum gives
$$ \mathbf{X}(t) = (1, 1, 0) + \frac{t}{6}(1, 2, 3) = \Bigl(1 + \frac{t}{6}, \ 1 + \frac{t}{3}, \ \frac{t}{2}\Bigr) . $$
:::

::: solution exr:nwtn-escape-speed
By @ex:nwtn-escape, $v_{\mathrm{esc}} = \sqrt{2k/(mr)} = \sqrt{1/2} = 0.707107$. The start with the speed $1$ has $E = \frac12 - \frac14 = \frac14 > 0$, so its orbit is a hyperbola and $r \to \infty$. Then $\frac12 v^2 = E + 1/r \to E$, so the speed tends to $v_\infty = \sqrt{2E} = 0.707107$. In general $v_\infty^2 = v^2 - v_{\mathrm{esc}}^2$.
:::

::: solution exr:nwtn-circular-energy
By @ex:nwtn-circular, $k/r_0^2 = M^2/(mr_0^3)$, and $v = M/(mr_0)$. So $mv^2 = M^2/(mr_0^2) = k/r_0$, and the kinetic energy is $\frac12 mv^2 = k/(2r_0)$. Then $E = k/(2r_0) - k/r_0 = -k/(2r_0) = U/2$, and the kinetic energy is $E - U = -E$.
:::

::: solution exr:nwtn-equal-masses
By @eq:nwtn-relative-gravity, $\mathbf{x} = \mathbf{x}_1 - \mathbf{x}_2$ moves by $\mathbf{x}'' = -2Gm\,\mathbf{x}/\lvert\mathbf{x}\rvert^3$. With $\mathbf{X} = \mathbf{0}$, @eq:nwtn-bodies gives $\mathbf{x}_1 = \mathbf{x}/2$ and $\mathbf{x}_2 = -\mathbf{x}/2$, so $\mathbf{x}$ runs on a circle of radius $2R$. By @prop:nwtn-third-law with $a = 2R$ and $m_1 + m_2 = 2m$,
$$ T = 2\pi\sqrt{\frac{(2R)^3}{2Gm}} = 4\pi\sqrt{\frac{R^3}{Gm}} . $$
:::

::: solution exr:nwtn-central-planar
The field is defined on $\mathbb{R}^3 \setminus \{\mathbf{0}\}$, so $\mathbf{x}(t) \ne \mathbf{0}$, and $r = \lvert\mathbf{x}\rvert$ is $C^1$ with $r' = \mathbf{x} \cdot \mathbf{x}'/r$. By (A1, @exr:double-cross), $\mathbf{x} \times (\mathbf{x} \times \mathbf{x}') = (\mathbf{x} \cdot \mathbf{x}')\mathbf{x} - r^2\mathbf{x}'$. The left side is $\mathbf{0}$, since $\mathbf{x} \times \mathbf{x}' = \mathbf{M}/m = \mathbf{0}$. So $\mathbf{x}' = (\mathbf{x} \cdot \mathbf{x}')\mathbf{x}/r^2$. Let $\mathbf{w} = \mathbf{x}/r$. Then
$$ \mathbf{w}' = \frac{\mathbf{x}'}{r} - \frac{(\mathbf{x} \cdot \mathbf{x}')\mathbf{x}}{r^3} = \mathbf{0} . $$
So $\mathbf{w}$ is a constant unit vector, and $\mathbf{x}(t) = r(t)\mathbf{w}$ lies on the line through $\mathbf{0}$ in the direction $\mathbf{w}$.
:::

::: solution exr:nwtn-third-law
Let $M > 0$ and $E < 0$. The orbit is the ellipse $r = p/(1 + e\cos(\theta - \theta_0))$, and by @eq:nwtn-m-polar the angle increases. The state $(\mathbf{x}, \mathbf{x}')$ is a function of $\theta$, since $r = r(\theta)$ and $\theta' = M/(mr^2)$. So the motion repeats exactly when $\theta$ has grown by $2\pi$, and in one period $T$ the segment sweeps the whole ellipse once. By @cor:nwtn-areal, $\pi ab = MT/(2m)$. With $b = \sqrt{ap}$ and $M = \sqrt{mkp}$ by @eq:nwtn-p-e,
$$ T = \frac{2\pi m a\sqrt{ap}}{\sqrt{mkp}} = 2\pi\sqrt{\frac{ma^3}{k}} . $$
:::

::: solution exr:nwtn-hyperbola
Here $m = k = 1$, $E = 1.28 - 1 = 0.28$, $M = 1.6$, $p = 2.56$ and $e = \sqrt{1 + 2 \cdot 0.28 \cdot 2.56} = \sqrt{2.4336} = 1.56$. Far away $\frac12 v^2 \to E$, so $v_\infty = \sqrt{0.56} = 0.748331$, and the impact parameter is $M/v_\infty = 2.138090$.

The orbit is $r = 2.56/(1 + 1.56\cos\theta)$ for $\lvert\theta\rvert < \theta_\infty$, where $\cos\theta_\infty = -1/1.56$, so $\theta_\infty = 2.266630$. As $r \to \infty$, the part $r\theta' = M/(mr)$ of the velocity in @eq:nwtn-polar-velocity tends to $0$, so the velocity points along $\pm\mathbf{e}_r$. The point comes in along the direction $-\mathbf{e}_r(-\theta_\infty) = \mathbf{e}_r(\pi - \theta_\infty)$ and leaves along $\mathbf{e}_r(\theta_\infty)$. The angle between them is $\chi = 2\theta_\infty - \pi$, so $\sin(\chi/2) = -\cos\theta_\infty = 1/e$. Here $\chi = 1.391668$, or $79.7367°$.
:::

::: solution exr:nwtn-virial
Let $T = \frac12 m\lvert\mathbf{x}'\rvert^2$ be the kinetic energy. Then
$$ (m\,\mathbf{x} \cdot \mathbf{x}')' = m\lvert\mathbf{x}'\rvert^2 + \mathbf{x} \cdot m\mathbf{x}'' = 2T - k\frac{\mathbf{x} \cdot \mathbf{x}}{\lvert\mathbf{x}\rvert^3} = 2T + U . $$
The left side is the derivative of a periodic function, so its mean over one period is $0$. Hence $2\langle T \rangle + \langle U \rangle = 0$. With $\langle T \rangle + \langle U \rangle = E$ this gives $\langle U \rangle = 2E$ and $\langle T \rangle = -E$. For the running orbit, $\langle U \rangle = -0.56$ and $\langle T \rangle = 0.28$.
:::

::: solution exr:nwtn-galilean-dimension
Apply $g' = g(s', \mathbf{u}', \mathbf{b}', R')$ and then $g = g(s, \mathbf{u}, \mathbf{b}, R)$:
$$ g(g'(t, \mathbf{x})) = (t + s + s', \ RR'\mathbf{x} + (R\mathbf{u}' + \mathbf{u})t + R\mathbf{b}' + \mathbf{u}s' + \mathbf{b}) . $$
So the product has the parameters $(s + s', \mathbf{u} + R\mathbf{u}', \mathbf{b} + R\mathbf{b}' + \mathbf{u}s', RR')$. The inverse in the proof of @prop:nwtn-galilean-structure is $(t - s, R^{\mathsf T}\mathbf{x} - R^{\mathsf T}\mathbf{u}t + R^{\mathsf T}(\mathbf{u}s - \mathbf{b}))$, with the parameters $(-s, -R^{\mathsf T}\mathbf{u}, R^{\mathsf T}(\mathbf{u}s - \mathbf{b}), R^{\mathsf T})$.

By @prop:nwtn-galilean-structure the parameter map from $\mathbb{R} \times \mathbb{R}^3 \times \mathbb{R}^3 \times O(3)$ onto the group is a bijection. By (G4, @prop:sie-orthogonal-group) with $n = 3$, $O(3)$ is a manifold of dimension $3$. So the group, with the structure carried over, is a manifold of dimension $1 + 3 + 3 + 3 = 10$. The formulas above are polynomials in the entries of the parameters, so the product and the inverse are smooth.
:::

::: solution exr:nwtn-quartic
The motion turns at $\pm1$, and @eq:nwtn-period with symmetry gives $T = 4\sqrt2\int_0^1 dx/\sqrt{1 - x^4}$, as in @chk:nwtn-one-degree. Write $1 - x^4 = (1 - x^2)(1 + x^2)$ and put $x = \cos\varphi$, $0 \le \varphi \le \pi/2$. Then $dx = -\sin\varphi \, d\varphi$ and $\sqrt{1 - x^2} = \sin\varphi$, so
$$ \int_0^1 \frac{dx}{\sqrt{1 - x^4}} = \int_0^{\pi/2} \frac{d\varphi}{\sqrt{1 + \cos^2\varphi}} = \int_0^{\pi/2} \frac{d\varphi}{\sqrt{2 - \sin^2\varphi}} = \frac{1}{\sqrt2} K\Bigl(\frac{1}{\sqrt2}\Bigr) . $$
So $T = 4K(1/\sqrt2)$. Since $\sin(\pi/4) = 1/\sqrt2$, this is $T(\pi/2) = 7.416299$ of @prop:nwtn-pendulum-period.
:::

::: solution exr:nwtn-runge-lenz
Let $r = \lvert\mathbf{x}\rvert$, so $r' = \mathbf{x} \cdot \mathbf{x}'/r$. By @prop:nwtn-central-planar, $\mathbf{M}$ is constant, so $(\mathbf{x}' \times \mathbf{M})' = \mathbf{x}'' \times \mathbf{M}$. With $\mathbf{x}'' = -k\mathbf{x}/(mr^3)$ and (A1, @exr:double-cross),
$$ \mathbf{x}'' \times \mathbf{M} = -\frac{k}{r^3}\,\mathbf{x} \times (\mathbf{x} \times \mathbf{x}') = -\frac{k}{r^3}\bigl((\mathbf{x} \cdot \mathbf{x}')\mathbf{x} - r^2\mathbf{x}'\bigr) = \frac{k\,\mathbf{x}'}{r} - \frac{k(\mathbf{x} \cdot \mathbf{x}')\mathbf{x}}{r^3} . $$
Also
$$ \Bigl(k\frac{\mathbf{x}}{r}\Bigr)' = \frac{k\,\mathbf{x}'}{r} - \frac{k\,r'\mathbf{x}}{r^2} = \frac{k\,\mathbf{x}'}{r} - \frac{k(\mathbf{x} \cdot \mathbf{x}')\mathbf{x}}{r^3} . $$
The two derivatives agree, so $\mathbf{A}' = \mathbf{0}$.
:::

::: solution exr:nwtn-pendulum-elliptic
For each $\varphi \in (0, \pi/2]$ the integrand of @eq:nwtn-k is strictly increasing in $k$ and greater than $1$ for $k > 0$. So $K$ is increasing and $K(k) > \pi/2$ for $0 < k < 1$. Since $\sin(A/2)$ is increasing on $(0, \pi)$, $T$ is increasing and $T(A) > 4 \cdot \pi/2 = 2\pi$.

Let $k' = \sqrt{1 - k^2}$. Then $1 - k^2\sin^2\varphi = \cos^2\varphi + k'^2\sin^2\varphi \le (\cos\varphi + k'\sin\varphi)^2$ on $[0, \pi/2]$. So for each $\delta \in (0, \pi/2)$,
$$ K(k) \ge \int_0^{\pi/2 - \delta} \frac{d\varphi}{\cos\varphi + k'\sin\varphi} \to \int_0^{\pi/2 - \delta} \frac{d\varphi}{\cos\varphi} \quad (k \to 1) . $$
The right side is $\log(\sec\varphi + \tan\varphi)$ at $\pi/2 - \delta$, which is as large as we like for small $\delta$. So $K(k) \to \infty$ as $k \to 1$, and $T(A) \to \infty$ as $A \to \pi$.

For $0 \le s \le \frac12$, Taylor's formula gives $(1 - s)^{-1/2} = 1 + s/2 + R(s)$ with $0 \le R(s) \le \frac38 (\frac12)^{-5/2} s^2 \le 3s^2$. With $s = k^2\sin^2\varphi$ and $\int_0^{\pi/2}\sin^2\varphi \, d\varphi = \pi/4$,
$$ K(k) = \frac{\pi}{2}\Bigl(1 + \frac{k^2}{4}\Bigr) + O(k^4) . $$
Since $k^2 = \sin^2(A/2) = A^2/4 + O(A^4)$, $T(A) = 4K = 2\pi(1 + A^2/16) + O(A^4)$.
:::

::: solution exr:nwtn-rosette
Here $U(1/u) = -ku + cu^2$, so $\frac{d}{du}U(1/u) = -k + 2cu$, and @eq:nwtn-binet-general gives $\ddot u + u = mk/M^2 - 2mcu/M^2$, that is $\ddot u + \gamma^2 u = mk/M^2$ with $\gamma > 0$. Its solutions are
$$ u = \frac{mk}{M^2\gamma^2} + C\cos\bigl(\gamma(\theta - \theta_0)\bigr) , \qquad C \ge 0 . $$
For $C > 0$, $u$ is largest, and $r$ least, at $\theta = \theta_0 + 2\pi j/\gamma$ for integers $j$. So from one nearest point to the next the angle grows by $2\pi/\gamma$, and the nearest point turns by $2\pi/\gamma - 2\pi$ in each turn.

In @fig:nwtn-rosette, $m = k = 1$, $c = -0.05$ and $M = 1.2$. So $\gamma^2 = 1 - 0.1/1.44 = 67/72$ and $mk/(M^2\gamma^2) = 1/1.34 = 50/67$. The start has $u = 1$ and $\dot u = -(m/M)r' = 0$, so $\theta_0 = 0$ and $C = 17/67$. The least $u$ is $33/67$, so $r_{\max} = 67/33 = 2.030303$. The turn is $2\pi\sqrt{72/67} - 2\pi = 0.230229$. Since $72 \cdot 67 = 4824$ lies strictly between $69^2$ and $70^2$, $\sqrt{72/67} = \sqrt{4824}/67$ is irrational.
:::

::: solution exr:nwtn-kepler-contraction
By the mean value theorem, $\lvert\sin u - \sin v\rvert \le \lvert u - v\rvert$, so $\lvert\varphi(u) - \varphi(v)\rvert \le e\lvert u - v\rvert$. Then $\lvert u_{j+1} - u_j\rvert \le e^j\lvert u_1 - u_0\rvert$, and for $i < j$,
$$ \lvert u_j - u_i\rvert \le \frac{e^i}{1 - e}\lvert u_1 - u_0\rvert . $$
So $(u_j)$ is a Cauchy sequence with a limit $L$. By continuity $\varphi(L) = L$, that is $L - e\sin L = \ell$, and $L = u^*$ by @prop:nwtn-kepler-unique. Also $\lvert u_j - u^*\rvert = \lvert\varphi(u_{j-1}) - \varphi(u^*)\rvert \le e^j\lvert u_0 - u^*\rvert$. For $u_0 = \ell$, $\lvert\ell - u^*\rvert = e\lvert\sin u^*\rvert \le e$, so $\lvert u_j - u^*\rvert \le e^{j+1}$.

For $e = 0.44$, $0.44^{j+1} \le 10^{-12}$ needs $j + 1 \ge 12/\log_{10}(1/0.44) = 33.66$, so $j = 33$ steps. On @ex:nwtn-kepler-quarter the error is below $10^{-12}$ after $15$ steps, since near the root the factor is $e\lvert\cos u^*\rvert = 0.173$.
:::

::: solution exr:nwtn-bertrand
1. Let $M > 0$. By @prop:nwtn-effective-potential, while $r$ grows from $r_{\min}$ to $r_{\max}$, $d\theta/dr = \theta'/r' = (M/r^2)/\sqrt{2(E - U_{\mathrm{eff}}(r))}$. Put $x = M/r$, so $dx = -M\,dr/r^2$ and $U_{\mathrm{eff}}(M/x) = W(x)$. The angle from the nearest to the farthest point is $\int_{x_1}^{x_2} dx/\sqrt{2(E - W(x))}$, and by symmetry in time the way back takes the same angle.

2. A circle of radius $r$ has $W'(x_0) = 0$ at $x_0 = M/r$. Now $W'(x) = x - (M/x^2)U'(M/x)$, so $x_0^3 = MU'(r)$ and $U'(r) > 0$. Next $W''(x) = 1 + (2M/x^3)U' + (M^2/x^4)U''$. With $M/x_0^3 = 1/U'(r)$ and $M^2/x_0^4 = r/U'(r)$,
$$ W''(x_0) = \frac{3U'(r) + rU''(r)}{U'(r)} . $$
By @eq:nwtn-period with the mass $1$, $\Phi$ is the period of the motion $y'' = -W'(y)$ with the energy $E$. For $W''(x_0) > 0$ and $E \to W(x_0)$ put $u = \pm\sqrt{2(W - W(x_0))}$ with the sign of $x - x_0$. This is a smooth coordinate near $x_0$, with $du/dx = \sqrt{W''(x_0)}$ at $x_0$. With $u = \sqrt{2(E - W(x_0))}\sin\varphi$, $\Phi = 2\int_{-\pi/2}^{\pi/2} (dx/du)\,d\varphi \to 2\pi/\sqrt{W''(x_0)} = \Phi_c$.

3. Part 2 is needed at every $r > 0$, so we first show that there is a stable circle, with $W''(x_0) > 0$, at every radius. Take a bounded orbit with $M > 0$ that is not a circle, as given. It is closed, so it has $x_1 < x_2$ and $W < E$ between them. So $W$ has its smallest value $W_0$ on $[x_1, x_2]$ at a point $x_0$ inside, and $W'(x_0) = 0$. Suppose that $W''(x_0) = 0$. By Taylor's formula, $W(x) - W_0 \le C|x - x_0|^3$ near $x_0$. Take $E'$ a little above $W_0$ and $\delta = ((E' - W_0)/C)^{1/3}$. Let $(x_1', x_2')$ be the interval around $x_0$ where $W < E'$, so it contains $(x_0 - \delta, x_0 + \delta)$. If $W' = 0$ at an end, an orbit with the energy $E'$ in this interval is bounded, tends to a circle and does not close. So $W' \ne 0$ at both ends, and part 1 gives $\Phi \ge 4\delta/\sqrt{2(E' - W_0)}$. This tends to $\infty$ as $E' \to W_0$, but $\Phi$ is constant. So $W''(x_0) > 0$.

Now let $G$ be the set of all $r > 0$ with $U'(r) > 0$ and $3U'(r) + rU''(r) > 0$. With $M^2 = r^3U'(r)$, these are the radii of the stable circles, so $G$ is open and contains $M/x_0$. By part 2, $\Phi_c = \Phi$ on $G$. Let $\Phi = 2\pi c$ with a constant $c > 0$. Then $U'/(3U' + rU'') = c^2$ on $G$, so $rU''/U' = \alpha - 1$ with $\alpha = 1/c^2 - 2 > -2$. Let $I$ be the interval of $G$ that contains $M/x_0$. On $I$, $(\log U')' = (\alpha - 1)/r$ and $U' = Cr^{\alpha - 1}$ with $C > 0$. Suppose that $I$ has an end $r_2$ with $0 < r_2 < \infty$. By continuity, $U'(r_2) = Cr_2^{\alpha - 1} > 0$ and $3U' + rU'' = (\alpha + 2)U' > 0$ at $r_2$. So $r_2 \in G$, which is not possible for an end of $I$. So $I$ is the whole half-line $r > 0$. For $\alpha \ne 0$, $U = ar^\alpha$ with $a = C/\alpha$, up to a constant. For $\alpha = 0$, $U = C\log r$, up to a constant. In both cases $U'/(3U' + rU'') = 1/(\alpha + 2)$.

4. Let $\alpha > 0$, so $a > 0$ and $W(x) = x^2/2 + aM^\alpha x^{-\alpha}$. As $E \to \infty$, $x_2 \to \infty$ and $x_1 \to 0$. Put $x = x_2 y$. Then $2(E - W) = x_2^2\bigl((1 - y^2) - \varepsilon(y^{-\alpha} - 1)\bigr)$ with $\varepsilon = 2aM^\alpha x_2^{-\alpha - 2} \to 0$. Put $g(y) = (1 - y^2) - \varepsilon(y^{-\alpha} - 1)$, so $\Phi = 2\int_{y_1}^1 dy/\sqrt{g(y)}$ with $y_1 = x_1/x_2$. Here $g$ is concave, and $g(y_1) = g(1) = 0$. Fix $\delta \in (0, 1)$. For small $\varepsilon$, $g(\delta) > 0$, so $y_1 < \delta$ and $g(y) \ge g(\delta)(y - y_1)/(\delta - y_1)$ on $[y_1, \delta]$. So $\int_{y_1}^\delta dy/\sqrt{g} \le 2\delta/\sqrt{g(\delta)}$, and this tends to $2\delta/\sqrt{1 - \delta^2}$. On $[\delta, 1]$, the quotient $(y^{-\alpha} - 1)/(1 - y)$ is bounded. So $g(y)/(1 - y^2) \to 1$ uniformly there, and $\int_\delta^1 dy/\sqrt{g} \to \int_\delta^1 dy/\sqrt{1 - y^2}$. Now let $\delta \to 0$. Then $\Phi \to 2\int_0^1 dy/\sqrt{1 - y^2} = \pi$.

Let $-2 < \alpha < 0$ and $\beta = -\alpha$, so $U = -br^{-\beta}$ with $b > 0$ and $W(x) = x^2/2 - bM^{-\beta}x^\beta$. The bounded orbits have $\min W < E < 0$. As $E \to 0$ from below, $x_1 \to 0$ and $x_2^{2 - \beta} \to 2bM^{-\beta}$. With $x = x_2 y$, $2(E - W) = x_2^2 g(y)$, where $g(y) = \eta y^\beta - y^2 - (\eta - 1)$ and $\eta = 2bM^{-\beta}x_2^{\beta - 2} \to 1$. In $z = y^\beta$, $G(z) = \eta z - z^{2/\beta} - (\eta - 1)$ is concave, since $2/\beta > 1$. It vanishes at $z_1 = y_1^\beta$ and at $1$. Fix $\delta \in (0, 1)$. As above, for $\eta$ near $1$, $z_1 < \delta$ and $G(z) \ge G(\delta)(z - z_1)/\delta$ on $[z_1, \delta]$. Put $\gamma = 1/\beta - 1 > -1/2$, so $dy = z^\gamma dz/\beta$. Then the part of $\int dy/\sqrt{g}$ with $z \in [z_1, \delta]$ is at most $\beta^{-1}\sqrt{\delta/G(\delta)}\int_{z_1}^\delta z^\gamma(z - z_1)^{-1/2}\,dz \le C_\beta\,\delta^{1/\beta}/\sqrt{G(\delta)}$. Here $G(\delta) \to \delta - \delta^{2/\beta}$, and $1/\beta > 1/2$, so this bound tends to $0$ as $\delta \to 0$. The constant $C_\beta$ does not depend on $z_1$, since $z^\gamma \le \delta^\gamma$ for $\gamma \ge 0$ and $z^\gamma \le (z - z_1)^\gamma$ for $\gamma < 0$. For $y \ge \delta^{1/\beta}$, $g(y)/(1 - y) \to (y^\beta - y^2)/(1 - y)$ uniformly. This limit is positive, with the value $2 - \beta$ at $y = 1$. So, as for $\alpha > 0$, $\Phi$ tends to the integral of the limit. Put $s = y^{(2 - \beta)/2}$. Then
$$ \Phi \to 2\int_0^1 \frac{dy}{\sqrt{y^\beta - y^2}} = \frac{4}{2 - \beta}\int_0^1 \frac{ds}{\sqrt{1 - s^2}} = \frac{2\pi}{2 + \alpha} . $$
Since $\Phi$ is constant and equal to $\Phi_c$: for $\alpha > 0$, $\pi = 2\pi/\sqrt{\alpha + 2}$ gives $\alpha = 2$. For $\alpha < 0$, $2\pi/(2 + \alpha) = 2\pi/\sqrt{2 + \alpha}$ gives $\alpha = -1$, so $U = -k/r$ with $k = -a > 0$. For $U = C\log r$, $\Phi = \Phi_c = 2\pi/\sqrt2$, an irrational multiple of $2\pi$, so the orbits do not close. With the facts taken as given in part 3, this proves @thm:nwtn-bertrand.
:::

::: solution exr:nwtn-newton-areas
1. By the two rules, $\mathbf{x}_{j+1} \times \mathbf{v}_{j+1} = \mathbf{x}_{j+1} \times (\mathbf{v}_j + c_{j+1}\mathbf{x}_{j+1}) = \mathbf{x}_{j+1} \times \mathbf{v}_j = (\mathbf{x}_j + h\mathbf{v}_j) \times \mathbf{v}_j = \mathbf{x}_j \times \mathbf{v}_j$, by @prop:cross-rules. The triangle $\mathbf{0}\mathbf{x}_j\mathbf{x}_{j+1}$ has the area $\frac12\lvert\mathbf{x}_j \times h\mathbf{v}_j\rvert$, the same for all $j$.

2. Let $S$ be the center, and let the body go from $A$ to $B$ in the time $h$. With no kick it would go on to $c$ with $Bc = AB$ on the same line. The triangles $SAB$ and $SBc$ have equal bases on one line and the same apex $S$, so they have equal areas. The kick at $B$ points along $BS$, so the body goes to a point $C$ with $cC$ parallel to $SB$. The triangles $SBC$ and $SBc$ have the common base $SB$, and $C$ and $c$ lie on a line parallel to it. So they have equal heights and equal areas. Hence $SAB$ and $SBC$ have equal areas, and so on for each step.

3. By @eq:nwtn-torque, $\mathbf{x} \times \mathbf{F} = \mathbf{M}' = \mathbf{0}$. By (A1, @exr:double-cross), $\mathbf{0} = \mathbf{x} \times (\mathbf{x} \times \mathbf{F}) = (\mathbf{x} \cdot \mathbf{F})\mathbf{x} - \lvert\mathbf{x}\rvert^2\mathbf{F}$. So $\mathbf{F} = (\mathbf{x} \cdot \mathbf{F}/\lvert\mathbf{x}\rvert^2)\,\mathbf{x}$, parallel to $\mathbf{x}$.
:::

::: solution exr:nwtn-compute
`OrbitElements(1, 1, x0, v0)` returns $T = 14.993321$. Ten periods of `Step` with the field `Newton(1)` give these largest changes of $\mathbf{A}$ and $E$ along the run, and the distance from the start at the end:

| $h$ | change of $\mathbf{A}$ | change of $E$ | distance from the start |
| --- | --- | --- | --- |
| $T/1000$ | $2.0 \times 10^{-8}$ | $5.0 \times 10^{-10}$ | $3.4 \times 10^{-7}$ |
| $T/4000$ | $7.8 \times 10^{-11}$ | $1.1 \times 10^{-12}$ | $9.1 \times 10^{-10}$ |

When $h$ shrinks by $4$, the three errors drop by the factors $256$, $456$ and $377$. For a method of order $4$, as @alg:foe-rk4, the factor $4^4 = 256$ is the expected one, and the energy and the distance do a little better here. The test `TestTenPeriods` of the package checks both rows.
:::

::: solution exr:nwtn-lean-torque
The map `crossProduct x` is linear, so `map_smul` turns `crossProduct x (c • x)` into `c • crossProduct x x`. Then `cross_self` gives `c • 0`, and `smul_zero` gives `0`.

```lean
example (x : Fin 3 → ℝ) (c : ℝ) : crossProduct x (c • x) = 0 := by
  rw [map_smul, cross_self, smul_zero]
```
:::
