---
title: Solutions
---

## Check yourself

::: answer chk:top-open-sets
1. The set is the open disc with the segment $x = 0$ removed. It is open: it is the intersection of the open disc with the open set $\{x \ne 0\}$. It is not closed, since the points $(1/k, 0)$ lie in it and their limit $(0, 0)$ does not.
2. The interior is empty, since each ball around a point of the segment contains points with $y \ne 0$. The closure is $[0, 1] \times \{0\}$, and the boundary is $[0, 1] \times \{0\}$ too.
:::

::: answer chk:top-sequences
1. The coordinates tend to $1/2$ and $1$, so the limit is $(1/2, 1)$ by @prop:coordinatewise-convergence.
2. The points $(1 - 1/k, 0)$ lie in the disc and tend to $(1, 0)$, which does not. By @prop:top-closed-sequences the disc is not closed.
:::

::: answer chk:top-compact
The square is closed and bounded, so it is compact. The line is not bounded. The filled ellipse $x^2 + 4y^2 \le 4$ is closed and lies in $\overline{B}(\mathbf{0}, 2)$, so it is compact. The set $\{1/k\}$ is bounded but not closed, since its limit point 0 is missing, so it is not compact.
:::

::: answer chk:top-continuity
1. On the set $\{(x, y) : x \ne y\}$, as a quotient of polynomials.
2. No. On the $x$-axis the value is 1, and on the $y$-axis it is $-1$.
:::

::: answer chk:top-extreme
1. On $[0, 1]^2$ the largest value is $f(1, 1) = 2$. On the open square $f < 2$, but $f$ takes values as close to 2 as we like, so there is no largest value.
2. Yes: $|\sin(x + y) - \sin(u + v)| \le |x - u| + |y - v| \le \sqrt 2 \, \lVert (x, y) - (u, v) \rVert$, so $\delta = \varepsilon / \sqrt 2$ works.
:::

::: answer chk:top-connected
1. It is convex: if $y_1 > x_1^2$ and $y_2 > x_2^2$, then by the convexity of $t \mapsto t^2$ the point $(1 - s)(x_1, y_1) + s(x_2, y_2)$ satisfies $(1 - s)y_1 + s y_2 > (1 - s)x_1^2 + s x_2^2 \ge \big((1 - s)x_1 + s x_2\big)^2$. So it is path-connected.
2. No. The function $x^2 - y^2$ is continuous, takes the values $1$ at $(1, 0)$ and $-1$ at $(0, 1)$, but never 0 on the set.
:::

## Exercises

::: solution exr:top-open-closed-practice
1. Neither. The point $(1, 0)$ lies in the set, but each ball around it contains points with $y < 0$. The points $(1/k, 1)$ lie in the set and tend to $(0, 1)$, which does not. Not compact, since it is not bounded.
2. Closed, as the level set $\{x^2 + y^2 = 1\}$ of a continuous function, and not open. It is bounded, so it is compact.
3. Closed and not open. Each point $\mathbf{p}$ outside $\mathbb{Z}^2$ has a positive distance $r$ to the nearest point of $\mathbb{Z}^2$, and $B(\mathbf{p}, r)$ misses $\mathbb{Z}^2$. Not compact, since it is not bounded.
4. Open, as $\{0 < x\} \cap \{x < 1\}$. Not closed and not compact.
5. Closed, as the intersection of the four closed sets $\{x + y + z \le 1\}$, $\{x \ge 0\}$, $\{y \ge 0\}$ and $\{z \ge 0\}$. Each coordinate lies in $[0, 1]$, so the set is bounded and compact. Not open.
:::

::: solution exr:top-interior-practice
1. The set is open, so it is its own interior. Its closure is the closed unit disc, and its boundary is the unit circle together with the origin.
2. The interior is the half plane $\{y > 0\}$, since each ball around the origin contains points with $y < 0$. The closure is $\{y \ge 0\}$, and the boundary is the $x$-axis.
3. The interior is empty. The closure is the set together with the origin, since $(1/k, 0) \to (0, 0)$ and each other point outside the set has a ball that misses it. The boundary is the closure.
:::

::: solution exr:top-sequence-practice
1. $(0, e)$, since $(1 + 1/k)^k \to e$ by N1.
2. $(0, 0, 1)$, since $|\sin k / k| \le 1/k$.
3. $\cos(\pi k) = (-1)^k$, so the first coordinate has no limit and the sequence has none. The even terms tend to $(1, 0)$ and the odd terms tend to $(-1, 0)$.
:::

::: solution exr:top-continuity-practice
1. On the set of the points with $x^2 + y^2 \ne 1$, the plane without the unit circle.
2. The function is continuous at $(1, 2)$, so the limit is $(2 - 2)/3 = 0$.
3. With $x = r\cos\theta$ and $y = r\sin\theta$, the quotient is $r \cos^3\theta$, whose absolute value is at most $r = \lVert (x, y) \rVert$. So $\delta = \varepsilon$ works.
:::

