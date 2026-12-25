---
title: Solutions
---

## Check yourself

::: answer chk:hori-opening
1. The pairs $p, q$ whose segment contains $0$, so $q = -sp$ with $s > 0$. For all other pairs the segment lies in $M$.
2. There is no shortest curve, and $d(p, q) = 2|p|$, by the same argument.
3. No. If the segment from $p$ to $q$ meets the open disc $|x| < 1$, the distance is the length of a curve in $\{|x| \ge 1\}$ that contains an arc of the circle. No curve in $M$ has this length. If the segment only touches the circle, the segment itself is missing a point, and there is no shortest curve either.
:::

::: answer chk:hori-complete
1. With the metric of the plane it is not complete, since the rays from $0$ stop at the time $1$. With the metric of $\mathbb{H}^2$ it is complete, since $\mathbb{H}^2$ is.
2. Only for $a = 1$, the punctured plane. For $a \ne 1$ the angle of the transport around the circles is $2\pi a$. For $a \notin \mathbb{Z}$ it is not the identity, but in an open subset of the plane it is. For $a = 2, 3, \dots$ the map $(r, \theta) \mapsto (r, a\theta)$ in polar coordinates is a local isometry into the plane, and by @thm:rgeo-isometry-rigidity each other one differs from it by a motion. It is not injective.
3. No, if $\dim M \ge 1$. If the rest was complete, it would be isometric to a proper open subset of the component of $M$ that contained the point. This contradicts @prop:hori-extension.
:::

::: answer chk:hori-theorem
1. In the definition of $A$, which is a part of $[\delta, r]$, and in the step from $s$ to $s + \delta' < r$.
2. All $t$ with $0 \le t < 1$: the distance from $(-1 + t, 0)$ to $q$ is $2 - t$. At $t = 1$ the geodesic stops.
3. No. The theorem is about connected manifolds. For points in different components there is no curve and no distance.
:::

::: answer chk:hori-consequences
1. Yes: the maps $x \mapsto \lambda A x$ with $\lambda > 0$ and $A \in O(n)$ are isometries, and they are transitive. So it is complete by @prop:hori-homogeneous. (It is isometric to $\mathbb{R} \times S^{n-1}$ by $x \mapsto (\log|x|, x/|x|)$.)
2. All, since each metric on a compact manifold is complete.
3. $\rho(x, y) = y$, and for example $f = 2/y$.
:::

::: answer chk:hori-length-spaces
1. Yes. A segment from $x$ to $y$ has the length $|x_1 - y_1| + |x_2 - y_2|$. The shortest curves are not unique: a path along the two sides of a rectangle has the same length as its diagonal.
2. No. A continuous curve in $\mathbb{Q}$ is constant, so there are no curves between different points.
3. In the proof that the ball of radius $R$ is compact. A closed subset of a complete space is complete, and only a complete space with finite covers is compact.
:::

::: answer chk:hori-coverings
1. At that place we only know that the geodesics of $N$ from the one point $F(x)$ run for all times.
2. Yes. For example let $M$ be the disjoint union of two circles of the lengths $1$ and $2$, and $N$ the circle of length $1$. On each component $F$ is a covering, with one and with two sheets.
3. No: the inclusion of the open disc in the plane is a local isometry.
:::

::: answer chk:hori-closed
1. Yes. It is a closed surface in $\mathbb{R}^3$, so it is complete, and it is not compact. By @prop:hori-ray there is a ray from each point.
2. The loops do not stay in one compact set, so Ascoli's theorem gives no limit. There is also no $\delta > 0$ that works for all points.
3. Nothing. The class is trivial, and the shortest loops in it are constant.
:::

