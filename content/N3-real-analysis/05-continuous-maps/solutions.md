---
title: Solutions
---

## Check yourself

::: answer chk:mcont-continuity
1. The maps $(x, y) \mapsto x$ and $(x, y) \mapsto y$ are continuous by @ex:mcont-coordinates, so the products $x^2 y$ and $xy$ are continuous by @prop:mcont-composition. The sine is continuous on $\mathbb{R}$, so $\sin(xy)$ is a composition of continuous maps, and the difference is continuous.
2. Take $x_n = -1/n$. Then $x_n \to 0$ and $f(x_n) = 0$, while $f(0) = 1$. Each point of $\mathbb{Z}$ is isolated in $\mathbb{Z}$, so each map on $\mathbb{Z}$ is continuous, and in particular the restriction of $f$.
3. For each $t$ we have $f(t) \le g(t) + d_\infty(f, g) \le \max g + d_\infty(f, g)$, so $\max f \le \max g + d_\infty(f, g)$. With $f$ and $g$ exchanged, $|\max f - \max g| \le d_\infty(f, g)$, and $\delta = \varepsilon$ works.
:::

::: answer chk:mcont-open-preimage
1. The set is the intersection of the preimage of $\{ 1 \}$ under $x + y + z$ with the preimages of $[0, \infty)$ under the three coordinates. These four sets are closed by @thm:mcont-open-preimage, and so is their intersection.
2. Take $f = \sin$ and $F = \{ 0 \}$. The preimage is the set of the multiples of $\pi$, which is not bounded.
3. Yes, for both. The integral $I$ is continuous for $d_1$ and for $d_\infty$ by @ex:mcont-integral, and the set is the preimage of the open set $(0, \infty)$.
:::

::: answer chk:mcont-homeomorphisms
1. The map $x \mapsto 1/x$ is a continuous bijection from $(0, 1)$ onto $(1, \infty)$, and it is its own inverse. The exponential maps $\mathbb{R}$ onto $(0, \infty)$, with the continuous inverse $\log$.
2. The map $f(x) = x^3$ is continuous and increasing, and it maps $\mathbb{R}$ onto $\mathbb{R}$. Its inverse, the cube root, is continuous by @thm:continuous-inverse. The function $d(x, y) = |f(x) - f(y)|$ is a metric, since $f$ is injective, and $f$ is an isometry from $(\mathbb{R}, d)$ onto $(\mathbb{R}, |x - y|)$. So the $d$-open sets are the preimages under $f$ of the usual open sets. Since $f$ is a homeomorphism for the usual metric, these are the usual open sets.
3. A homeomorphism is a bijection, so a space homeomorphic to a finite space is finite, and one homeomorphic to a countable space is countable. The property that each ball is finite is not topological. The spaces $\mathbb{Z}$ and $\{ 1/n : n \ge 1 \}$ have only isolated points, so each set in them is open, and each bijection between them is a homeomorphism. In $\mathbb{Z}$ each ball is finite, while the ball $B(1, 1)$ of the second space contains all its points.
:::

::: answer chk:mcont-compact
1. By the inequality of Cauchy and Schwarz, $|x + y| \le \sqrt 2 \sqrt{x^2 + y^2} \le \sqrt 2$ on the disc. So the largest value is $\sqrt 2$, at $(1/\sqrt 2, 1/\sqrt 2)$, and the least is $-\sqrt 2$, at $(-1/\sqrt 2, -1/\sqrt 2)$.
2. By @thm:mcont-extreme-value, $f$ has a least value $c = f(p)$, and $c > 0$. On $(0, 1]$ this fails: $f(x) = x$ is positive, with infimum $0$.
3. Let $(t_n)$ be a sequence of $[0, 2\pi)$. A subsequence converges to some $t \in [0, 2\pi]$ for the usual metric. If $t < 2\pi$, it converges to $t$ for $d$ too, since $d(s, t) \le |s - t|$. If $t = 2\pi$, then $d(t_n, 0) = 2\pi - t_n \to 0$ along it. So the space is sequentially compact. The map $f$ is a bijection onto $S$, and $|f(s) - f(t)| \le d(s, t)$, since a chord is at most the arc. By @thm:mcont-compact-bijection it is a homeomorphism.
:::

