---
title: Shortest for a short time
---

Normal coordinates keep the length of each ray from $p$. They change the lengths in the other directions, but they keep the right angle between a ray and those directions. This is the lemma of Gauss, and it decides which curves are shortest.

::: theorem thm:rgeo-gauss-lemma (Lemma of Gauss)
Let $v \in \mathcal{E}_p$ and $w \in T_pM$, and let $A = d(\exp_p)_v \colon T_pM \to T_{\exp_p v}M$. Then
$$ \langle A v, A w \rangle = \langle v, w \rangle . $$ {#eq:rgeo-gauss}
:::

::: proof
The set $\mathcal{E}_p$ is open and star-shaped, so $f(s, t) = \exp_p(t(v + sw))$ is defined for $0 \le t \le 1$ and small $|s|$. For fixed $s$ it is a geodesic with the velocity $v + sw$ at $t = 0$. At $(s, t) = (0, 1)$ we have $\partial_t f = Av$ and $\partial_s f = Aw$. Let $h(t) = \langle \partial_t f, \partial_s f \rangle$ at $s = 0$. The connection is metric, $D_t \partial_t f = 0$, and $D_t \partial_s f = D_s \partial_t f$ by @eq:lcc-symmetry. So
$$ h'(t) = \langle \partial_t f, D_s \partial_t f \rangle = \tfrac12 \, \partial_s |\partial_t f|^2 = \tfrac12 \, \partial_s |v + sw|^2 \big|_{s = 0} = \langle v, w \rangle . $$
Here we used that the speed of a geodesic is constant. Since $f(s, 0) = p$, we have $h(0) = 0$. Therefore $\langle Av, Aw \rangle = h(1) = \langle v, w \rangle$.
:::

Let $U = \exp_p(B_\rho(0))$ be a normal ball. On $U$ define $r(\exp_p v) = |v|$, and on $U \setminus \{p\}$ let $\partial_r$ be the velocity field of the geodesics of unit speed from $p$. At $\exp_p v$ it is $A(v/|v|)$. For a tangent vector $u = Aw$ at this point, $dr(u) = \langle v, w \rangle / |v| = \langle \partial_r, u \rangle$. So
$$ \operatorname{grad} r = \partial_r , \qquad |\partial_r| = 1 . $$ {#eq:rgeo-grad-r}
The geodesics from $p$ cross the geodesic spheres $r = \text{const}$ at right angles, as in @fig:rgeo-gauss.

::: figure fig:rgeo-gauss {fig=g8-rgeo-gauss width=1.0}
Geodesic circles and radial geodesics. (a) Around a point of the ellipsoid with the half axes $2$, $1.5$ and $1$, with the radii $0.3, 0.6, \dots, 1.5$. (b) Around $p = (0, 1)$ in the half-plane, with the radii $0.4, 0.8, 1.2$. They are Euclidean circles with other centres. In both pictures the two families meet at right angles.
:::

::: theorem thm:rgeo-locally-shortest (Radial geodesics are shortest)
Let $U = \exp_p(B_\rho(0))$ be a normal ball and $q = \exp_p v$ with $|v| < \rho$.

1. Each piecewise smooth curve from $p$ to $q$ in $M$ has a length of at least $|v|$. It is equal only for the curves $\exp_p(\tau v)$, where $\tau$ goes from $0$ to $1$ and never decreases. So $d(p, q) = |v|$.
2. $U$ is the set of all $q' \in M$ with $d(p, q') < \rho$.
:::

::: proof
For $v = 0$ part 1 is clear. Let $v \ne 0$ and $R = |v|$, and let $c \colon [0, 1] \to M$ be a curve from $p$ to $q$. Let $b$ be the first time at which $c$ is outside $\exp_p(B_R(0))$. Then $c(b)$ lies in the compact set $\exp_p(\overline{B_R(0)}) \subset U$ and not in $\exp_p(B_R(0))$, so $r(c(b)) = R$. Let $a < b$ be the last time before $b$ with $c(a) = p$. On $(a, b)$ the curve lies in $U \setminus \{p\}$, and
$$ L(c) \ge \int_a^b |c'| \, dt \ge \int_a^b \langle c', \partial_r \rangle \, dt = \int_a^b (r \circ c)' \, dt = R . $$ {#eq:rgeo-shortest}

Suppose that $L(c) = R$. Then $c$ is constant on $[0, a]$ and on $[b, 1]$, so $c(b) = q$. Also $|c'| = \langle c', \partial_r \rangle$ on $(a, b)$, so $c' = \lambda \partial_r$ with $\lambda = |c'| \ge 0$. Write $c = \exp_p(\tilde{c})$. Then $\tilde{c}' = \lambda \tilde{c}/|\tilde{c}|$, so the direction $\tilde{c}/|\tilde{c}|$ is constant. At the time $b$ it is $v/|v|$. So $\tilde{c} = \tau v$ with $\tau = |\tilde{c}|/R$, and $\tau' = \lambda/R \ge 0$.

For 2, the points of $U$ have a distance less than $\rho$ by part 1. Let $q' \notin U$. A curve from $p$ to $q'$ leaves $\exp_p(B_R(0))$ for each $R < \rho$. The first part of the proof gives $L(c) \ge R$ for all these $R$, and so $d(p, q') \ge \rho$.
:::

From now on $B_\rho(p)$ is the ball of the distance $d$. Part 2 says that it is the normal ball when that exists.

::: corollary cor:rgeo-shortest-is-geodesic (Geodesics and shortest curves)
1. Let $\gamma \colon I \to M$ be a geodesic and $t_0 \in I$. For $t_1 < t_2$ close enough to $t_0$, $\gamma$ is a shortest curve from $\gamma(t_1)$ to $\gamma(t_2)$.
2. A piecewise smooth curve of constant speed that is a shortest curve between its ends is a geodesic. In particular it is smooth.
:::

::: proof
Take $W$ and $\varepsilon$ from @lem:rgeo-uniformly-normal for the point $\gamma(t_0)$. For 1, let $t_1 < t_2$ be so close to $t_0$ that $q = \gamma(t_1) \in W$ and $(t_2 - t_1)|\gamma'| < \varepsilon$. Then $\gamma(t_2) = \exp_q((t_2 - t_1)\gamma'(t_1))$ lies in the normal ball of radius $\varepsilon$ around $q$, and @thm:rgeo-locally-shortest applies.

For 2, let $c$ be the curve and take $W$ for the point $c(t_0)$. For $t_1 \le t_0 \le t_2$ close to $t_0$ both $c(t_1)$ and $c(t_2)$ lie in $W$. The part of $c$ between them is shortest, since otherwise a shorter part would give a shorter curve in total. The point $c(t_2)$ lies in a normal ball around $c(t_1)$, so by the theorem this part is $\exp(\tau v)$ with $\tau$ not decreasing. The speed is constant, so $\tau$ is linear, and $c$ is a geodesic near $t_0$. If $t_0$ is an end of the interval, take $t_1 = t_0$ or $t_2 = t_0$.
:::

The corollary does not say that a shortest curve exists. In $\mathbb{R}^2 \setminus \{0\}$ no shortest curve goes from $(-1, 0)$ to $(1, 0)$. Chapter 6 gives a condition for the existence. It does say that each point $q$ of a normal ball around $p$ has a shortest curve from $p$.

## The injectivity radius

::: definition def:rgeo-injectivity-radius (Injectivity radius)
The **injectivity radius** $\operatorname{inj}(p) \in (0, \infty]$ at $p$ is the supremum of all $\rho > 0$ for which $\exp_p$ is defined on $B_\rho(0)$ and maps it diffeomorphically onto its image. The injectivity radius of $M$ is $\operatorname{inj}(M) = \inf_{p} \operatorname{inj}(p)$.
:::

If $d(p, q) < \operatorname{inj}(p)$, then there is exactly one shortest geodesic from $p$ to $q$, up to its parameter.

::: proposition prop:rgeo-injectivity-compact (Compact manifolds)
If $M$ is compact, then $\operatorname{inj}(M) > 0$.
:::

::: proof
For each $p \in M$ take $W_p$ and $\varepsilon_p$ from @lem:rgeo-uniformly-normal. Then $\operatorname{inj}(q) \ge \varepsilon_p$ for all $q \in W_p$. Finitely many of the sets $W_p$ cover $M$, and $\operatorname{inj}(M)$ is at least the smallest of their $\varepsilon_p$.
:::

::: example ex:rgeo-injectivity (Four injectivity radii)
*The unit sphere* has $\operatorname{inj} = \pi$. By @eq:rgeo-exp-sphere, the point $q = \exp_p v \ne \pm p$ with $|v| < \pi$ gives back $|v| = \arccos \langle p, q \rangle$ and the direction $v/|v|$, which is the unit vector along $q - \langle p, q \rangle p$. So $\exp_p$ is injective for $|v| < \pi$, and its derivative has the factors $1$ along the ray and $\sin|v|/|v| > 0$ across it. All $v$ with $|v| = \pi$ go to $-p$.

*Projective space* $\mathbb{RP}^n$ has $\operatorname{inj} = \frac{\pi}{2}$. Suppose that $|v|, |w| < \frac{\pi}{2}$ give the same point. Then $\exp_p v = \pm \exp_p w$ on $S^n$. The products with $p$ are $\cos|v| > 0$ and $\pm\cos|w|$, so the sign is $+$ and $v = w$. But $v$ and $-v$ with $|v| = \frac{\pi}{2}$ give antipodal points of $S^n$, which are one point of $\mathbb{RP}^n$.

*The square torus* $\mathbb{R}^2/\mathbb{Z}^2$ has $\operatorname{inj} = \frac12$. For $|v|, |w| < \frac12$ the difference has $|v - w| < 1$, so it is in $\mathbb{Z}^2$ only if $v = w$. The vectors $(\pm\frac12, 0)$ give one point.

*Complex projective space* $\mathbb{CP}^n$ has $\operatorname{inj} = \frac{\pi}{2}$. We show this in @ex:rgeo-cpn.
:::

::: pitfall pit:rgeo-injectivity-zero (The infimum can be zero)
Each $\operatorname{inj}(p)$ is positive, but $\operatorname{inj}(M)$ can be $0$ if $M$ is not compact. In the open unit disc of $\mathbb{R}^2$, $\exp_p$ is defined on $B_\rho(0)$ only for $\rho \le 1 - |p|$. So $\operatorname{inj}(p) = 1 - |p|$. It can also happen when all geodesics run for all times, as on a surface of revolution with circles of length $2\pi e^{-r}$ (@exr:rgeo-cylinder).
:::

::: check chk:rgeo-gauss
1. In $\mathbb{R}^n$ the lemma of Gauss is trivial. Why?
2. For $p \in S^2$ and $|v| = 1$, $w \perp v$, compute $|Aw|^2$ in the lemma of Gauss. Is $A$ an isometry?
3. Find the injectivity radius of $\mathbb{R}^2/(\mathbb{Z} \oplus 3\mathbb{Z})$.
:::
