---
title: Kepler's problem
---

The **Kepler problem** is the motion of a point of mass $m$ in the central field with the potential energy
$$ U(r) = -\frac{k}{r} , \qquad k > 0 . $$
For a planet of mass $m$ around a fixed sun of mass $m_0$, $k = G m_0 m$. By @eq:nwtn-relative-gravity the two-body problem of gravitation is the case $m = \mu$, $k = G m_1 m_2$. This section finds the orbits and proves **Kepler's laws**: the planets move on ellipses with the sun at a focus, they sweep equal areas in equal times, and the square of the period is proportional to the cube of the semi-major axis [@arnold1989, §8], [@landau1976, §15].

## Binet's equation

The trick is to describe the orbit by $u = 1/r$ as a function of the angle $\theta$, not of the time. Let $M > 0$. Then $\theta$ is a strictly increasing function of $t$ by @eq:nwtn-m-polar, so its inverse exists, and $r$ and $u$ are $C^2$ functions of $\theta$.

::: proposition prop:nwtn-binet (Binet's equation)
Let a point of mass $m$ move in a central field with the potential energy $U(r)$ and the angular momentum $M > 0$. Then $u(\theta) = 1/r$ satisfies
$$ \frac{d^2 u}{d\theta^2} + u = -\frac{m}{M^2} \frac{d}{du} U(1/u) . $$ {#eq:nwtn-binet-general}
For the Kepler problem this is the linear equation
$$ \frac{d^2 u}{d\theta^2} + u = \frac{mk}{M^2} . $$ {#eq:nwtn-binet}
:::

::: proof
Write $\dot u$ for $du/d\theta$. By the chain rule and @eq:nwtn-m-polar, $\theta' = Mu^2/m$, and
$$ r' = \frac{d}{dt} \frac1u = -\frac{\dot u}{u^2} \theta' = -\frac{M}{m} \dot u , \qquad r'' = -\frac{M}{m} \ddot u \, \theta' = -\frac{M^2}{m^2} u^2 \ddot u . $$
Put this into the radial equation of @prop:nwtn-effective-potential, $m r'' = -U'(r) + M^2/(mr^3)$:
$$ -\frac{M^2}{m} u^2 \ddot u = -U'(1/u) + \frac{M^2}{m} u^3 . $$
Divide by $-M^2u^2/m$. Since $\frac{d}{du} U(1/u) = -U'(1/u)/u^2$, this is @eq:nwtn-binet-general. For $U = -k/r$, $U(1/u) = -ku$, whose derivative is $-k$.
:::

## The orbits are conics

::: theorem thm:nwtn-kepler-orbit (The orbits of the Kepler problem)
Let a motion of the Kepler problem have the energy $E$ and the angular momentum $M > 0$. Let
$$ p = \frac{M^2}{mk} , \qquad e = \sqrt{1 + \frac{2EM^2}{mk^2}} . $$ {#eq:nwtn-p-e}
Then, for a suitable angle $\theta_0$, the orbit is the curve
$$ r = \frac{p}{1 + e\cos(\theta - \theta_0)} , $$ {#eq:nwtn-conic}
taken where $1 + e\cos(\theta - \theta_0) > 0$. It is a conic with a focus at the center and the eccentricity $e$. It is a circle if $e = 0$, an ellipse if $E < 0$, a parabola if $E = 0$ and one branch of a hyperbola if $E > 0$. For $E < 0$ the semi-major axis is $a = -k/(2E)$, and $p = a(1 - e^2)$.
:::

::: proof
The solutions of @eq:nwtn-binet are $u = 1/p + C\cos(\theta - \theta_0)$ with constants $C \ge 0$ and $\theta_0$: a particular solution plus the solutions of $\ddot u + u = 0$, written in amplitude and phase. Let $\varepsilon = Cp \ge 0$, so that $u = (1 + \varepsilon\cos\varphi)/p$ with $\varphi = \theta - \theta_0$, which is @eq:nwtn-conic with $\varepsilon$ in place of $e$.

To find $\varepsilon$, express the energy by $u$. By @eq:nwtn-radial-energy and $r' = -(M/m)\dot u$,
$$ E = \frac{M^2}{2m}(\dot u^2 + u^2) - ku . $$
Here $\dot u^2 + u^2 = (1 + \varepsilon^2 + 2\varepsilon\cos\varphi)/p^2$. With $M^2/(mp) = k$,
$$ E = \frac{k}{2p}(1 + \varepsilon^2 + 2\varepsilon\cos\varphi) - \frac{k}{p}(1 + \varepsilon\cos\varphi) = \frac{k}{2p}(\varepsilon^2 - 1) . $$
So $\varepsilon^2 = 1 + 2pE/k = 1 + 2EM^2/(mk^2)$, and $\varepsilon = e$.

If $e = 0$, the orbit is the circle $r = p$. Let $e > 0$ and turn the axes so that $\theta_0 = 0$. With $\psi = \theta + \pi$ we have $\cos\theta = -\cos\psi$, so @eq:nwtn-conic becomes $r = e(p/e)/(1 - e\cos\psi)$. By @thm:plr-conic this is the conic with the focus at the pole, the eccentricity $e$ and the directrix at the distance $p/e$ from the focus, turned by the angle $\pi$. A turn keeps the kind of a conic. By @thm:fdx-eccentricity it is an ellipse for $e < 1$, a parabola for $e = 1$ and a hyperbola for $e > 1$. Since $k$ and $p$ are positive, $e < 1$, $e = 1$ and $e > 1$ hold exactly when $E < 0$, $E = 0$ and $E > 0$. For $e > 1$ the motion has $r > 0$, and by @thm:plr-conic these points form the branch around the focus.

For $e < 1$ the nearest and the farthest points are at $\varphi = 0$ and $\varphi = \pi$, with $r = p/(1 + e)$ and $r = p/(1 - e)$. Their sum is the major axis $2a = 2p/(1 - e^2)$. So $p = a(1 - e^2)$, and $1 - e^2 = -2pE/k$ gives $a = -k/(2E)$.
:::

For an ellipse the angle grows at the rate $\theta' = M/(mr^2) \ge M/(m r_{\max}^2) > 0$. So $\theta$ grows without bound, and the point runs round the whole ellipse again and again. Its semi-minor axis is $b = a\sqrt{1 - e^2} = \sqrt{ap}$, as in the proof of @thm:fdx-eccentricity. The energy fixes $a$, and the angular momentum then fixes $e$.

@fig:nwtn-conics shows the four kinds of orbit from one start.

::: figure fig:nwtn-conics {fig=c8-nwtn-conics width=0.75}
Orbits of a unit mass in the field $-\mathbf{x}/\lvert\mathbf{x}\rvert^3$ that start at $(1, 0)$ with the velocity $(0, v)$. Here $M = v$, $p = v^2$ and $E = v^2/2 - 1$, so $e = \lvert v^2 - 1 \rvert$. The speeds $1$, $1.2$, $\sqrt2$ and $1.6$ give a circle ($e = 0$), the running ellipse ($e = 0.44$), a parabola ($e = 1$) and a hyperbola ($e = 1.56$). The program checks each curve against a Runge-Kutta run to $10^{-7}$.
:::

## Kepler's third law

::: proposition prop:nwtn-third-law (Kepler's third law)
An elliptic orbit of the Kepler problem with the semi-major axis $a$ has the period
$$ T = 2\pi \sqrt{\frac{m a^3}{k}} , \qquad \text{so} \qquad T^2 = \frac{4\pi^2 a^3}{G m_0} $$
for a planet around a fixed sun of mass $m_0$. For two bodies, with $a$ the semi-major axis of the relative orbit, $T^2 = 4\pi^2 a^3 / (G(m_1 + m_2))$.
:::

::: proof
The proof of the first formula is @exr:nwtn-third-law: the area $\pi ab$ of the ellipse is swept at the rate $M/(2m)$ of @cor:nwtn-areal. For a fixed sun, $k = G m_0 m$. For two bodies, $m = \mu$ and $k = G m_1 m_2$, so $m/k = 1/(G(m_1 + m_2))$. @sec:nwtn-kepler-equation gives a second proof.
:::

So $T^2/a^3$ is the same for all planets of the sun, up to the small term $m_2$ in $m_1 + m_2$. This is Kepler's third law, as he found it in the tables of the planets.

::: example ex:nwtn-running-elements (The elements of the running orbit)
The running orbit has $m = 1$, $k = 1$, $\mathbf{x}_0 = (1, 0, 0)$ and $\mathbf{x}_0' = (0, 1.2, 0)$. Then:

1. $E = \frac12 \cdot 1.44 - 1 = -0.28 = -7/25$ and $\mathbf{M} = \mathbf{x}_0 \times \mathbf{x}_0' = (0, 0, 1.2)$;
2. $p = M^2/(mk) = 1.44$ and $e^2 = 1 - 2 \cdot 0.28 \cdot 1.44 = 0.1936$, so $e = 0.44$;
3. $a = -k/(2E) = 1/0.56 = 25/14 = 1.785714$ and $b = \sqrt{ap} = 1.603567$;
4. $r_{\min} = p/(1 + e) = 1$ and $r_{\max} = p/(1 - e) = 18/7 = 2.571429$;
5. $T = 2\pi (25/14)^{3/2} = 14.993321$.

At the start $r' = 0$ and $r = r_{\min}$, so the start is the nearest point and $\theta_0 = 0$. The orbit is $r = 1.44/(1 + 0.44\cos\theta)$, the curve of @fig:nwtn-opening. The time average of the energy terms is the subject of @exr:nwtn-virial.
:::

::: example ex:nwtn-escape (The escape speed)
A point with $M > 0$ at the distance $r$ from the center escapes to infinity exactly when its orbit is a parabola or a hyperbola, that is when $E \ge 0$. So the condition is $\frac12 m v^2 \ge k/r$, or
$$ v \ge v_{\mathrm{esc}} = \sqrt{\frac{2k}{mr}} = \sqrt{\frac{2Gm_0}{r}} . $$
The escape speed is $\sqrt2$ times the circular speed of @ex:nwtn-circular, whatever the direction of the start, as long as it does not point along the line through the center. In the running units at $r = 1$ it is $\sqrt2 = 1.414214$, the speed of the parabola in @fig:nwtn-conics.
:::

::: pitfall pit:nwtn-binet-zero (Binet's equation needs M > 0)
For $M = 0$ the angle does not change, and $u$ is not a function of $\theta$. Then the orbit is a segment of a line through the center, not a conic. The formula @eq:nwtn-p-e gives $p = 0$ and $e = 1$, a degenerate parabola. Treat this case by @sec:nwtn-one-degree.
:::

::: check chk:nwtn-kepler
1. For $m = k = 1$, a motion has $E = -0.5$ and $M = 1$. Find $p$, $e$, $a$ and $T$.
2. A comet has $e = 0.9$ and $r_{\min} = 0.5$ in units with $m = k = 1$. Find $a$, $r_{\max}$ and $T$.
3. Which orbit has a larger period in the field $-\mathbf{x}/\lvert\mathbf{x}\rvert^3$: the circle of radius 2, or the ellipse from $(1, 0)$ with the velocity $(0, 1.3)$?
:::