::: answer chk:mcont-uniform
1. For $x, y \ge 1$, $|1/x - 1/y| = |x - y|/(xy) \le |x - y|$. So $L = 1$ is a Lipschitz constant, and $f$ is uniformly continuous.
2. For $|x|$, the reverse triangle inequality gives $\big||x| - |y|\big| \le |x - y|$, with equality for $x, y \ge 0$, so $\omega(\delta) = \delta$. For the sine, $\sin x - \sin y = 2 \cos\tfrac{x + y}{2} \sin\tfrac{x - y}{2}$. For $|x - y| \le \delta \le \pi$ this is at most $2 \sin(\delta/2)$ in absolute value, with equality at $x = \delta/2$, $y = -\delta/2$. So $\omega(\delta) = 2 \sin(\delta/2)$.
3. Choose $\delta$ for $\varepsilon = 1$. Finitely many points $p_1, \dots, p_N$ of $(0, 1)$ have each point of $(0, 1)$ within $\delta$ of one of them. Then $|f(x)| \le \max_k |f(p_k)| + 1$ for all $x$.
:::

::: answer chk:mcont-urysohn
1. Here $d(x, A) = |x|$ and $d(x, B) = |x - 1|$. So $g(x) = -x/(1 - 2x)$ on $(-\infty, 0]$, $g(x) = x$ on $[0, 1]$, and $g(x) = x/(2x - 1)$ on $[1, \infty)$.
2. The function $|\sin(\pi x)|$ is continuous, and its zeros are the integers.
3. The function $f(x, y) = \min(1, |xy|)$ is continuous, $0$ on the $x$-axis and $1$ on the hyperbola. No such $f$ is uniformly continuous: the points $(n, 0)$ and $(n, 1/n)$ are at distance $1/n$, and $f$ takes the values $0$ and $1$ at them.
:::

## Exercises

::: solution exr:mcont-epsilon-delta
1. Let $d_\infty((x, y), (a, b)) < \delta$ with $\delta \le 1$. Then $|y| \le |b| + 1$, and $|xy - ab| \le |x - a|\, |y| + |a|\, |y - b| < \delta (|a| + |b| + 1)$. So $\delta = \min(1, \varepsilon / (|a| + |b| + 1))$ works.
2. Let $|x - a| < \delta \le a/2$. Then $x > a/2$, and $|1/x - 1/a| = |x - a|/(xa) < 2\delta/a^2 \le \varepsilon$ when $\delta \le a^2\varepsilon/2$.
3. We have $x \le u + |x - u| \le \max(u, v) + d_\infty$, and in the same way $y \le \max(u, v) + d_\infty$, where $d_\infty = d_\infty((x, y), (u, v))$. So $\max(x, y) \le \max(u, v) + d_\infty$, and by symmetry $|\max(x, y) - \max(u, v)| \le d_\infty$.
:::

::: solution exr:mcont-evaluation-lipschitz
1. $|f(0) + f(1) - g(0) - g(1)| \le |f(0) - g(0)| + |f(1) - g(1)| \le 2 d_\infty(f, g)$. For $f = 1$ and $g = 0$ both sides are $2$, so no smaller constant works.
2. This is part 3 of @chk:mcont-continuity.
3. $\big|\int f^2 - \int g^2\big| \le \int |f - g|\, |f + g| \le d_\infty(f, g) (d_\infty(f, 0) + d_\infty(g, 0))$. For fixed $f$ and $d_\infty(f, g) < 1$ the last factor is at most $2 d_\infty(f, 0) + 1$, which gives continuity at $f$. For the constants $c$ and $c + h$ the difference of the values is $2ch + h^2$, and the ratio $(2ch + h^2)/h = 2c + h$ is not bounded as $c$ grows.
:::

