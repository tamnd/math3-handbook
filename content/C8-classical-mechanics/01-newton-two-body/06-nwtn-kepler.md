---
title: Kepler's problem
---

The **Kepler problem** is the motion of a point of mass $m$ in the central field with the potential energy $U(r) = -k/r$, $k > 0$. For a planet around a fixed sun of mass $m_0$, $k = G m_0 m$. By @eq:nwtn-relative-gravity the two-body problem of gravitation is the case $m = \mu$, $k = G m_1 m_2$. This section proves **Kepler's laws** [@arnold1989, §8], [@landau1976, §15]. The planets move on ellipses with the sun at a focus, and they sweep equal areas in equal times. The square of the period is proportional to the cube of the semi-major axis.

## Binet's equation

The trick is to describe the orbit by $u = 1/r$ as a function of the angle. Let $M > 0$. Then $\theta$ is strictly increasing in $t$ by @eq:nwtn-m-polar, so $r$ and $u$ are $C^2$ functions of $\theta$. Write $\dot u = du/d\theta$.

::: proposition prop:nwtn-binet (Binet's equation)
In a central field with the potential energy $U(r)$ and $M > 0$, the function $u(\theta) = 1/r$ satisfies
$$ \ddot u + u = -\frac{m}{M^2} \frac{d}{du} U(1/u) . $$ {#eq:nwtn-binet-general}
For the Kepler problem this is $\ddot u + u = mk/M^2$.
:::

::: proof
By @eq:nwtn-m-polar, $\theta' = Mu^2/m$. So $r' = -\dot u \, \theta'/u^2 = -(M/m)\dot u$ and $r'' = -(M/m)\ddot u \, \theta' = -(M^2/m^2) u^2 \ddot u$. The radial equation $m r'' = -U'(r) + M^2/(mr^3)$ of @prop:nwtn-effective-potential becomes
$$ -\frac{M^2}{m} u^2 \ddot u = -U'(1/u) + \frac{M^2}{m} u^3 . $$
Divide by $-M^2u^2/m$, and use $\frac{d}{du} U(1/u) = -U'(1/u)/u^2$. For $U = -k/r$, $U(1/u) = -ku$.
:::

::: lean prop:nwtn-binet
:::

## The orbits are conics

::: theorem thm:nwtn-kepler-orbit (The orbits of the Kepler problem)
Let a motion of the Kepler problem have the energy $E$ and $M > 0$, and let
$$ p = \frac{M^2}{mk} , \qquad e = \sqrt{1 + \frac{2EM^2}{mk^2}} . $$ {#eq:nwtn-p-e}
Then for some angle $\theta_0$ the orbit is the curve
$$ r = \frac{p}{1 + e\cos(\theta - \theta_0)} , $$ {#eq:nwtn-conic}
where $1 + e\cos(\theta - \theta_0) > 0$. It is a conic with a focus at the center and the eccentricity $e$: a circle if $e = 0$, an ellipse if $E < 0$, a parabola if $E = 0$ and one branch of a hyperbola if $E > 0$. For $E < 0$ the semi-major axis is $a = -k/(2E)$, and $p = a(1 - e^2)$.
:::

::: proof
The solutions of $\ddot u + u = 1/p$ are $u = (1 + \varepsilon\cos\varphi)/p$ with $\varphi = \theta - \theta_0$, for constants $\varepsilon \ge 0$ and $\theta_0$. By the energy of @prop:nwtn-effective-potential and $r' = -(M/m)\dot u$,
$$ E = \frac{M^2}{2m}(\dot u^2 + u^2) - ku = \frac{k}{2p}(1 + \varepsilon^2 + 2\varepsilon\cos\varphi) - \frac{k}{p}(1 + \varepsilon\cos\varphi) = \frac{k}{2p}(\varepsilon^2 - 1) , $$
since $M^2/(mp) = k$. So $\varepsilon^2 = 1 + 2pE/k$, and $\varepsilon = e$.

If $e = 0$, the orbit is the circle $r = p$. Let $e > 0$ and $\theta_0 = 0$. With $\psi = \theta + \pi$, @eq:nwtn-conic becomes $r = e(p/e)/(1 - e\cos\psi)$. By @thm:plr-conic this is the conic with the focus at the pole, the eccentricity $e$ and the directrix at the distance $p/e$, turned by $\pi$. By @thm:fdx-eccentricity it is an ellipse, a parabola or a hyperbola as $e < 1$, $e = 1$ or $e > 1$, that is as $E < 0$, $E = 0$ or $E > 0$. For $e > 1$ the motion has $r > 0$, the branch around the focus by @thm:plr-conic.

The motion covers the whole curve. Since $r \ge p/(1 + e)$, the energy bounds the speed, so on each bounded time interval the state stays in a compact set. So the solution exists for all times (N4, @thm:exu-blowup). Also $\theta' = M/(mr^2) > 0$. If $\theta$ had a limit where $1 + e\cos(\theta - \theta_0) > 0$, then $r$ would stay bounded and $\theta'$ would stay above a positive constant, a contradiction. The same holds as $t \to -\infty$.

For $e < 1$ the nearest and the farthest points have $r = p/(1 + e)$ and $r = p/(1 - e)$. Their sum is $2a = 2p/(1 - e^2)$, and $1 - e^2 = -2pE/k$ gives $a = -k/(2E)$.
:::

::: lean thm:nwtn-kepler-orbit
:::

On an ellipse, $\theta' = M/(mr^2) \ge M/(m r_{\max}^2) > 0$, so the point runs round the ellipse again and again. Its semi-minor axis is $b = a\sqrt{1 - e^2} = \sqrt{ap}$. The energy fixes $a$, and then the angular momentum fixes $e$. @fig:nwtn-conics shows the four kinds of orbit from one start.

::: figure fig:nwtn-conics {fig=c8-nwtn-conics width=0.75}
Orbits of a unit mass in the field $-\mathbf{x}/\lvert\mathbf{x}\rvert^3$ from $(1, 0)$ with the velocity $(0, v)$. Here $M = v$, $p = v^2$ and $E = v^2/2 - 1$, so $e = \lvert v^2 - 1 \rvert$. The speeds $1$, $1.2$, $\sqrt2$ and $1.6$ give a circle, the running ellipse, a parabola and a hyperbola, with $e = 0$, $0.44$, $1$ and $1.56$.
:::

## Kepler's third law

::: proposition prop:nwtn-third-law (Kepler's third law)
An elliptic orbit with the semi-major axis $a$ has the period $T = 2\pi \sqrt{m a^3/k}$. So $T^2 = 4\pi^2 a^3/(G m_0)$ around a fixed sun of mass $m_0$, and $T^2 = 4\pi^2 a^3/(G(m_1 + m_2))$ for two bodies, with $a$ from the relative orbit.
:::

::: proof
The first formula is @exr:nwtn-third-law: the area $\pi ab$ is swept at the rate $M/(2m)$ of @cor:nwtn-areal. Then put $k = G m_0 m$, or $m = \mu$ and $k = G m_1 m_2$. @sec:nwtn-kepler-equation gives a second proof.
:::

::: lean prop:nwtn-third-law
:::

::: example ex:nwtn-running-elements (The elements of the running orbit)
The running orbit has $m = k = 1$, $\mathbf{x}_0 = (1, 0, 0)$ and $\mathbf{v}_0 = (0, 1.2, 0)$. Then $E = 0.72 - 1 = -0.28$ and $\mathbf{M} = (0, 0, 1.2)$. So $p = 1.44$, $e^2 = 1 - 2 \cdot 0.28 \cdot 1.44 = 0.1936$ and $e = 0.44$. Next $a = 1/0.56 = 25/14 = 1.785714$, $b = \sqrt{ap} = 1.603567$, $r_{\min} = p/(1 + e) = 1$ and $r_{\max} = p/(1 - e) = 2.571429$. The period is $T = 2\pi (25/14)^{3/2} = 14.993321$. At the start $r = r_{\min}$, so $\theta_0 = 0$, and the orbit is $r = 1.44/(1 + 0.44\cos\theta)$, as in @fig:nwtn-opening.
:::

::: example ex:nwtn-escape (The escape speed)
A point with $M > 0$ escapes to infinity exactly when its orbit is a parabola or a hyperbola, that is when $E \ge 0$, or $\frac12 m v^2 \ge k/r$:
$$ v \ge v_{\mathrm{esc}} = \sqrt{\frac{2k}{mr}} = \sqrt{\frac{2Gm_0}{r}} . $$
This is $\sqrt2$ times the circular speed of @ex:nwtn-circular. In the running units at $r = 1$ it is $\sqrt2 = 1.414214$, the speed of the parabola in @fig:nwtn-conics.
:::

::: pitfall pit:nwtn-binet-zero (Binet's equation needs M > 0)
For $M = 0$ the angle does not change, and $u$ is not a function of $\theta$. The orbit lies on a half-line from the center, not a conic, although @eq:nwtn-p-e gives $p = 0$ and $e = 1$.
:::

::: check chk:nwtn-kepler
1. For $m = k = 1$, a motion has $E = -0.5$ and $M = 1$. Find $p$, $e$, $a$ and $T$.
2. A comet has $e = 0.9$ and $r_{\min} = 0.5$ with $m = k = 1$. Find $a$, $r_{\max}$ and $T$.
3. Which has the longer period in the field $-\mathbf{x}/\lvert\mathbf{x}\rvert^3$: the circle of radius 2, or the orbit from $(1, 0)$ with the velocity $(0, 1.3)$?
:::