::: solution exr:top-connected-practice
1. Convex, so path-connected.
2. Not convex: the midpoint $(1/2, 1/2)$ of $(1, 0)$ and $(0, 1)$ is not in the set. Path-connected: each point is joined to the origin along its axis.
3. Neither. The function $f(x, y) = x$ takes the values $1$ and $-1$ on the hyperbola but not the value 0, since $xy = 1$ forces $x \ne 0$.
4. Not convex: the segment from $(-2, 0)$ to $(2, 0)$ passes through the origin. Path-connected: go along rays and along the circle of radius 2, as for the annulus in @sec:top-connected.
:::

::: solution exr:top-closure-ball
Let $\lVert \mathbf{x} - \mathbf{a} \rVert \le r$ and put $\mathbf{x}_t = \mathbf{a} + t(\mathbf{x} - \mathbf{a})$ for $0 \le t < 1$. Then $\lVert \mathbf{x}_t - \mathbf{a} \rVert = t \lVert \mathbf{x} - \mathbf{a} \rVert < r$, so $\mathbf{x}_t \in B(\mathbf{a}, r)$, and $\lVert \mathbf{x}_t - \mathbf{x} \rVert = (1 - t)\lVert \mathbf{x} - \mathbf{a} \rVert \to 0$ as $t \to 1$. So $\mathbf{x}$ is a limit of points of the ball and lies in its closure, by @prop:top-closed-sequences. Thus $\overline{B}(\mathbf{a}, r)$ lies in the closure. Conversely, $\overline{B}(\mathbf{a}, r)$ is closed and contains $B(\mathbf{a}, r)$, so it contains the closure by @prop:top-interior-closure. The open ball is open, so it is its own interior, and the boundary is $\overline{B}(\mathbf{a}, r) \setminus B(\mathbf{a}, r)$, the sphere.
:::

::: solution exr:top-unions-fail
1. $F_k = [1/k, 1]$. The union is $(0, 1]$, which is not closed.
2. $U_k = B(\mathbf{0}, 1/k)$. The intersection is $\{\mathbf{0}\}$, which is not open.
3. The union is the open ball $B(\mathbf{0}, 1)$: each point with $\lVert \mathbf{x} \rVert < 1$ has $\lVert \mathbf{x} \rVert \le 1 - 1/k$ for large $k$, and no point with $\lVert \mathbf{x} \rVert \ge 1$ is in the union. So it is open and not closed.
:::

::: solution exr:top-limits-two-var
1. No limit. On the line $y = mx$ the value is $m / (1 + m^2)$, which depends on $m$.
2. The limit is 0, since $x^2 \le x^2 + y^2$ gives $0 \le x^2 y^2 / (x^2 + y^2) \le y^2$.
3. No limit. On the axes the value is 0, and on the parabola $y = x^2$ it is $x^4 / (2x^4) = 1/2$.
4. The limit is 1. Put $t = x^2 + y^2$; then $t \to 0$ and $(\sin t)/t \to 1$ as $t \to 0$.
:::

::: solution exr:top-extension
With $r = \lVert (x, y) \rVert$ we have $|x|^3 \le r x^2$ and $|y|^3 \le r y^2$, so $|f(x, y)| \le r (x^2 + y^2) / r^2 = r$. So the limit at the origin is 0. With $f(0, 0) = 0$ the function is continuous at the origin, and it is continuous at the other points as a quotient of polynomials. The function of @ex:top-limit-along-lines has no limit at the origin, so no value at the origin makes it continuous there.
:::

::: solution exr:top-graph-closed
1. The function $h(x, y) = y - g(x)$ is continuous on $\mathbb{R}^2$ by @prop:top-continuity-rules, and the graph is $h^{-1}(\{0\})$, which is closed by @prop:top-preimages.
2. The region is $h^{-1}\big((0, \infty)\big)$, which is open.
3. Let $g(x) = 1/x$ for $x \ne 0$ and $g(0) = 0$. The graph is the hyperbola $xy = 1$ together with the origin, a union of two closed sets, so it is closed.
:::

::: solution exr:top-uniform-practice
1. By the reverse triangle inequality, $\big| \lVert \mathbf{x} \rVert - \lVert \mathbf{y} \rVert \big| \le \lVert \mathbf{x} - \mathbf{y} \rVert$, so $\delta = \varepsilon$ works.
2. Take $\mathbf{x}_k = (1/k, 0)$ and $\mathbf{y}_k = (1/(k + 1), 0)$ for $k \ge 2$. Their distance tends to 0, but $f(\mathbf{y}_k) - f(\mathbf{x}_k) = (k + 1)^2 - k^2 = 2k + 1 \ge 1$. So no $\delta$ works for $\varepsilon = 1$.
3. Yes. The annulus is closed and bounded, so it is compact, and $f$ is continuous on it. By @thm:uniform-continuity-rn it is uniformly continuous there.
:::