::: answer chk:hori-myers-steenrod
1. The map $\varphi$ is an isometry of the Riemannian manifold $\mathbb{R}^n$. So $\varphi(x) = Ax + b$ with $A \in O(n)$.
2. Suppose that $y \notin \varphi(M)$. The set $\varphi(M)$ is compact, so $y$ has a distance $\eta > 0$ from it. Let $y_0 = y$ and $y_{k+1} = \varphi(y_k)$. For $k > j$ we have $d(y_j, y_k) = d(y_0, y_{k-j}) \ge \eta$. So $(y_k)$ has no subsequence with a limit, which contradicts that $M$ is compact.
3. The maps $\iota \circ \varphi_k$ do not have to be bounded. The translations by $k e_1$ have no subsequence with a limit.
:::

::: answer chk:hori-computing
1. It moves the points along the closed geodesic. The loop as a set does not change.
2. The points stay in the closed cap above this parallel, since the cap contains the shortest geodesic between two of its close points. By @prop:hori-shorten the limits are closed geodesics or constant. The cap contains no great circle, so the limits are constant, and the lengths go to $0$.
3. The lower bound is $\sqrt5 = 2.236$, since $g \ge dx^2 + dy^2$. The loop that runs once along $y = 0$ and twice along $x = 0$ is in the class and has the length $3$, since $h = 0$ on these lines.
:::

## Exercises

::: solution exr:hori-ball
$B$ is not complete. (b) The set $B$ is closed in $B$ and bounded, but it is not compact. (c) The points $(1 - \frac1k) e_1$ form a Cauchy sequence without a limit in $B$. (d) The geodesic $t \mapsto te_1$ stops at the time $1$.
:::

::: solution exr:hori-closed-subset
$N$ is a connected manifold of dimension $1$, with the parameter $x > 0$. For a connected manifold of dimension $1$ that is not compact, the geodesics of unit speed are the curves with the arc length as parameter. So $N$ is complete exactly if its length is infinite in both directions. For $x \to \infty$ the length is at least the difference of the values of $x$. For $x \to 0$ the function $\sin(1/x)$ takes the values $1$ and $-1$ in turn infinitely many times, and between two such points the length is at least $2$. So $N$ is complete, and isometric to $\mathbb{R}$. The points $(\frac{1}{k\pi}, 0)$ of $N$ converge to $(0, 0) \notin N$, so $N$ is not closed.
:::

::: solution exr:hori-lattice
As in @ex:hori-torus-classes the shortest loop in the class of $w \in \Lambda$ has the length $|w|$. The lengths are $1$, $\frac{\sqrt5}{2} = 1.118$ and, for the sum $(\frac32, 1)$, $\frac{\sqrt{13}}{2} = 1.803$. The vectors of $\Lambda$ are $(m + \frac{k}{2}, k)$ with $m, k \in \mathbb{Z}$. For $k = 0$ and $m \ne 0$ the length is at least $1$. For $k \ne 0$ it is more than $1$, since $|k| \ge 1$ and $m + \frac{k}{2} \ne 0$ for $|k| = 1$. So the least length is $1$.
:::

::: solution exr:hori-two-planes
Let $h$ be the metric of $\mathbb{H}^2$ on the disc model, which is diffeomorphic to $\mathbb{R}^2$. For $r > 0$ the metric $r^2 h$ has the same geodesics as $h$ up to a constant change of the parameter, so it is complete. Its curvature is $-\frac{1}{r^2}$. An isometry keeps $K$, so no two of these metrics are isometric, and none is isometric to the flat metric.
:::

::: solution exr:hori-bounded-distance
If $M$ is compact, the continuous function $d$ on $M \times M$ is bounded. If $d$ is bounded and $M$ is complete, then $M$ is a closed and bounded subset of $M$. By @thm:hori-hopf-rinow (b) it is compact.
:::

::: solution exr:hori-divergent
Let $M$ be complete. Suppose that $c \colon [0, \infty) \to M$ has the finite length $\ell$. Then $d(c(0), c(t)) \le \ell$ for all $t$. So $c$ stays in $\bar{B}_\ell(c(0))$, which is compact, and does not leave each compact set.

