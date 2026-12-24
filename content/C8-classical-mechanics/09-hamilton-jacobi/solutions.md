---
title: Solutions
---

## Check yourself

::: answer chk:hjac-opening
1. $p = 2P$ and $Q = 2q$, so the map is $(q, p) \mapsto (2q, \frac12p)$.
2. $p = Pq$ and $Q = \frac12q^2$. So the map is $(q, p) \mapsto (\frac12q^2, p/q)$, and $dQ \wedge dP = q\,dq \wedge \bigl( \frac1qdp - \frac p{q^2}dq \bigr) = dq \wedge dp$. It is the cotangent lift of $h(q) = \frac12q^2$.
3. $Q^i - q^i = \varepsilon\,\partial G/\partial P_i$ and $p_i - P_i = \varepsilon\,\partial G/\partial q^i$. To the first order we may take $G$ at $(q, p)$. So $Q - q = \varepsilon\,\partial G/\partial p$ and $P - p = -\varepsilon\,\partial G/\partial q$. This is one step of the length $\varepsilon$ along the field $X_G$, that is, Hamilton's equations for $G$.
:::

::: answer chk:hjac-equation
1. $\frac12\bigl( (\partial_xS)^2 + (\partial_yS)^2 \bigr) - 1/\sqrt{x^2 + y^2} = E$.
2. No. It solves the equation with $K = P_1^2$ for a unit mass, but it does not depend on $P_2$. The matrix of the mixed derivatives has a column of zeros.
3. For $K = P$ we need $\frac12(S')^2 = P$, so $S = \pm\sqrt{2P}\,q$ with $P > 0$. Then $Q = \pm q/\sqrt{2P}$. Its rate is $K'(P) = 1$, so $Q$ is the time since the point was at $0$. For $K = \frac12P^2$ take $S = qP$. Then $Q = q$ is the position, and its rate is the velocity $P$. We may add a function of $P$ to $S$. This only moves $Q$ by a constant on each motion.
:::

::: answer chk:hjac-principal
1. The velocity is $(q - q_0)/(t - t_0)$, so $\mathcal{S} = m\lvert q - q_0 \rvert^2/(2(t - t_0))$. Then $\frac1{2m}\lvert \partial\mathcal{S}/\partial q \rvert^2 = m\lvert q - q_0 \rvert^2/(2(t - t_0)^2) = -\partial\mathcal{S}/\partial t$.
2. $\partial\mathcal{S}/\partial q = \nu(q\cos\nu t - q_0)/\sin\nu t$. The motion is $q(s) = q_0\cos\nu s + \frac{p_0}\nu\sin\nu s$ with $p_0 = \nu(q - q_0\cos\nu t)/\sin\nu t$. Its last momentum is $-\nu q_0\sin\nu t + p_0\cos\nu t = \nu\bigl( q\cos\nu t - q_0(\cos^2\nu t + \sin^2\nu t) \bigr)/\sin\nu t$, the same value.
3. Exactly one for each $q$, since $\sin\frac{3\pi}2 = -1$ and so $p_0 = -q$. The motions cross at $t = \pi$, but later they separate again. The first momentum is a smooth function of $(q, t)$ for $\pi < t < 2\pi$ too, and there $\mathcal{S}$ is defined by the same formula. But the action has no minimum at these motions.
:::

::: answer chk:hjac-separation
1. Take $P_j$ as the energy of the oscillator $j$. Then $w_j = \pm\sqrt{2P_j - \nu_j^2(q^j)^2}$ and $K = P_1 + P_2$.
2. $w_x = P_1$ and $w_y = \pm\sqrt{2(E - by) - P_1^2}$. For $b \ne 0$ and the upper sign, $S = P_1x - \frac1{3b}\bigl( 2(E - by) - P_1^2 \bigr)^{3/2}$, with the parameters $(P_1, E)$ and $K = E$.
3. The implicit function theorem needs it to solve for $w_j$. At a turning point $\partial H/\partial p_r = p_r/m = 0$. There the two solutions $\pm\sqrt{\dots}$ meet, and neither is a smooth function of $r$ and the parameters.
:::

::: answer chk:hjac-kepler
1. For a circular orbit $a = r_0$. So $\Lambda = \sqrt{r_0}$ and $\ell' = r_0^{-3/2}$. The momenta $\Lambda = M$ and $M_3$ exist, and $h$ exists if $\lvert M_3 \rvert < M$. The angles $\ell$ and $g$ do not exist.
2. $M^2 = mka(1 - e^2) = \Lambda^2(1 - e^2)$, so $e = \sqrt{1 - M^2/\Lambda^2}$.
3. $M_3 = 0$ means that $\mathbf{M}$ is orthogonal to the $x_3$-axis, so the plane of the orbit contains this axis. The shape is any conic with the focus $\mathbf{0}$. The ellipses with $0 < e < 1$ are in $\mathcal{D}$, since $0 < M$. The coordinates $\vartheta$, $\varphi$ fail where such an orbit crosses the axis, but the Delaunay variables do not.
:::

::: answer chk:hjac-two-centers
1. At rest at $(0, y)$ both terms of @eq:hjac-two-centers-f are $0$, so $F = 0$. On the $x$-axis $xp_y - yp_x = 0$, so $F = \frac12c^2p_x^2 + cx\bigl( \frac{k_1}{x + c} - \frac{k_2}{x - c} \bigr)$.
2. $H = (p_\xi^2 + p_\eta^2)/(2c^2(\cosh^2\xi - \cos^2\eta))$ is the free particle in elliptic coordinates, and $F = \frac12\bigl( (xp_y - yp_x)^2 + c^2p_x^2 \bigr)$. The angular momentum and $p_x$ are both constant here.
3. On the segment $\xi = 0$, so $\cosh\xi = 1$. But $\cosh\xi \ge 1.926074$ along the motion.
:::

::: answer chk:hjac-fronts
1. The fronts are circles about $0$. The rays solve $q' = \sqrt{2E}\,q/\lvert q \rvert$, so they are the radii, run outward with the speed $\sqrt{2E}$.
2. The usual radius is about $0.1/\sqrt{2(1 - y)}$. This is $0.070711$ at $y = 0$ and $0.1$ at $y = \frac12$.
3. $S$ is smooth on the sphere without the two poles. With $U = 0$ and $E = \frac12$ the Jacobi metric is the usual metric. Part 3 says that an arc of a meridian between two points is shorter than every other curve in $V$ between them. For two points on different meridians it gives only the lower bound $S(q_1) - S(q_0)$ for the length.
:::

## Exercises

::: solution exr:hjac-identity
$p_i = \partial S/\partial q^i = P_i$ and $Q^i = \partial S/\partial P_i = q^i$. For the second function $p = P$ and $Q = q + a$, a translation of the positions.
:::

::: solution exr:hjac-swap
From @prop:hjac-types, $p = \partial S_1/\partial q = Q$ and $P = -\partial S_1/\partial Q = -q$. For this map $\partial Q/\partial p = 1$, $\partial P/\partial p = 0$, $\partial Q/\partial q = 0$ and $\partial P/\partial q = -1$. So it has the types $S_1$ and $S_4$. It has no function $S_2(q, P)$ or $S_3(p, Q)$, since $P = -q$ and $Q = p$: these pairs are not coordinates. The function $S_4(p, P) = pP$ gives $q = -P$ and $Q = p$.
:::

::: solution exr:hjac-free
The equation is $\frac{\partial S}{\partial t} + \frac1{2m}\bigl\lvert \frac{\partial S}{\partial q} \bigr\rvert^2 = 0$. Here $\frac{\partial S}{\partial t} = -m\lvert q - P \rvert^2/(2t^2)$ and $\frac{\partial S}{\partial q} = m(q - P)/t$, so it holds. The matrix of the mixed derivatives is $-\frac mtI$, which is invertible. Now $Q = \partial S/\partial P = -m(q - P)/t$. So $q(t) = P - \frac1mQt$: the parameter $P$ is the position at $t = 0$, and $-Q$ is the momentum. This $S$ is the principal function with the start $q_0 = P$.
:::

::: solution exr:hjac-generating
1. Let $A = (\partial^2S/\partial q^i\,\partial P_j)$. The derivative of $\alpha(q, P) = (q, \partial S/\partial q)$ has the determinant $\det A$, and the derivative of $\beta(q, P) = (\partial S/\partial P, P)$ has the determinant $\det A^{\mathsf T}$. Both are not $0$. By @thm:inverse-function both maps are diffeomorphisms from a neighborhood of $(q_0, P_0)$ onto open sets. So $\Phi = \beta \circ \alpha^{-1}$ is a diffeomorphism from a neighborhood of $(q_0, p_0)$ onto one of $(Q_0, P_0)$, and @eq:hjac-generating says exactly that $\Phi(\alpha(q, P)) = \beta(q, P)$. Equation @eq:hjac-ds is the definition of $dS$. Its derivative gives $\alpha^*\bigl( \sum dq^i \wedge dp_i \bigr) = \beta^*\bigl( \sum dQ^i \wedge dP_i \bigr)$. Since $\alpha$ is a diffeomorphism, $\Phi$ is canonical.
2. Now $\alpha$ is injective on $D$. It is a local diffeomorphism, so $\alpha(D)$ is open, and $\alpha^{-1}$ is smooth on it. Then $\Phi = \beta \circ \alpha^{-1}$ is defined on all of $\alpha(D)$, and it is canonical by the same computation. (It is injective only if $\beta$ is.)
3. The derivative of $(q, p) \mapsto (q, P(q, p))$ has the determinant $\det(\partial P/\partial p) \ne 0$. So $(q, P)$ are coordinates near the point. In them the form $\theta = p\,dq + Q\,dP$ has $d\theta = -\sum dq^i \wedge dp_i + \sum dQ^i \wedge dP_i = 0$. On a ball about $(q_0, P_0)$ there is an $S$ with $dS = \theta$ by @thm:drc-poincare-lemma, and this is @eq:hjac-generating. Its matrix is $\partial p/\partial P$ at a fixed $q$, the inverse of $\partial P/\partial p$, so it is invertible. Two such functions have the same differential, so on a ball they differ by a constant.
:::

::: solution exr:hjac-oscillator
Put $E = \nu I$. Then for $\lvert q \rvert < \sqrt{2I/\nu}$
$$ S(q, I) = \int_0^q\sqrt{2\nu I - \nu^2s^2}\,ds , \qquad Q = \frac{\partial S}{\partial I} = \int_0^q\frac{\nu\,ds}{\sqrt{2\nu I - \nu^2s^2}} = \arcsin\Bigl( q\sqrt{\frac{\nu}{2I}} \Bigr) , \qquad K(I) = \nu I . $$
With $\varphi = Q$ we get $q = \sqrt{2I/\nu}\sin\varphi$ and $p = \sqrt{2\nu I - \nu^2q^2} = \sqrt{2\nu I}\cos\varphi$. The new equations are $I' = 0$ and $\varphi' = \nu$. For $\nu = 1$ these are the formulas of @ex:cano-polar. The generating function gives only the part $\lvert\varphi\rvert < \frac\pi2$ where $p > 0$. The formulas for $q$ and $p$ are canonical for all $\varphi$.
:::

::: solution exr:hjac-falling
The equation is $\frac12\bigl( (\partial_xS)^2 + (\partial_yS)^2 \bigr) + by = E$. On the set $2(E - by) > P_1^2$, for the rising part of the motion,
$$ S = P_1x - \frac1{3b}\bigl( 2(E - by) - P_1^2 \bigr)^{3/2} . $$
Let $w = \sqrt{2(E - by) - P_1^2}$. Then $\partial S/\partial y = w$ and the matrix of the derivatives of $(P_1, w)$ in $(P_1, E)$ has the determinant $1/w \ne 0$. Here $K = E$. By @thm:hjac-jacobi
$$ \frac{\partial S}{\partial E} = -\frac wb = t - t_0 , \qquad \frac{\partial S}{\partial P_1} = x + \frac{P_1w}b = Q^1 . $$
So $x = Q^1 + P_1(t - t_0)$. From $w^2 = b^2(t - t_0)^2$ we get $y = \frac1b\bigl( E - \frac12P_1^2 \bigr) - \frac b2(t - t_0)^2$. For $P_1 \ne 0$ put $t - t_0 = (x - Q^1)/P_1$. The orbit is the parabola $y = \frac1b\bigl( E - \frac12P_1^2 \bigr) - \frac b{2P_1^2}(x - Q^1)^2$. The falling part, with $-w$, gives the other half of it.
:::

::: solution exr:hjac-central
1. Where $w_r > 0$, $r$ is increasing in $t$, so we may use $r$ as the variable of the motion. Then $\dfrac{d\theta}{dr} = \dfrac{\theta'}{r'} = \dfrac{M}{mr^2}\cdot\dfrac m{w_r} = \dfrac M{r^2w_r}$. Integrate in $r$.
2. We have $M_3 = M\cos\iota$ and $\sin^2\vartheta = 1 - \sin^2\iota\sin^2\psi$. So $\sin^2\vartheta - \cos^2\iota = \sin^2\iota\cos^2\psi$, and the root is
$$ \sqrt{M^2 - \frac{M_3^2}{\sin^2\vartheta}} = \frac{M\sin\iota\cos\psi}{\sin\vartheta} . $$
From $-\sin\vartheta\,d\vartheta = \sin\iota\cos\psi\,d\psi$ we get $-d\vartheta/\text{root} = d\psi/M$. The limits $s = \vartheta$ and $s = \frac\pi2$ belong to $\psi$ and $0$. So the derivative in $M$ is
$$ \int_\vartheta^{\pi/2}\frac{M\,ds}{\sqrt{M^2 - M_3^2/\sin^2s}} = \int_0^\psi d\psi' = \psi , $$
and the derivative in $M_3$ is $-\int_0^\psi\dfrac{\cos\iota}{\sin^2\vartheta}\,d\psi'$. Along the motion $mr^2\sin^2\vartheta\,\varphi' = M_3$ and $mr^2\psi' = M$. So $d\varphi/d\psi = \cos\iota/\sin^2\vartheta$. This is a fact about the great circle, and it does not depend on how the body runs along it. At the node $\varphi = h$ and $\psi = 0$. So the integral is $-(\varphi - h)$.
:::

::: solution exr:hjac-running
$E = \frac12 \cdot 1.44 - 1 = -0.28$ and $a = 1/0.56 = 25/14 = 1.785714$. So $\Lambda = \sqrt a = 1.336306$ and $\ell' = \Lambda^{-3} = 0.419066$. The body starts at the nearest point, since $\mathbf{x} \cdot \mathbf{p} = 0$ and $1 < a$. So $\ell = \pi/2$ at $t = T/4 = 3.748330$. At this time $u - 0.44\sin u = \pi/2$, so $u > \pi/2$. The body is nearer to the farthest point: its coordinate $a(\cos u - e)$ along the axis is negative (@sec:nwtn-kepler-equation), so $f > \pi/2$. It is more than a quarter of the way round the center.
:::

::: solution exr:hjac-compute
| $N$ | $2t - T$ | $2\theta - 2\pi$ |
| --- | --- | --- |
| 1 | $0$ | $2.62 \cdot 10^{-3}$ |
| 2 | $0$ | $-7.60 \cdot 10^{-4}$ |
| 4 | $0$ | $-2.35 \cdot 10^{-6}$ |
| 8 | $0$ | $-2 \cdot 10^{-11}$ |

Here $0$ means less than $10^{-12}$. For $U = -1/r$ the variable $s$ is the eccentric anomaly, and $dt/ds = \sqrt a\,r = \sqrt a\,a(1 - e\cos s)$. The Gauss points of all parts together lie symmetrically about $s = \pi/2$, where $\cos s$ is odd. So the cosine gives $0$, and the constant is integrated exactly. This happens only for $s_1 = \pi$. For the angle $d\theta/ds$ is a constant times $1/(1 - e\cos s)$, and the error falls fast with $N$, but it is not $0$. The function in the package is `Quadrature` in `examples/C8/hamjac`.
:::

::: solution exr:hjac-lean
The lemma needs three facts: $f$ is integrable on the interval, $f$ is measurable near $x$, and $f$ is continuous at $x$. All follow from the continuity of $f$.

```lean
example (f : ℝ → ℝ) (hf : Continuous f) (x : ℝ) :
    HasDerivAt (fun u => ∫ s in (0 : ℝ)..u, f s) (f x) x :=
  intervalIntegral.integral_hasDerivAt_right (hf.intervalIntegrable 0 x)
    (hf.stronglyMeasurableAtFilter _ _) hf.continuousAt
```
:::

::: solution exr:hjac-time
Use $(q, P, t)$ as coordinates of the space of states and times. This is possible near each point of the domain, by @eq:hjac-mixed. Then $dS = p\,dq + Q\,dP + \frac{\partial S}{\partial t}dt$. Take $d$ of both sides, and use $d\frac{\partial S}{\partial t} = dK - dH$. The result is
$$ \sum_i dq^i \wedge dp_i + dH \wedge dt = \sum_i dQ^i \wedge dP_i + dK \wedge dt . $$
Call this form $\Omega_H$. A curve $(q(t), p(t), t)$ with the tangent vector $V$ solves Hamilton's equations for $H$ if and only if $i_V\Omega_H = 0$. Indeed, $V$ has the components $q'$, $p'$ and $1$, so
$$ i_V\Omega_H = \sum_i \Bigl( q'^i - \frac{\partial H}{\partial p_i} \Bigr) dp_i - \sum_i \Bigl( p_i' + \frac{\partial H}{\partial q^i} \Bigr) dq^i + c\,dt $$
with some number $c$. If $i_V\Omega_H = 0$, then all the brackets are $0$. If the brackets are $0$, then $c = i_V\Omega_H(V) = \Omega_H(V, V) = 0$, and so $i_V\Omega_H = 0$. The right side of the first equation has the same form in $(Q, P)$ and $K$. So the same condition on the same curve says that $(Q(t), P(t))$ solves Hamilton's equations for $K$.
:::

::: solution exr:hjac-jacobi
All derivatives of $S$ are taken at $(q(t), P, t)$ and those of $H$ at $(q(t), p(t), t)$.

1. Differentiate @eq:hjac-jacobi in $t$, and @eq:hjac-time in $P_i$:
$$ \sum_j\frac{\partial^2S}{\partial P_i\,\partial q^j}q'^j + \frac{\partial^2S}{\partial P_i\,\partial t} = 0 , \qquad \frac{\partial^2S}{\partial P_i\,\partial t} + \sum_j\frac{\partial H}{\partial p_j}\frac{\partial^2S}{\partial P_i\,\partial q^j} = 0 . $$
Subtract. Then $\sum_j\frac{\partial^2S}{\partial P_i\,\partial q^j}\bigl( q'^j - \frac{\partial H}{\partial p_j} \bigr) = 0$ for all $i$. The matrix is invertible, so $q'^j = \partial H/\partial p_j$. Next differentiate $p_i(t) = \partial S/\partial q^i$ in $t$, and @eq:hjac-time in $q^i$:
$$ p_i' = \sum_j\frac{\partial^2S}{\partial q^i\,\partial q^j}q'^j + \frac{\partial^2S}{\partial q^i\,\partial t} , \qquad \frac{\partial^2S}{\partial q^i\,\partial t} + \frac{\partial H}{\partial q^i} + \sum_j\frac{\partial H}{\partial p_j}\frac{\partial^2S}{\partial q^i\,\partial q^j} = 0 . $$
With $q'^j = \partial H/\partial p_j$ the two give $p_i' = -\partial H/\partial q^i$.
2. Put $Q^i = \frac{\partial S}{\partial P_i}(q_0, P, t_0)$. By @eq:hjac-complete and @thm:implicit-function the equations @eq:hjac-jacobi have a smooth solution $\tilde{q}(t)$ near $t_0$ with $\tilde{q}(t_0) = q_0$. By part 1, $\tilde{q}(t)$ and $\tilde{p}(t) = \frac{\partial S}{\partial q}(\tilde{q}(t), P, t)$ solve Hamilton's equations. They have the first values $q_0$ and $p_0$. A solution is determined by its first values, so this is the motion.
3. In the new coordinates $H$ is $K(P)$ by @eq:hjac-kp. The map does not depend on $t$, so by @prop:hjac-time the motions solve Hamilton's equations for $K$. These are $P_i' = -\partial K/\partial Q^i = 0$ and $Q'^i = \partial K/\partial P_i$. The right side is constant, since $P$ is constant. So $Q^i(t) = Q^i(0) + \frac{\partial K}{\partial P_i}t$, and $Q^i = \frac{\partial S}{\partial P_i}(q(t), P)$.
:::

::: solution exr:hjac-principal-function
The solution of Hamilton's equations depends smoothly on $s$ and on the first momentum, and this is a smooth function of $(q, t)$. So $\gamma_{q, t}(s)$ is smooth in $(q, t, s)$, and $\mathcal{S}$ is smooth.

*The derivative in $q$.* Fix $t$ and change $q^i$ by $\varepsilon$. The curves $\gamma_{q + \varepsilon e_i, t}$ are a variation of $\gamma = \gamma_{q, t}$ on $[t_0, t]$. Its field $h = \partial_\varepsilon\gamma$ has $h(t_0) = 0$ and $h(t) = e_i$, as the ends are $q_0$ and $q + \varepsilon e_i$. By @thm:varp-first-variation the derivative of the action is the end term $L_v \cdot h$ at $t$ minus the one at $t_0$, plus an integral that is $0$ for a motion. So $\partial\mathcal{S}/\partial q^i = p_i$.

*The derivative in $t$.* Fix $q$ and let $h(s) = \partial_t\gamma_{q, t}(s)$. Again $h(t_0) = 0$. Differentiate $\gamma_{q, t}(t) = q$ in $t$. This gives $\gamma_{q, t}'(t) + h(t) = 0$, so $h(t) = -v$, where $v$ is the last velocity. In @eq:hjac-principal both the upper limit and the curve depend on $t$. So
$$ \frac{\partial\mathcal{S}}{\partial t} = L(q, v, t) + p \cdot h(t) = L - p \cdot v = -H(q, p, t) . $$
Together this is @eq:hjac-dprincipal. Put $p = \partial\mathcal{S}/\partial q$ into the last formula. The result is @eq:hjac-time.
:::

::: solution exr:hjac-turning
By @lem:li-differentiate-under, $g(s, P) = (s - \rho)\,h(s, P)$ with the smooth function $h = \int_0^1\frac{\partial g}{\partial r}(\rho + \tau(s - \rho), P)\,d\tau$. We have $h > 0$ at $s = \rho$, where $h = \partial g/\partial r$, and for $\rho < s < R$, where $g > 0$. Put $s = \rho + y^2$. Then $F = G(\sqrt{r - \rho(P)}, P)$ with
$$ G(x, P) = \int_0^x2y^2\sqrt{h(\rho + y^2, P)}\,dy . $$
$G$ is smooth, so $F$ is smooth for $r > \rho$. Let $r_1$ lie between $\rho(P)$ and $r$. On $[r_1, r]$ we may differentiate under the integral, so $\partial_{P_j}F(r, P) - \partial_{P_j}F(r_1, P)$ is the integral of $\frac{\partial g/\partial P_j}{2\sqrt g}$ from $r_1$ to $r$. Let $r_1 \to \rho(P)$, and put $x = \sqrt{r_1 - \rho}$. Then
$$ \partial_{P_j}F(r_1, P) = \partial_{P_j}G - \frac{\partial_{P_j}\rho}{2x}\,\partial_xG \to 0 , $$
since $\partial_{P_j}G = O(x^3)$ and $\partial_xG = O(x^2)$. The integral converges at $\rho$, since its integrand is at most a constant times $1/\sqrt{s - \rho}$.
:::

::: solution exr:hjac-two-centers
1. The formula $\cosh(\xi + i\eta) = \cosh\xi\cos\eta + i\sinh\xi\sin\eta$ gives $x + iy = c\cosh(\xi + i\eta)$. Its derivative is $c\sinh(\xi + i\eta)$, with the square of the absolute value $D = c^2(\cosh^2\xi - \cos^2\eta)$. So $dx^2 + dy^2 = D(d\xi^2 + d\eta^2)$, and the kinetic energy is $(p_\xi^2 + p_\eta^2)/(2D)$. By @eq:hjac-elliptic-distances $D = r_1r_2$. So
$$ -\frac{k_1}{r_1} - \frac{k_2}{r_2} = -\frac{k_1r_2 + k_2r_1}D = \frac{-c(k_1 + k_2)\cosh\xi + c(k_1 - k_2)\cos\eta}D . $$
2. This is case 2 of @prop:hjac-separation with
$$ \begin{gathered} A_1 = \tfrac12p_\xi^2 - c(k_1 + k_2)\cosh\xi , \quad A_2 = \tfrac12p_\eta^2 + c(k_1 - k_2)\cos\eta , \\ B_1 = c^2\cosh^2\xi , \quad B_2 = -c^2\cos^2\eta . \end{gathered} $$
With $\beta = -F$ the equations @eq:hjac-quotient are @eq:hjac-two-centers-momenta.
3. Off the segment let $F = -(A_1 - HB_1) = A_2 - HB_2$. The functions $A_1$ and $B_1$ depend only on $(\xi, p_\xi)$, and $A_2$, $B_2$ only on $(\eta, p_\eta)$. So $\{A_1, HD\} = \{A_1, A_1 + A_2\} = 0$ and $\{B_1, HD\} = \{B_1, A_1\}$, where $HD = A_1 + A_2$ and $D = B_1 + B_2$. By the product rule
$$ D\{A_1, H\} = -H\{A_1, B_1\} , \qquad D\{B_1, H\} = \{B_1, A_1\} . $$
So $D\{A_1 - HB_1, H\} = -H\{A_1, B_1\} - H\{B_1, A_1\} = 0$, and $F$ is constant along each motion.

   Now compute $F = \frac12p_\eta^2 + c(k_1 - k_2)\cos\eta + Hc^2\cos^2\eta$ in $x$, $y$. From $p_\eta = -c\cosh\xi\sin\eta\,p_x + c\sinh\xi\cos\eta\,p_y$ and @eq:hjac-elliptic one gets, by multiplying out,
$$ p_\eta^2 + c^2\cos^2\eta\,(p_x^2 + p_y^2) - (xp_y - yp_x)^2 = c^2p_x^2\bigl( \cos^2\eta + \cosh^2\xi\sin^2\eta - \sinh^2\xi\sin^2\eta \bigr) = c^2p_x^2 . $$
The rest is $c\cos\eta\bigl( k_1(1 - \frac{c\cos\eta}{r_1}) - k_2(1 + \frac{c\cos\eta}{r_2}) \bigr)$. Since $r_1 - c\cos\eta = r_2 + c\cos\eta = c\cosh\xi$, it is $c\cos\eta \cdot c\cosh\xi\,(k_1/r_1 - k_2/r_2) = cx(k_1/r_1 - k_2/r_2)$. This is @eq:hjac-two-centers-f. The formula is smooth away from the two centers, and so is $\{F, H\}$. This bracket is $0$ at all states off the segment. These states are dense, so it is $0$ on the segment too.
:::

::: solution exr:hjac-parabolic
Here $x + iy = \frac12(\sigma + i\tau)^2$, so $dx^2 + dy^2 = (\sigma^2 + \tau^2)(d\sigma^2 + d\tau^2)$. With $x = \frac12(\sigma^4 - \tau^4)/(\sigma^2 + \tau^2)$ and $1/r = 2/(\sigma^2 + \tau^2)$,
$$ H = \frac{\frac12p_\sigma^2 + \frac12p_\tau^2 - 2k + \frac b2(\sigma^4 - \tau^4)}{\sigma^2 + \tau^2} . $$
This is case 2 of @prop:hjac-separation. We put half of $-2k$ into each part. The momenta are
$$ \tfrac12p_\sigma^2 = E\sigma^2 + k - \tfrac b2\sigma^4 + \beta , \qquad \tfrac12p_\tau^2 = E\tau^2 + k + \tfrac b2\tau^4 - \beta . $$
As in @exr:hjac-two-centers, $\beta$ is constant along the motion. Multiply the first equation by $\tau^2$ and the second one by $\sigma^2$, and subtract, to remove $E$:
$$ (\sigma^2 + \tau^2)\beta = \tfrac12(\tau^2p_\sigma^2 - \sigma^2p_\tau^2) + k(\sigma^2 - \tau^2) + \tfrac b2\sigma^2\tau^2(\sigma^2 + \tau^2) . $$
From $p_\sigma = \sigma p_x + \tau p_y$ and $p_\tau = -\tau p_x + \sigma p_y$ we get $\tau p_\sigma + \sigma p_\tau = (\sigma^2 + \tau^2)p_y$ and $\tau p_\sigma - \sigma p_\tau = 2\sigma\tau p_x - (\sigma^2 - \tau^2)p_y = -2M$. So $\beta = -p_yM + kx/r + \frac12by^2$. Hence $p_yM - kx/r - \frac12by^2 = -\beta$ is constant. For $b = 0$ it is the first component of the Runge-Lenz vector for a unit mass. The coordinates fail at the center $\sigma = \tau = 0$.
:::

::: solution exr:hjac-optics
1. In the first variation the start moves too, and gives the end term $-p_0 \cdot h(t_0)$. So the principal function of both ends has $d\mathcal{S} = p\,dq - p_0\,dq_0 - E\,dt$. With $W = \mathcal{S} + Et$ we get $dW = p\,dq - p_0\,dq_0 + t\,dE$. The energy at both ends is $E$, so
$$ \frac1{2m}\Bigl\lvert \frac{\partial W}{\partial q} \Bigr\rvert^2 + U(q) = E , \qquad \frac1{2m}\Bigl\lvert \frac{\partial W}{\partial q_0} \Bigr\rvert^2 + U(q_0) = E . $$
2. The length in the Jacobi metric is $\int\sqrt{2m(E - U)}\,d\lvert q \rvert$. By @thm:varp-jacobi-metric the motions of energy $E$, where $U < E$, are its stationary curves up to the parameter. So $\mathsf{n} = \sqrt{2m(E - U)}$. A constant multiple of $\mathsf{n}$ has the same rays.
3. Let $A = \sqrt{s + b\rho}$, $B = \sqrt{s - b\rho}$, let $e$ be the unit vector of the $y$-axis and $n = (q - q_0)/\rho$. Then $\partial s/\partial q = -be$ and $\partial\rho/\partial q = n$, so
$$ \frac{\partial W}{\partial q} = \tfrac12A(n - e) + \tfrac12B(n + e) . $$
Now $(n - e) \cdot (n + e) = 0$, $\lvert n - e \rvert^2 = 2 - 2n \cdot e$ and $\lvert n + e \rvert^2 = 2 + 2n \cdot e$. So
$$ \Bigl\lvert \frac{\partial W}{\partial q} \Bigr\rvert^2 = \tfrac12(A^2 + B^2) - \tfrac12(A^2 - B^2)\,n \cdot e = s - b\rho\,n \cdot e = s - b(y - y_0) = 2(E - by) . $$
The formula for $W$ does not change when $q$ and $q_0$ are exchanged. So the second equation holds too.
:::

::: solution exr:hjac-ellipsoid
1. Let $\phi(\mu) = \sum x_i^2/(a_i - \mu) - 1$. It is increasing on each interval between the poles, and it goes from $-\infty$ to $+\infty$ on $(a_3, a_2)$ and on $(a_2, a_1)$. So each of these has exactly one root. On $(-\infty, a_3)$ it increases from $-1$ to $+\infty$, and its root is $0$, as the point is on the ellipsoid. The numerator has degree $3$, so there are no other roots, and
$$ 1 - \sum_i\frac{x_i^2}{a_i - \mu} = \frac{\mu(\mu - \mu_1)(\mu - \mu_2)}{\prod_i(\mu - a_i)} , \qquad x_i^2 = \frac{a_i(a_i - \mu_1)(a_i - \mu_2)}{\prod_{j \ne i}(a_i - a_j)} . $$
The second formula compares the residues at $\mu = a_i$.
2. The logarithm of the formula for $x_i^2$ gives $\partial x_i/\partial\mu_k = -\frac12x_i/(a_i - \mu_k)$. So
$$ \begin{gathered} \frac{\partial x}{\partial\mu_1} \cdot \frac{\partial x}{\partial\mu_2} = \frac14\sum_i\frac{x_i^2}{(a_i - \mu_1)(a_i - \mu_2)} = \frac{\phi(\mu_1) - \phi(\mu_2)}{4(\mu_1 - \mu_2)} = 0 , \\ \Bigl\lvert \frac{\partial x}{\partial\mu_k} \Bigr\rvert^2 = \tfrac14\sum_i\frac{x_i^2}{(a_i - \mu_k)^2} = \tfrac14\phi'(\mu_k) . \end{gathered} $$
Differentiate the first formula of part 1 at its zeros: $\phi'(\mu_1) = -\mu_1(\mu_1 - \mu_2)/\prod_i(\mu_1 - a_i) = -\mu_1(\mu_2 - \mu_1)/\prod_i(a_i - \mu_1)$. So $\lvert\partial x/\partial\mu_1\rvert^2 = (\mu_2 - \mu_1)/A(\mu_1)$. In the same way $\lvert\partial x/\partial\mu_2\rvert^2 = -(\mu_2 - \mu_1)/A(\mu_2)$. Both are positive, since $A(\mu_1) > 0 > A(\mu_2)$. The coordinates are orthogonal, so $H$ is half the sum of the $p_k^2$ divided by these squares, which is the given formula.
3. This is case 2 of @prop:hjac-separation with $B_1 = -\mu_1$ and $B_2 = \mu_2$. Both parts give the same equation $\frac12A(\mu)p^2 + E\mu = \beta$, for $(\mu_1, p_1)$ and for $(\mu_2, p_2)$. So
$$ S = \sum_{k = 1}^2\int\sqrt{\frac{2(\beta - E\mu_k)}{A(\mu_k)}}\,d\mu_k = \sum_{k = 1}^2\int\sqrt{\frac{\mu_k(E\mu_k - \beta)}{2\prod_i(a_i - \mu_k)}}\,d\mu_k , $$
with a sign for each root. The geodesics are $\partial S/\partial\beta = \text{const}$, and $\partial S/\partial E = t + \text{const}$ gives the time. The integrals contain the square root of a polynomial of degree $5$ in $\mu$.
:::