::: solution exr:top-compact-lean
Mathlib proves both statements for each proper metric space, and `EuclideanSpace ℝ (Fin 2)` is one:

```lean
example (a : EuclideanSpace ℝ (Fin 2)) (r : ℝ) :
    IsCompact (Metric.closedBall a r) :=
  isCompact_closedBall a r

example (K : Set (EuclideanSpace ℝ (Fin 2)))
    (hc : IsClosed K) (hb : Bornology.IsBounded K) : IsCompact K :=
  Metric.isCompact_of_isClosed_isBounded hc hb
```

A metric space is proper when each closed ball is compact, so the first statement is the definition, and the second follows because a bounded set lies in a closed ball. Mathlib proves that each finite-dimensional real normed space is proper, and the proof comes down to the compactness of closed bounded intervals, as in @thm:bolzano-weierstrass-rn. The two directions of @thm:heine-borel together are `Metric.isCompact_iff_isClosed_bounded`.
:::

::: hint exr:top-image-compact
1. Let $(\mathbf{y}_k)$ be a sequence in $\mathbf{f}(K)$ and choose $\mathbf{x}_k \in K$ with $\mathbf{f}(\mathbf{x}_k) = \mathbf{y}_k$. A subsequence of $(\mathbf{x}_k)$ converges in $K$; apply $\mathbf{f}$.
2. The set $f(K) \subseteq \mathbb{R}$ is compact, so it is bounded and closed. Its supremum is a limit of points of $f(K)$, so it lies in $f(K)$.
3. Project the hyperbola $xy = 1$ to the $x$-axis by $(x, y) \mapsto x$. The image is $\mathbb{R} \setminus \{0\}$.
:::

::: hint exr:top-distance-closed-set
1. For each $\mathbf{y} \in F$, $d_F(\mathbf{x}) \le \lVert \mathbf{x} - \mathbf{y} \rVert \le \lVert \mathbf{x} - \mathbf{z} \rVert + \lVert \mathbf{z} - \mathbf{y} \rVert$. Take the infimum over $\mathbf{y}$, then swap $\mathbf{x}$ and $\mathbf{z}$.
2. Fix $\mathbf{y}_0 \in F$. The infimum over $F$ is the infimum over the compact set $F \cap \overline{B}(\mathbf{x}, \lVert \mathbf{x} - \mathbf{y}_0 \rVert)$, and @thm:extreme-value-rn applies.
3. Use part 2.
4. The function $d_F$ is continuous and positive on $K$ by part 3, so it has a positive minimum $\delta$ on $K$. For two closed sets, take the $x$-axis and the hyperbola $xy = 1$.
:::

::: hint exr:top-open-connected
If $\mathbf{b} \in V$ and $B(\mathbf{b}, r) \subseteq U$, then each point of the ball is joined to $\mathbf{b}$ by a segment, and so to $\mathbf{a}$: join the two paths one after the other. So $V$ is open. If $\mathbf{b} \in U \setminus V$ and $B(\mathbf{b}, r) \subseteq U$, then no point of the ball is in $V$, by the same argument. The set $V$ contains $\mathbf{a}$, so $U \setminus V$ is empty.
:::

::: hint exr:top-sine-curve
1. The map $x \mapsto (x, \sin(1/x))$ is a path on each interval $[s, 1]$. For the closure, the points $(1/(2\pi k + \theta), \sin\theta)$ tend to $(0, \sin\theta)$.
2. Suppose $\boldsymbol{\gamma} = (\gamma_1, \gamma_2)$ is such a path, and let $t_0$ be the largest $t$ with $\gamma_1(t) = 0$. For $t > t_0$ the point $\boldsymbol{\gamma}(t)$ lies in $G$. In each interval $(t_0, t_0 + \delta)$ the function $\gamma_1$ takes all values in some $(0, \eta)$, by @thm:intermediate-value, so $\gamma_2$ takes both values $1$ and $-1$ there. This contradicts the continuity of $\gamma_2$ at $t_0$.
:::

::: hint exr:top-lebesgue-number
1. If not, there are points $\mathbf{x}_k \in K$ such that no set of $\mathcal{U}$ contains $B(\mathbf{x}_k, 1/k)$. A subsequence converges to some $\mathbf{x} \in K$, and $B(\mathbf{x}, r) \subseteq U$ for some $U \in \mathcal{U}$ and $r > 0$. For large $k_j$, $B(\mathbf{x}_{k_j}, 1/k_j) \subseteq B(\mathbf{x}, r)$.
2. Choose points $\mathbf{x}_1, \mathbf{x}_2, \dots$ of $K$ one by one, each at distance at least $\lambda$ from those before, as long as the balls $B(\mathbf{x}_i, \lambda)$ do not cover $K$. If this never stops, the sequence has no convergent subsequence. When it stops, each ball $B(\mathbf{x}_i, \lambda)$ lies in one set of $\mathcal{U}$, and these finitely many sets cover $K$.
:::