Let $M$ not be complete. There is a geodesic $\gamma$ of unit speed whose largest interval has a right end $b < \infty$, and we may assume that $0$ is in the interval. We claim that $\gamma$ on $[0, b)$ leaves each compact set. If not, there are a compact $K$ and times $t_k \to b$ with $\gamma(t_k) \in K$. After passing to a subsequence, $\gamma(t_k) \to x \in K$. As in the step from (c) to (d) in the proof of @thm:hori-hopf-rinow, @lem:rgeo-uniformly-normal at $x$ shows that $\gamma$ is defined after $b$, a contradiction. So $c(t) = \gamma(\frac{bt}{1 + t})$, $t \ge 0$, is a smooth curve that leaves each compact set, and it has the length $b$.
:::

::: solution exr:hori-product
By @exr:rgeo-product the geodesics of $M \times N$ are the pairs $(\gamma, \sigma)$ of geodesics of $M$ and $N$. If both factors are complete, each pair runs for all times. Let the product be complete, let $\gamma$ be a geodesic of $M$, and let $\sigma$ be constant. The geodesic $(\gamma, \sigma)$ extends to $\mathbb{R}$, and its first component extends $\gamma$. So $M$ is complete, and $N$ in the same way.
:::

::: solution exr:hori-larger
Each component of $M$ is complete for $g'$, so let $M$ be connected. Each curve is at least as long for $g$ as for $g'$, so $d \ge d'$. A Cauchy sequence for $d$ is one for $d'$. So it converges to a point in the topology of $M$. The distance $d$ gives the same topology, so the sequence converges for $d$. By @thm:hori-hopf-rinow $g$ is complete.
:::

::: solution exr:hori-killing
Let $c$ be an integral curve. The local flow $\varphi_s$ of $X$ consists of isometries, and $d\varphi_s$ maps $X_{c(t)}$ to $X_{c(t + s)}$. So $|X|$ is constant along $c$, with the value $a$. Suppose that the largest interval of $c$ has a right end $b < \infty$. For $0 \le t < b$ the length of $c$ on $[0, t]$ is $at \le ab$. So $c$ on $[0, b)$ stays in the closed ball of radius $ab$ around $c(0)$ in its component. This ball is compact by @thm:hori-hopf-rinow. But by @prop:vff-escape $c$ leaves each compact set, a contradiction. For the left end use $-X$.
:::