::: solution exr:mcont-half-line
1. The map $x \mapsto x/(1 - x)$ is continuous and increasing on $(0, 1)$, with limits $0$ and $+\infty$ at the ends. Solving $y = x/(1 - x)$ gives the inverse $y \mapsto y/(1 + y)$, which is continuous on $(0, \infty)$.
2. The map $x \mapsto \log(x/(1 - x))$ is a composition of homeomorphisms $(0, 1) \to (0, \infty) \to \mathbb{R}$.
3. The map $x \mapsto x/(1 - |x|)$, with $|x| = d_2(x, 0)$, is continuous on the open disc. It maps each ray from $0$ to itself and stretches the segment of length $1$ to the whole ray, as in @ex:mcont-line-homeomorphism. The inverse $y \mapsto y/(1 + |y|)$ is continuous on $\mathbb{R}^2$.
:::

::: solution exr:mcont-distance-continuous
1. By the triangle inequality, $d(x, y) \le d(x, x') + d(x', y') + d(y', y)$, so $d(x, y) - d(x', y') \le d(x, x') + d(y, y')$. Exchange the primed and the plain points for the other sign.
2. If $x_n \to x$ and $y_n \to y$, then $d_1((x_n, y_n), (x, y)) \to 0$, and part 1 gives $|d(x_n, y_n) - d(x, y)| \to 0$.
3. The diagonal is the zero set of the continuous function $d$ on $X \times X$, so it is closed by @thm:mcont-open-preimage.
:::

::: solution exr:mcont-lipschitz-uniform
1. $d(g(f(x)), g(f(y))) \le L_2\, d(f(x), f(y)) \le L_2 L_1\, d(x, y)$.
2. Let $d(f(x), f(y)) \le C d(x, y)^\alpha$ with $C > 0$. For $\varepsilon > 0$ put $\delta = (\varepsilon/C)^{1/\alpha}$. Then $d(x, y) < \delta$ gives $d(f(x), f(y)) < C\delta^\alpha = \varepsilon$.
3. For $h \ne 0$, $|f(x + h) - f(x)|/|h| \le C |h|^{\alpha - 1}$, which tends to $0$. So $f'(x) = 0$ at each point, and $f$ is constant by the mean value theorem (@thm:mean-value).
4. Let $D$ be a bound for the distances. For $\beta < \alpha$, $d(x, y)^\alpha = d(x, y)^\beta d(x, y)^{\alpha - \beta} \le D^{\alpha - \beta} d(x, y)^\beta$. So the constant $C D^{\alpha - \beta}$ works with the exponent $\beta$.
:::

::: solution exr:mcont-square-not-uniform
1. The points $n$ and $n + 1/n$ are at distance $1/n$, and $(n + 1/n)^2 - n^2 = 2 + 1/n^2 > 2$. So no $\delta$ serves $\varepsilon = 2$.
2. For $|x - y| = s$ in $[-R, R]$, we have $|x^2 - y^2| = s\, |x + y| \le s(2R - s)$, with equality at $x = R$, $y = R - s$. The function $s(2R - s)$ increases up to $s = R$. So $\omega(\delta) = 2R\delta - \delta^2$ for $\delta \le R$ and $\omega(\delta) = R^2$ for $\delta \ge R$. It tends to $0$ as $\delta \to 0$.
3. The points $x_n = 1/(2\pi n + \pi/2)$ and $y_n = 1/(2\pi n)$ come close together, while $\sin(1/x_n) - \sin(1/y_n) = 1$. The function $x \sin(1/x)$ extends to a continuous function on $[0, 1]$ with the value $0$ at $0$, since $|x \sin(1/x)| \le x$. On the compact set $[0, 1]$ it is uniformly continuous by @thm:mcont-heine-cantor, and so is its restriction.
4. By @ex:mcont-powers, $|\sqrt x - \sqrt y| \le |x - y|^{1/2}$ on $[0, \infty)$, so $\sqrt x$ is Hölder continuous with exponent $\tfrac12$ and uniformly continuous. It is not a Lipschitz function, by @ex:mcont-sqrt-modulus.
:::

