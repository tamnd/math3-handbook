---
title: The Kepler problem again
---

Chapter 1 solved the Kepler problem with the Runge-Lenz vector (@thm:nwtn-runge-lenz). Now we solve it in space by separation, and we get canonical coordinates in which five of six variables are constant [@goldsteinpoolesafko2002, Chapter 10].

## Spherical coordinates

Let $U = -k/r$ with $k > 0$, and use spherical coordinates $(r, \vartheta, \varphi)$, with the angle $\vartheta$ from the $x_3$-axis. The Hamiltonian function is a chain (@prop:hjac-separation):
$$ H = \frac1{2m}\Bigl( p_r^2 + \frac{H_2}{r^2} \Bigr) - \frac kr , \qquad H_2 = p_\vartheta^2 + \frac{H_3^2}{\sin^2\vartheta} , \qquad H_3 = p_\varphi . $$ {#eq:hjac-spherical}
Here $H_3$ is the component $M_3$ of the angular momentum $\mathbf{M}$, and $H_2 = \lvert\mathbf{M}\rvert^2$. The second claim holds because $\lvert\mathbf{p}\rvert^2 = p_r^2 + \lvert\mathbf{M}\rvert^2/r^2$ by @prop:cross-orthogonal. As parameters we take $E$, $M = \lvert\mathbf{M}\rvert$ and $M_3$. Suppose that
$$ \lvert M_3 \rvert < M , \qquad -\frac{mk^2}{2M^2} < E < 0 . $$ {#eq:hjac-kepler-domain}
So the orbit is an ellipse with $0 < e < 1$, and its plane is not the plane $x_3 = 0$. The point where the motion crosses the plane $x_3 = 0$ upward is the ascending node. Let $\iota$ be the inclination, with $\cos\iota = M_3/M$ and $0 < \iota < \pi$.

At the ascending node $\vartheta$ decreases, so $p_\vartheta < 0$ there. Let $r_{\min}$ be the lower turning point, and let
$$ S = M_3\varphi + \int_\vartheta^{\pi/2}\sqrt{M^2 - \frac{M_3^2}{\sin^2s}}\,ds + \int_{r_{\min}}^r\sqrt{2mE + \frac{2mk}s - \frac{M^2}{s^2}}\,ds . $$ {#eq:hjac-kepler-s}

::: proposition prop:hjac-kepler (The complete integral of the Kepler problem) {lean="none: the integrals from the turning points are in Lean, but the angles of the orbit in space are not worked out there"}
On the set where @eq:hjac-kepler-domain holds, $p_r > 0$ and $p_\vartheta < 0$, the function $S$ is a complete integral with the parameters $(E, M, M_3)$. Let $u$ be the eccentric anomaly, and let $f$ be the angle at the center from the nearest point to the body. Let $\psi$ be the angle from the ascending node to the body, and $h$ the angle from the $x_1$-axis to the node. Then
$$ \frac{\partial S}{\partial E} = \frac T{2\pi}(u - e\sin u) , \qquad \frac{\partial S}{\partial M} = \psi - f , \qquad \frac{\partial S}{\partial M_3} = h . $$ {#eq:hjac-kepler-derivatives}
:::

::: proof
By @prop:hjac-separation $S$ is a complete integral, and by @lem:hjac-turning we may differentiate under the integrals.

*The radius.* Write $r = a(1 - e\cos u)$ with $0 < u < \pi$. The last root in @eq:hjac-kepler-s is $w_r = \sqrt{mk/a}\;ae\sin u/r$, since its square has the zeros $a(1 \pm e)$. For the second integral put $v = 1/r$ and use $2mE + 2mkv - M^2v^2 = \frac{m^2k^2}{M^2}\bigl( e^2 - (\frac{M^2v}{mk} - 1)^2 \bigr)$. The integrals from $r_{\min}$ to $r$ are
$$ \int\frac{m\,dr}{w_r} = \sqrt{\frac{ma^3}k}\,(u - e\sin u) , \qquad \int\frac{M\,dr}{r^2w_r} = \arccos\Bigl( \frac1e\Bigl( \frac{M^2}{mkr} - 1 \Bigr) \Bigr) . $$ {#eq:hjac-true-anomaly}
The root is $T/(2\pi)$ by @prop:nwtn-third-law, and the second integral is $f$ by the equation of the conic (@thm:nwtn-kepler-orbit).

*The angles.* By @exr:hjac-central the integral over $\vartheta$ has the derivative $\psi$ in $M$ and $-(\varphi - h)$ in $M_3$. So $\partial S/\partial M = \psi - f$ and $\partial S/\partial M_3 = h$.
:::

Now @thm:hjac-jacobi gives everything about the motion. The second and the third function are constant: the direction to the nearest point and the node do not move. The first function is $t + \text{const}$, which is Kepler's equation @prop:nwtn-kepler-equation. @fig:hjac-kepler compares this with a numerical solution of Newton's equation.

::: figure fig:hjac-kepler {fig=c8-hjac-kepler width=0.75}
The running orbit. The curve is a Runge-Kutta solution of Newton's equation. The dots come from the integrals @eq:hjac-central-motion, for equal steps of $s$ in @eq:hjac-substitution. Both have $e = 0.44$. For $U = -1/r$ the variable $s$ is the eccentric anomaly $u$.
:::

## Delaunay variables

The derivative in $E$ grows by $T$ in each period. A better parameter than $E$ turns it into an angle, which grows by $2\pi$.

::: definition def:hjac-delaunay (Delaunay variables) {lean="none: it needs the angles of the orbit in space from the complete integral of the Kepler problem, which is not in Lean"}
Let $\mathcal{D}$ be the set of the states $(\mathbf{x}, \mathbf{p})$ of the Kepler problem with $0 < e < 1$ and $\lvert M_3 \rvert < M$. The **Delaunay variables** of a state in $\mathcal{D}$ are the three momenta
$$ \Lambda = \sqrt{mka} , \qquad M = \lvert\mathbf{M}\rvert , \qquad M_3 , $$ {#eq:hjac-delaunay}
and three angles modulo $2\pi$. The mean anomaly is $\ell = 2\pi(t - t_0)/T$, where $t_0$ is a time at the nearest point. The angle $g$ goes in the plane of the orbit from the ascending node to the nearest point, and $h$ goes from the $x_1$-axis to the ascending node.
:::

In astronomy the momenta are written $L$, $G$ and $H$. Here $L$ is the Lagrangian and $H$ the Hamiltonian function, so we use other letters.

::: proposition prop:hjac-delaunay (The Delaunay map is canonical) {lean="none: it needs the complete integral of the Kepler problem, which is not in Lean"}
The map $(\mathbf{x}, \mathbf{p}) \mapsto (\ell, g, h, \Lambda, M, M_3)$ is a canonical diffeomorphism from $\mathcal{D}$ onto $(\mathbb{R}/2\pi\mathbb{Z})^3 \times \{0 < M < \Lambda, \lvert M_3 \rvert < M\}$, with the form $d\ell \wedge d\Lambda + dg \wedge dM + dh \wedge dM_3$. In these variables
$$ H = -\frac{mk^2}{2\Lambda^2} , \qquad \ell' = \frac{mk^2}{\Lambda^3} = \frac{2\pi}T , $$ {#eq:hjac-delaunay-h}
and the other five variables are constant.
:::

::: proof
From $E = -k/(2a)$ we get $H$. Its derivative $mk^2/\Lambda^3 = \sqrt{k/(ma^3)}$ is $2\pi/T$.

*Where $p_r > 0$ and $p_\vartheta < 0$.* Put $E = -mk^2/(2\Lambda^2)$ into $S$. The result is a generating function with the new momenta $\Lambda$, $M$, $M_3$. By @eq:hjac-kepler-derivatives and the chain rule its derivatives in them are $u - e\sin u = \ell$, $\psi - f = g$ and $h$. So the map, call it $\Delta$, is canonical there by @prop:hjac-generating.

*Everywhere.* The map $\Delta$ is smooth on $\mathcal{D}$. Indeed $e\cos u = 1 - r/a$, $e\sin u = \mathbf{x} \cdot \mathbf{p}/\Lambda$ and $e > 0$ make $u$ and $\ell$ smooth. The angles $g$ and $h$ are angles between vectors that are smooth and not $0$. Let $\sigma$ be the difference of the pulled back form and $\omega$. The flow of $H$ keeps $\omega$. The map $\Delta$ carries it to $\ell \mapsto \ell + 2\pi s/T(\Lambda)$, the flow of @eq:hjac-delaunay-h, which keeps the new form. So the flow of $H$ keeps $\sigma$. If $g \ne \pi/2$, then somewhere on the orbit $0 < f < \pi$ and $\cos(f + g) > 0$, that is $p_r > 0$ and $p_\vartheta < 0$. There $\sigma = 0$, and so $\sigma = 0$ along the whole orbit. A small rotation of the state about $\mathbf{M}$ changes $g$, so the states with $g = \pi/2$ have no interior point. And $\sigma$ is continuous. So $\sigma = 0$ on $\mathcal{D}$.

A canonical map is a local diffeomorphism. The six values determine the ellipse, its place in space and the place of the body on it, and every value in the given set occurs. So $\Delta$ is a bijection, and hence a diffeomorphism.
:::

::: pitfall pit:hjac-delaunay (Where the variables fail)
For a circular orbit there is no nearest point, and $\ell$ and $g$ are not defined. If the orbit lies in the plane $x_3 = 0$, there is no node, and $g$ and $h$ are not defined. For motion in this plane with $\mathbf{M} = M\mathbf{e}_3$, $0 < M < \Lambda$, use the pairs $(\ell, \Lambda)$ and $(\varpi, M)$, where $\varpi$ is the angle from the $x_1$-axis to the nearest point. The proof works for them with $S = M\theta + \int w_r\,dr$.
:::

::: algorithm alg:hjac-delaunay (Delaunay variables from a position and a momentum)
1. input: $m > 0$, $k > 0$, a state $(\mathbf{x}, \mathbf{p})$ with $\mathbf{x} \ne \mathbf{0}$
2. compute $E = \lvert\mathbf{p}\rvert^2/(2m) - k/\lvert\mathbf{x}\rvert$, $\mathbf{M} = \mathbf{x} \times \mathbf{p}$ and $\mathbf{A} = \frac1m\mathbf{p} \times \mathbf{M} - k\,\mathbf{x}/\lvert\mathbf{x}\rvert$
3. stop if $E \ge 0$, $\mathbf{M} = \mathbf{0}$, $\mathbf{A} = \mathbf{0}$ or $M_1 = M_2 = 0$: the state is not in $\mathcal{D}$
4. put $a = -k/(2E)$, $\Lambda = \sqrt{mka}$ and $M = \lvert\mathbf{M}\rvert$
5. let $u$ be the angle of the vector $(1 - \lvert\mathbf{x}\rvert/a, \; \mathbf{x} \cdot \mathbf{p}/\Lambda)$ and $e$ its length, and put $\ell = u - e\sin u$
6. with $\mathbf{n} = (-M_2, M_1, 0)$, let $h$ be the angle of $(-M_2, M_1)$, and let $g$ be the angle of $\bigl( \mathbf{n} \cdot \mathbf{A}, \; (\mathbf{M} \times \mathbf{n}) \cdot \mathbf{A}/M \bigr)$
7. return $(\ell, g, h, \Lambda, M, M_3)$ with the angles in $[0, 2\pi)$
:::

```go file=examples/C8/hamjac/hamjac.go region=delaunay

// Variables returns the Delaunay variables of the state (x, p) of a mass m in
// the potential energy -k/r. It fails if the orbit is not an ellipse with
// 0 < e < 1, or if its plane is the plane x3 = 0.
func Variables(m, k float64, x, p kepler.Vec) (Delaunay, error) {
    r := x.Norm()
    e := p.Dot(p)/(2*m) - k/r
    am := x.Cross(p)
    a := p.Cross(am).Scale(1 / m).Add(x.Scale(-k / r))
    if e >= 0 || am.Norm() == 0 || a.Norm() == 0 || (am[0] == 0 && am[1] == 0) {
        return Delaunay{}, ErrState
    }
    axis := -k / (2 * e)
    lambda := math.Sqrt(m * k * axis)
    ec, es := 1-r/axis, x.Dot(p)/lambda // e cos u and e sin u
    node := kepler.Vec{-am[1], am[0], 0}
    return Delaunay{
        L:      angle(math.Atan2(es, ec) - es),
        G:      angle(math.Atan2(am.Cross(node).Dot(a)/am.Norm(), node.Dot(a))),
        H:      angle(math.Atan2(am[0], -am[1])),
        Lambda: lambda, M: am.Norm(), M3: am[2],
    }, nil
}

// angle moves an angle to the interval [0, 2 pi).
func angle(x float64) float64 {
    x = math.Mod(x, 2*math.Pi)
    if x < 0 {
        x += 2 * math.Pi
    }
    if x >= 2*math.Pi {
        x = 0
    }
    return x
}

```

Near the excluded cases the vectors in steps 5 and 6 are short, and the angles get large errors.

::: example ex:hjac-running-delaunay (The running orbit)
Let $m = k = 1$ and $a = 25/14$. Then $\Lambda = \sqrt{25/14} = 1.336306$, $H = -1/(2\Lambda^2) = -0.28$ and $\ell' = \Lambda^{-3} = 0.419066$, which is $2\pi/14.993321$. The orbit lies in the plane $x_3 = 0$, so by @pit:hjac-delaunay its variables are $\ell$, $\varpi = 0$, $\Lambda$ and $M = 1.2$. Tilt it by $30$ degrees about the $x_1$-axis: $\mathbf{p}(0) = (0, 1.2\cos\frac\pi6, 0.6)$. Now all six variables exist. At the start $\ell = g = h = 0$, and $M_3 = 1.2\cos\frac\pi6 = 1.039230$.
:::

@fig:hjac-delaunay compares two angles along this orbit.

::: figure fig:hjac-delaunay {fig=c8-hjac-delaunay width=0.8}
Two periods of the running orbit along a Runge-Kutta solution. The mean anomaly $\ell$ (accent), from step 5 of @alg:hjac-delaunay, grows along a line of slope $0.419066$. The angle $f$ at the center (dashed) grows fast near the nearest point and slowly far from it. Both grow by $2\pi$ in each period.
:::

The variables are most useful when $H$ is a little different from the Kepler problem, for example for the moon. Then all of them except $\ell$ change slowly. @def:kam-averaging-principle describes such slow changes, and @prop:kam-homological shows which terms of a small disturbance can be removed to first order.

::: check chk:hjac-kepler
1. Find $\Lambda$ and $\ell'$ for $m = k = 1$ and a circular orbit of radius $r_0$. Which of the Delaunay variables exist for a circular orbit?
2. Express $e$ by $\Lambda$ and $M$.
3. What is the shape of the orbits with $M_3 = 0$ and $M > 0$? Which of them are in $\mathcal{D}$?
:::