::: solution exr:hori-isotropic
*Complete.* Let $\gamma$ be a geodesic of unit speed on its largest interval $(a, b)$, and suppose that $b < \infty$. Choose $t_0 \in (a, b)$ with $b - t_0 < t_0 - a$. Since $M$ is isotropic, there is an isometry $\varphi$ with $\varphi(\gamma(t_0)) = \gamma(t_0)$ and $d\varphi(\gamma'(t_0)) = -\gamma'(t_0)$. The curve $t \mapsto \varphi(\gamma(2t_0 - t))$ is a geodesic. At $t_0$ it has the point and the velocity of $\gamma$, so it agrees with $\gamma$. It is defined for $t < 2t_0 - a$, and $2t_0 - a > b$. This is a contradiction. For the left end reverse $\gamma$.

*Homogeneous.* Let $p \ne q$. By @thm:hori-hopf-rinow there is a geodesic $\gamma \colon [0, r] \to M$ of unit speed from $p$ to $q$. The isometry $\varphi$ that fixes $\gamma(\frac{r}{2})$ and reverses $\gamma$ there satisfies $\varphi(\gamma(t)) = \gamma(r - t)$. So $\varphi(p) = q$.
:::

::: solution exr:hori-no-conjugate
Since $M$ is complete, $\exp_p$ is defined on $T_pM$. By @thm:jac-conjugate-critical its derivative is invertible at each $v \ne 0$, since $\exp_p v$ is not conjugate to $p$ along $t \mapsto \exp_p(tv)$. At $0$ it is the identity. So $h = \exp_p^* g$ is a Riemannian metric on $T_pM$, and $\exp_p$ is a local isometry from $(T_pM, h)$ to $M$. The curves $t \mapsto tv$ are mapped to geodesics, so they are geodesics of $h$. They run for all times, and they are all geodesics of $h$ through $0$. By @thm:hori-hopf-rinow, (a) implies (d), $(T_pM, h)$ is complete.

By @thm:hori-covering $\exp_p \colon T_pM \to M$ is a covering map. $M$ is simply connected and $T_pM$ is connected, so it is a homeomorphism (@cor:covr-simply-connected-lift). A bijective local diffeomorphism is a diffeomorphism.

Let $|v| = 1$, $t > 0$ and $q = \exp_p(tv)$. There is a shortest geodesic from $p$ to $q$, so $q = \exp_p w$ with $|w| = d(p, q)$. Since $\exp_p$ is injective, $w = tv$ and $d(p, q) = t$. For $0 \le s \le t$ the triangle inequality gives $d(\gamma(s), \gamma(t)) \ge t - s$ for $\gamma(t) = \exp_p(tv)$, and the length of $\gamma$ gives the opposite inequality. So $\gamma$ is a ray.
:::

::: solution exr:hori-line
$K$ is not empty, since $M$ is connected and $M \setminus K$ is not. Choose $p_k \in U$ and $q_k \in V$ whose distances from $K$ go to $\infty$. A shortest geodesic from $p_k$ to $q_k$ meets $K$, since $U$ and $V$ are different components of $M \setminus K$. Let $\gamma_k \colon [-a_k, b_k] \to M$ be this geodesic with unit speed and $\gamma_k(0) \in K$. Then $a_k \ge d(p_k, K) \to \infty$, and $b_k \to \infty$ in the same way.

The unit vectors at the points of $K$ form a compact set. So after passing to a subsequence $\gamma_k'(0) \to v$, a unit vector at a point of $K$. Let $\gamma(t) = \gamma_v(t)$ for $t \in \mathbb{R}$. By @thm:rgeo-geodesic-flow the point $\gamma_w(t)$ is a continuous function of $w$ and $t$, so $\gamma_k(t) \to \gamma(t)$ for each $t$. For $s, t \in \mathbb{R}$ and large $k$ we have $d(\gamma_k(s), \gamma_k(t)) = |s - t|$. In the limit $d(\gamma(s), \gamma(t)) = |s - t|$, so $\gamma$ is a line.
:::

::: solution exr:hori-deck
*A class.* A curve from $z$ to $\tau(z)$ in $\tilde{M}$ gives a loop in $M$. All these loops, for all $z$, are in one class $\mathcal{C}$. In fact let $c_0$ go from $z$ to $\tau(z)$ and $c_1$ from $w$ to $\tau(w)$, and let $\alpha$ be a curve from $z$ to $w$. Since $\tilde{M}$ is simply connected, the square with the sides $c_0$, $c_1$, $\alpha$ and $\tau \circ \alpha$ can be filled by a map $H(s, t)$. As $\pi \circ \tau = \pi$, the maps $\pi \circ H(s, \cdot)$ are loops.

Conversely let $H$ be a homotopy of loops in $M$ that starts with the loop $\pi \circ c_0$, and lift it to $\tilde{H}$ with $\tilde{H}(0, \cdot) = c_0$. The curves $s \mapsto \tilde{H}(s, 1)$ and $s \mapsto \tau(\tilde{H}(s, 0))$ are lifts of one curve with the same start, so they are equal. Hence each loop of $\mathcal{C}$ has a lift from some $z$ to $\tau(z)$. If $\mathcal{C}$ was trivial, a constant loop would have such a lift, and $\tau$ would fix a point. But then $\tau = 1$.

1. By @thm:hori-closed-geodesic $\mathcal{C}$ contains a loop of least length $\ell > 0$. It has a lift from some $z_0$ to $\tau(z_0)$, so $d(z_0, \tau(z_0)) \le \ell$. For each $z$ the distance $d(z, \tau(z))$ is the infimum of the lengths of curves whose loops are in $\mathcal{C}$, so it is at least $\ell$.
2. The loop $\pi \circ \gamma$ on $[0, \ell]$ is in $\mathcal{C}$ and has the length $\ell$. So by the theorem it is a closed geodesic: $\pi(\gamma(t + \ell)) = \pi(\gamma(t))$ for all $t$. The curves $t \mapsto \gamma(t + \ell)$ and $t \mapsto \tau(\gamma(t))$ are lifts of one curve, and at $t = 0$ both have the value $\tau(z)$. So they are equal.
:::

::: solution exr:hori-unit-balls
No. Let $(x_k)$ be a Cauchy sequence. There is an $m$ with $d(x_m, x_k) \le 1$ for all $k \ge m$. These points lie in the compact set $\bar{B}_1(x_m)$, so a subsequence converges, and then the whole sequence converges. By @thm:hori-hopf-rinow $M$ is complete.
:::

::: solution exr:hori-every-metric
(i) implies (ii) and (iii): a compact manifold is complete for each metric, and the continuous function $d$ on $M \times M$ is bounded.

(ii) implies (i). Each manifold has a metric, so by @thm:hori-nomizu-ozeki, part 2, $M$ has a metric with a bounded distance. By (ii) it is complete. By @exr:hori-bounded-distance $M$ is compact.

(iii) implies (i). By part 1 of the same theorem $M$ has a complete metric. By (iii) its distance is bounded, so $M$ is compact.
:::

::: solution exr:hori-ambrose
1. The projection $\mathbb{R}^2 \to \mathbb{R}^2/\mathbb{Z}^2$ is a local isometry, and so is its restriction to an open set. Each point of the torus is the image of some $x$ with $|x_1|, |x_2| \le \frac12$, and $|x| \le \frac{1}{\sqrt2} < 1$. So $F$ is onto. The only point of $\mathbb{Z}^2$ in $D$ is $0$, so one point lies over the image of $(0, 0)$. Over the image of $(\frac12, \frac12)$ lie the four points $(\pm\frac12, \pm\frac12)$, and all other points of this class have a norm larger than $1$. For a covering map over a connected space all fibres have the same number of points. So $F$ is not a covering map.
2. The derivative $dF_x$ is injective, and $\dim M = \dim N$, so $F$ is a local diffeomorphism. Let $g$ and $h$ be the metrics of $M$ and $N$, and $g' = F^* h$. This is a Riemannian metric on $M$ with $g'(v, v) = |dF v|^2 \ge g(v, v)$. By @exr:hori-larger $g'$ is complete. The map $F \colon (M, g') \to N$ is a local isometry, so @thm:hori-covering gives both claims.
:::