::: solution exr:mcont-closed-graph
1. Let $(x_n, f(x_n)) \to (x, y)$ in $X \times Y$. Then $x_n \to x$, so $f(x_n) \to f(x)$ by continuity, and also $f(x_n) \to y$. Limits are unique, so $y = f(x)$, and $(x, y)$ lies in the graph. By @thm:mtop-closed-sequential the graph is closed.
2. The graph is the union of the hyperbola $xy = 1$ and the point $(0, 0)$. Both are closed, since the hyperbola is a level set of $xy$. The function is not continuous at $0$, since $f(1/n) = n$.
3. Let $x_n \to x$. A subsequence of $f(x_n)$ has, by the compactness of $Y$, a further subsequence that converges to some $y$. Along it, $(x_n, f(x_n)) \to (x, y)$, so $(x, y)$ lies in the closed graph, and $y = f(x)$. A sequence of which each subsequence has a further subsequence with the limit $f(x)$ converges to $f(x)$. Otherwise some $\varepsilon$ and some subsequence would stay at distance at least $\varepsilon$ from $f(x)$. By @prop:mcont-sequential, $f$ is continuous.
:::

::: solution exr:mcont-pasting
1. Let $F$ be closed in $Y$. Then $f^{-1}(F) = (A \cap f^{-1}(F)) \cup (B \cap f^{-1}(F))$. The first set is closed in $A$, so it is $A \cap C$ for a closed set $C$ of $X$, and it is closed in $X$ since $A$ is closed. The same holds for the second set. A union of two closed sets is closed.
2. With $A$ and $B$ open, the same argument works with (2) of @thm:mcont-open-preimage and open sets.
3. Let $A = (-\infty, 0]$ and $B = (0, \infty)$, and let $f = 0$ on $A$ and $f = 1$ on $B$. The restrictions are constant, so they are continuous, and $f$ is not continuous at $0$.
4. The two formulas agree at $1$, and $[0, 1]$ and $[1, 2]$ are closed. Part 1 applies.
:::

::: solution exr:mcont-lean
The first statement combines the continuity of the identity and of a constant. The second and the third are lemmas of Mathlib. The last one rewrites continuity with `Metric.continuous_iff`:

```lean
example {X : Type*} [MetricSpace X] (p : X) : Continuous fun x : X => dist x p :=
  continuous_id.dist continuous_const

example {X : Type*} [MetricSpace X] : Continuous fun q : X × X => dist q.1 q.2 :=
  continuous_dist

example {X Y : Type*} [MetricSpace X] [MetricSpace Y] {f : X → Y} {K : NNReal}
    (hf : LipschitzWith K f) : Continuous f :=
  hf.continuous

example {X Y : Type*} [MetricSpace X] [MetricSpace Y] {f : X → Y} (hf : Continuous f) :
    ∀ b, ∀ ε > 0, ∃ δ > 0, ∀ a, dist a b < δ → dist (f a) (f b) < ε :=
  Metric.continuous_iff.mp hf
```
:::