::: solution exr:hori-bump
1. The lengths are $1$, $1$ and $1.4679$. The first two loops are the lines $y = 0$ and $x = 0$. The third one goes around the bump, for example through the point $(-0.21, 0.21)$.
2. The maps $(x, y) \mapsto (\pm x, \pm y)$ do not change $h$, so they are isometries of the torus. They map the class $(1, 1)$ to the classes $(\pm 1, \pm 1)$. So these four classes have the same shortest length.
3. Go from $(0, 0)$ along $y = 0$ to $(1, 0)$, and then along $x = 1$ to $(1, 1)$. This loop is in the class $(1, 1)$. On both lines the height is $0$, so the length is $2$.
:::

::: solution exr:hori-lean
The hypothesis `h` says that $X$ is a proper space in the sense of Mathlib. The rest is in the library: a proper space is complete, and its closed bounded sets are compact.

```lean
example {X : Type*} [MetricSpace X]
    (h : ∀ (x : X) (r : ℝ), IsCompact (Metric.closedBall x r)) :
    (∀ s : Set X, IsClosed s → Bornology.IsBounded s → IsCompact s) ∧ CompleteSpace X := by
  haveI : ProperSpace X := ⟨h⟩
  exact ⟨fun _ hc hb => Metric.isCompact_of_isClosed_isBounded hc hb, inferInstance⟩
```
:::