::: solution exr:mcont-closed-map
1. Let $F$ be closed in the compact space $K$. Then $F$ is compact (@prop:cpt-closed-subset), so $f(F)$ is compact (@thm:mcont-compact-image) and closed (@prop:cpt-closed-bounded).
2. For a bijection $f$ with inverse $g$, the preimage $g^{-1}(F)$ is $f(F)$. If $f$ is closed, the preimages of closed sets under $g$ are closed, and $g$ is continuous. With part 1 this gives @thm:mcont-compact-bijection.
3. The set $[\pi, 2\pi)$ is closed in $[0, 2\pi)$, as the intersection of $[0, 2\pi)$ with the closed set $[\pi, 2\pi]$. Its image is the lower half of the circle without the point $(1, 0)$. This point is the limit of $f(2\pi - 1/n)$, so the image is not closed.
4. The hyperbola $xy = 1$ is closed, and its projection is $\mathbb{R} \setminus \{ 0 \}$, which is not closed. Let $K$ be compact and $F$ closed in $\mathbb{R} \times K$, and let $x_n \to x$ with $(x_n, k_n) \in F$. A subsequence of $(k_n)$ converges to some $k \in K$. Along it $(x_n, k_n) \to (x, k)$, so $(x, k) \in F$ and $x$ lies in the projection of $F$.
:::

::: solution exr:mcont-heine-cantor-lebesgue
1. Each $U_x$ is open by @thm:mcont-open-preimage, and it contains $x$.
2. Let $d(y, z) < \delta$. The ball $B(y, \delta)$ contains $z$, and it lies in some $U_x$. So both $f(y)$ and $f(z)$ lie in $B(f(x), \varepsilon/2)$, and $d(f(y), f(z)) < \varepsilon$.
3. The space $(0, 1]$ is not compact, and the cover of part 1 for $1/x$ has no Lebesgue number. Near $0$ the sets $U_x$ become shorter than any fixed $\delta$.
:::

::: solution exr:mcont-circle-interval
1. Since $h$ is onto, there are points $a, b \in S$ with $h(a) = 0$ and $h(b) = 1$. They differ from $p$, and they cut the circle into two arcs, one of which does not contain $p$. Let $\gamma$ run along that arc from $a$ to $b$, as $t \mapsto (\cos(\theta_0 + t\theta), \sin(\theta_0 + t\theta))$ for suitable angles.
2. The function $h \circ \gamma$ is continuous on $[0, 1]$, with the value $0$ at $0$ and $1$ at $1$. By @thm:intermediate-value it takes the value $\tfrac12$ at some $t$. Then $h(\gamma(t)) = h(p)$, so $\gamma(t) = p$ since $h$ is injective. This contradicts the choice of the arc.
3. Let $h \colon \mathbb{R}^2 \to \mathbb{R}$ be a homeomorphism, $p$ a point and $c = h(p)$. Choose $a$ and $b$ with $h(a) < c < h(b)$. A path from $a$ to $b$ made of one or two segments avoids $p$. The intermediate value theorem for $h$ along the path gives a point of the path with the value $c$, and so the point $p$, which is a contradiction.
4. The interval $[0, 1]$ is compact and $[0, 1)$ is not, so @prop:mcont-topological applies. Let $h \colon [0, 1) \to (0, 1)$ be a homeomorphism and $c = h(0)$. Some points of $(0, 1)$ lie on each side of $c$, and they are $h(a)$ and $h(b)$ with $a, b > 0$. The segment between $a$ and $b$ avoids $0$, and the intermediate value theorem for $h$ on it gives a contradiction as in part 2.
:::

::: solution exr:mcont-totally-bounded-image
1. Let $\varepsilon > 0$, and choose $\delta$ for $\varepsilon$ by uniform continuity. Let $\{ a_1, \dots, a_n \}$ be a $\delta$-net of $A$ with points of $A$ (@prop:cpt-net-inside). For $x \in A$ some $a_i$ has $d(x, a_i) < \delta$, so $d(f(x), f(a_i)) < \varepsilon$. So the points $f(a_i)$ form a finite $\varepsilon$-net of $f(A)$.
2. The function $1/x$ maps the totally bounded set $(0, 1]$ onto $[1, \infty)$, which is not bounded.
3. A bounded set of $\mathbb{R}^m$ is totally bounded by @prop:cpt-rm-totally-bounded. Its image is totally bounded by part 1, and so bounded.
4. The set $(0, 1)$ is dense in $[0, 1]$, and $\mathbb{R}$ is complete. By @thm:cmpl-extension, $f$ extends to a uniformly continuous function on $[0, 1]$.
:::

::: solution exr:mcont-distance-compact-closed
1. The function $(a, b) \mapsto d(a, b)$ is continuous on the compact space $K \times L$, by @exr:mcont-distance-continuous and @prop:cpt-product-two. It has a least value by @thm:mcont-extreme-value.
2. Let $r = d(K, F)$ and let $F'$ be the set of the $b \in F$ with $d(b, K) \le r + 1$. It is closed, as the intersection of $F$ with a closed set, and nonempty. It is bounded, since $K$ is bounded. So $F'$ is compact by @thm:cpt-heine-borel, and $d(K, F') = r$. Part 1 gives the points.
3. The points $x_n = (1 + 1/n) e^{(n)}$ satisfy $d_2(x_m, x_n) > \sqrt 2$ for $m \ne n$. So no sequence of different points of $F = \{ x_n \}$ converges, and $F$ is closed. The distances $d_2(0, x_n) = 1 + 1/n$ have the infimum $1$, which no point of $F$ attains.
:::

::: solution exr:mcont-tietze
1. Let $A_- = \{ x \in A : u(x) \le -c/3 \}$ and $A_+ = \{ x \in A : u(x) \ge c/3 \}$. They are closed in $A$, and so closed in $X$ since $A$ is closed, and they are disjoint. If both are nonempty, let $g$ be the function of @prop:mcont-urysohn for them and put $v = (c/3)(2g - 1)$. On $A_-$ we have $v = -c/3$ and $u \in [-c, -c/3]$. On $A_+$ we have $v = c/3$ and $u \in [c/3, c]$. Elsewhere on $A$ both lie in $[-c/3, c/3]$. In each case $|u - v| \le 2c/3$. If only $A_+$ is empty, take $v = -c/3$, if only $A_-$ is empty, take $v = c/3$, and if both are empty, take $v = 0$.
2. Apply part 1 to $u_0 = f$ with $c = 1$, and get $v_1$. The error $u_1 = f - v_1$ on $A$ has values in $[-\tfrac23, \tfrac23]$. Apply part 1 to $u_1$ with $c = \tfrac23$, and so on. At step $n$ the error $u_{n-1}$ is bounded by $(\tfrac23)^{n-1}$, and $v_n$ by $\tfrac13 (\tfrac23)^{n-1}$.
3. The series converges at each point, by comparison with a geometric series, and $|F| \le \sum_n \tfrac13 (\tfrac23)^{n-1} = 1$. On $A$, the error bound $(\tfrac23)^n$ tends to $0$, so $F = f$. Let $S_N = v_1 + \dots + v_N$. Then $|F - S_N| \le (\tfrac23)^N$ on $X$. Given $x$ and $\varepsilon > 0$, choose $N$ with $(\tfrac23)^N < \varepsilon/3$, and then $\delta$ with $|S_N(y) - S_N(x)| < \varepsilon/3$ for $d(x, y) < \delta$. Then $|F(y) - F(x)| < \varepsilon$.
4. Let $\varphi(y) = y/(1 + |y|)$, a homeomorphism from $\mathbb{R}$ onto $(-1, 1)$. Part 3 extends $\varphi \circ f$ to a continuous $F \colon X \to [-1, 1]$. The set $D$ where $|F| = 1$ is closed and disjoint from $A$. If $D$ is empty, put $G = F$. Otherwise let $g$ be the function of @prop:mcont-urysohn with $g = 0$ on $A$ and $g = 1$ on $D$, and put $G = (1 - g) F$. Then $G = F$ on $A$, and $|G| < 1$ everywhere. The function $\varphi^{-1} \circ G$ is continuous on $X$ and extends $f$.
:::

::: solution exr:mcont-hilbert-curve
1. Let $m \ge n$ and $t \in [0, 1]$. Choose $k$ with $t \in I_{n,k}$. The interval $I_{n,k}$ is the union of $4^{m-n}$ intervals $I_{m,j}$, and $t$ lies in one of them. By the nesting, $Q_{m,j} \subseteq Q_{n,k}$. So $h_m(t)$ and $h_n(t)$ both lie in $Q_{n,k}$, whose diameter is $\sqrt 2 \cdot 2^{-n}$.
2. By part 1 the coordinates of $h_n$ form Cauchy sequences for $d_\infty$ in $C[0, 1]$, which is complete (@cor:cmpl-continuous-functions). So $h_n \to h$ uniformly, and $h$ is continuous. For $t \in I_{n,k}$ the points $h_m(t)$ with $m \ge n$ lie in the closed set $Q_{n,k}$, and so does their limit.
3. The image $h([0, 1])$ is compact by @thm:mcont-compact-image, so it is closed. It meets each $Q_{n,k}$, by part 2. Each point of $Q$ lies in some $Q_{n,k}$ for each $n$, so it is within $\sqrt 2 \cdot 2^{-n}$ of the image. So the image is dense and closed, and it is all of $Q$.
4. If $|s - t| \le 4^{-n}$, then $s$ and $t$ lie in the same interval $I_{n,k}$ or in two consecutive ones. Their images lie in one square or in two squares with a common side, which form a rectangle with the diameter $\sqrt 5 \cdot 2^{-n}$. Given $s \ne t$, choose $n$ with $4^{-n-1} < |s - t| \le 4^{-n}$. Then $2^{-n} < 2|s - t|^{1/2}$, so $d_2(h(s), h(t)) \le 2\sqrt 5\, |s - t|^{1/2}$.
5. If $h$ were injective, it would be a homeomorphism from $[0, 1]$ onto $Q$ by @thm:mcont-compact-bijection. Let $p = h(\tfrac12)$. A path of one or two segments in $Q$ from $h(0)$ to $h(1)$ avoids $p$. Its image under $h^{-1}$ is a continuous real function from $0$ to $1$ that never takes the value $\tfrac12$. This contradicts the intermediate value theorem.
:::

::: solution exr:mcont-modulus-compute
1. The package `examples/N3/modulus` does this. Its tests recover $\omega(\delta) = \sqrt{\delta}$ at the steps $k/1024$ for $k = 1, 2, 4, \dots, 1024$ to within $10^{-15}$. On a random walk with $600$ points, the sliding window and the check of all pairs give the same number for seven steps from $0$ to $1000$.
2. The function $f$ is convex, so $f(x + \delta) - f(x)$ grows with $x$. Its most negative value is at $x = 0$, where it is $\delta \log \delta$. Its largest value is at $x = 1 - \delta$, where it is about $\delta$. So $\omega(\delta) = \delta \log(1/\delta)$ for these steps, and the program finds this to five digits: $0.34657, 0.25993, 0.17329, 0.10830, \dots, 0.00677$. The fitted slope is $0.72$. The function is not Lipschitz, since $\omega(\delta)/\delta = \log(1/\delta)$ is not bounded. It is Hölder continuous with exponent $\tfrac12$, since $\delta^{1/2} \log(1/\delta)$ is bounded on $(0, 1]$. In fact it is Hölder continuous with each exponent less than $1$, and the slope of the fit creeps towards $1$ as the steps shrink.
3. The values at the same steps are $3.04, 2.18, 1.62, 1.17, 0.82, 0.56, 0.38, 0.25, 0.17$, and the fitted slope is $0.52$. Each halving of the step divides the modulus by about $\sqrt 2$. With infinitely many terms the sum is Hölder continuous with exponent $\tfrac12$ and with no larger one, and it is differentiable at no point.
:::
