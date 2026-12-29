---
title: The Blaschke-Santaló inequality
---

## A lemma on three functions

The proof of Meyer and Pajor [@meyerpajor1990] lets Steiner symmetrizations act on the body $K$ and compares the polars before and after each one. The comparison takes place on a line. Brunn and Minkowski give an inequality between the volumes of the sections, and the next lemma turns it into an inequality between total volumes.

::: lemma lem:plbd-one-dimensional (Three functions on a half-line) {lean="none: Mathlib has no such inequality"}
Let $a, b > 0$. Let $f, g : [0, \infty) \to [0, \infty)$ be measurable, let $f$ be continuous and positive on $[0, a)$ and $0$ on $(a, \infty)$, and let $g$ be continuous and positive on $[0, b)$ and $0$ on $(b, \infty)$. Let $A = \int_0^\infty f$ and $B = \int_0^\infty g$ be finite. Let $F : [0, \infty) \to [0, \infty]$ be measurable with
$$ F \Big( \frac{2 s t}{s + t} \Big) \ge f(s)^{t/(s + t)} \, g(t)^{s/(s + t)} \qquad \text{for all } s \in (0, a), \ t \in (0, b) . $$ {#eq:plbd-three}
Then:

1. $\int_0^\infty F \ge \dfrac{2AB}{A + B}$.
2. If $A = B$ and $\int_0^\infty F = A$, then $a = b$ and $f(t) = g(t)$ for all $t \ne a$.
:::

::: proof
For $0 < \tau < 1$ let $r(\tau) \in (0, a)$ and $s(\tau) \in (0, b)$ be the points with $\int_0^r f = \tau A$ and $\int_0^s g = \tau B$. The functions $r \mapsto \int_0^r f$ and $s \mapsto \int_0^s g$ have the positive derivatives $f(r)$ and $g(s)$, so by @thm:inverse-derivative, $r$ and $s$ are continuously differentiable with $r' = A/f(r)$ and $s' = B/g(s)$. Put
$$ w = \frac{2rs}{r + s} , \qquad \lambda = \frac{s}{r + s} , \qquad \mu = \frac{r}{r + s} . $$
Then $w' = 2(r' s^2 + s' r^2)/(r + s)^2 = 2(\lambda^2 A/f(r) + \mu^2 B/g(s)) > 0$. By @eq:plbd-three and the inequality $x^\lambda y^\mu \le \lambda x + \mu y$ of @lem:brmk-means,
$$ F(w) \, w' \ge 2 f(r)^\lambda g(s)^\mu \Big( \lambda \frac{\lambda A}{f(r)} + \mu \frac{\mu B}{g(s)} \Big) \ge 2 f(r)^\lambda g(s)^\mu \Big( \frac{\lambda A}{f(r)} \Big)^\lambda \Big( \frac{\mu B}{g(s)} \Big)^\mu = 2 (\lambda A)^\lambda (\mu B)^\mu . $$
The same inequality gives $(\lambda A)^{-\lambda} (\mu B)^{-\mu} \le \lambda/(\lambda A) + \mu/(\mu B) = 1/A + 1/B$. So $F(w) w' \ge 2AB/(A + B)$. Since $w$ increases from $0$, the change of variables $t = w(\tau)$ (@thm:cvar-change-of-variables) gives
$$ \int_0^\infty F(t) \, dt \ge \int_0^1 F(w(\tau)) \, w'(\tau) \, d\tau \ge \frac{2AB}{A + B} . $$

Part 2. Let $A = B$. Then $(\lambda A)^\lambda (\mu A)^\mu = A \exp(\lambda \log \lambda + \mu \log \mu)$. The function $x \log x$ is strictly convex, so $\lambda \log \lambda + \mu \log \mu \ge 2 \cdot \frac12 \log \frac12 = -\log 2$, with equality only for $\lambda = \mu$. If $\int F = A$, then $2(\lambda A)^\lambda (\mu A)^\mu = A$ for almost all $\tau$, and by continuity for all $\tau$. So $\lambda = \mu$ and $r(\tau) = s(\tau)$ for all $\tau$. The ranges of $r$ and $s$ are $(0, a)$ and $(0, b)$, so $a = b$, and $\int_0^x f = \int_0^x g$ for $0 < x < a$. The derivative gives $f = g$ on $[0, a)$, and both are $0$ beyond $a$.
:::

For $f = g$ the weights in @eq:plbd-three at $s = t$ are $\frac12$, and the inequality says $F(t) \ge f(t)$. In general the lemma is sharp: for $f = 1$ on $[0, a]$ and $g = 1$ on $[0, b]$ the function $F = 1$ on $[0, 2ab/(a + b)]$ satisfies @eq:plbd-three, since $2st/(s + t)$ is increasing in $s$ and $t$, and $\int F = 2AB/(A + B)$.

## One symmetrization

Let $u$ be a unit vector. For a convex body $L$ and $t \in \mathbb{R}$ let $L(t) = \{ p \in u^\perp : p + tu \in L \}$ be the section of $L$ at the height $t$. For a convex body $K$ let $K' = K|u^\perp$, and for $x \in K'$ let $a(x) \le b(x)$ be the ends of the chord of $K$ over $x$, so that $x + cu \in K$ exactly for $a(x) \le c \le b(x)$. The Steiner symmetral $\operatorname{St}_u K$ of @prop:isym-steiner has the chords $[-\ell(x)/2, \ell(x)/2]$ with $\ell = b - a$.

The function $a$ is convex and $b$ is concave on $K'$, since $K$ is convex. By @thm:cbod-lipschitz both are continuous on the interior $U'$ of $K'$ in $u^\perp$. So the set of the $x + cu$ with $x \in U'$ and $a(x) < c < b(x)$ is open, and it lies in $\operatorname{int} K$.

::: proposition prop:plbd-steiner-step (One symmetrization does not lower M) {lean="none: Mathlib has no Steiner symmetrization"}
Let $n \ge 2$, let $K \subseteq \mathbb{R}^n$ be a convex body with interior points and let $u$ be a unit vector. Then $M(\operatorname{St}_u K) \ge M(K)$.
:::

Here is the plan of the proof.

- The Santaló point $y$ of $\operatorname{St}_u K$ lies in $u^\perp$, by symmetry.
- On the chord of $K$ over $y$ there is a point $z$ such that the hyperplane $u^\perp$ halves the volume of $(K - z)^\circ$.
- A convex combination of sections of $(K - z)^\circ$ at the heights $t_1$ and $-t_2$ lies in a section of $(\operatorname{St}_u K - y)^\circ$.
- The inequality of Brunn and Minkowski and @lem:plbd-one-dimensional compare the volumes.

::: proof
Step 1. Let $y = s(\operatorname{St}_u K)$, and let $\sigma_u$ be the reflection in $u^\perp$. By part 6 of @prop:isym-steiner, $\sigma_u(\operatorname{St}_u K) = \operatorname{St}_u K$, so part 5 of @thm:plbd-santalo-point gives $\sigma_u(y) = y$, that is, $y \in u^\perp$. A ball around $y$ lies in $\operatorname{St}_u K$, so $y \in U'$ and $\ell(y) > 0$. The open chord of $K$ over $y$ lies in $\operatorname{int} K$.

Step 2. For $a(y) < c < b(y)$ let $z_c = y + cu$, and let $U(c)$ and $D(c)$ be the volumes of the parts of $(K - z_c)^\circ$ with $\langle p, u \rangle \ge 0$ and with $\langle p, u \rangle \le 0$. By @thm:cvar-polar as in @prop:plbd-radial,
$$ U(c) = \frac1n \int_{\langle v, u \rangle > 0} \big( h_K(v) - \langle y, v \rangle - c \langle u, v \rangle \big)^{-n} \, d\sigma(v) . $$
The integrand increases strictly with $c$, so $U$ is strictly increasing, and it is continuous by @thm:mct-dominated. Let $c \to b(y)$, so that $z_c \to z_b = y + b(y) u \in \partial K$. Let $u_0$ be an outer unit normal of $K$ at $z_b$. The interior point $z_c$ satisfies $\langle z_c, u_0 \rangle < h_K(u_0) = \langle z_b, u_0 \rangle$, so $\langle u, u_0 \rangle > 0$. The half-sphere $\{ \langle v, u \rangle > 0 \}$ is a neighbourhood of $u_0$, and the proof of part 2 of @thm:plbd-santalo-point, with @lem:plbd-divergent for this half-sphere, gives $U(c) \to \infty$. In the same way $D$ is strictly decreasing and continuous and $D(c) \to \infty$ for $c \to a(y)$. So $U - D$ increases strictly from $-\infty$ to $\infty$, and by @thm:intermediate-value there is a $c$ with $U(c) = D(c)$.

Step 3. Let $z = z_c$ for this $c$. Part 6 of @prop:isym-steiner gives $\operatorname{St}_u(K - z) = \operatorname{St}_u K - y$. We replace $K$ by $K - z$. Now $0 \in \operatorname{int} K$, the Santaló point of $\operatorname{St}_u K$ is $0$, and $u^\perp$ halves $L = K^\circ$. Let $L' = (\operatorname{St}_u K)^\circ$. For $t > 0$ and $p \in u^\perp$,
$$ \begin{aligned} p + tu \in L &\iff \langle p, x \rangle + t b(x) \le 1 , \\ p - tu \in L &\iff \langle p, x \rangle - t a(x) \le 1 , \\ p \pm tu \in L' &\iff \langle p, x \rangle + \frac{t}{2} \ell(x) \le 1 , \end{aligned} $$
each for all $x \in K'$. Let $t_1, t_2 > 0$ with $L(t_1) \ne \varnothing$ and $L(-t_2) \ne \varnothing$, and put $\lambda = t_2/(t_1 + t_2)$, $\mu = t_1/(t_1 + t_2)$ and $\tau = 2t_1 t_2/(t_1 + t_2)$. Then $\lambda t_1 = \mu t_2 = \tau/2$. For $p_1 \in L(t_1)$ and $p_2 \in L(-t_2)$ add $\lambda$ times the first condition and $\mu$ times the second:
$$ \langle \lambda p_1 + \mu p_2, x \rangle + \frac{\tau}{2} \big( b(x) - a(x) \big) \le 1 \quad \text{for all } x \in K' . $$
So $\lambda L(t_1) + \mu L(-t_2) \subseteq L'(\tau)$.

Step 4. Let $f(t)$, $g(t)$ and $F(t)$ be the $(n - 1)$-dimensional volumes of $L(t)$, $L(-t)$ and $L'(t)$ for $t \ge 0$. The multiplicative form of the inequality of Brunn and Minkowski in $u^\perp$ (@cor:brmk-measurable, part 3) and Step 3 give
$$ F(\tau) \ge f(t_1)^{\lambda} g(t_2)^{\mu} . $$
Let $a_0$ and $b_0$ be the largest $t$ with $L(t) \ne \varnothing$ and $L(-t) \ne \varnothing$. By Brunn's theorem (@thm:brmk-sections) and $0 \in \operatorname{int} L$, $f$ is positive and continuous on $[0, a_0)$, and $g$ on $[0, b_0)$. By @thm:fub-tonelli, $\int_0^\infty f = \int_0^\infty g = \frac12 \operatorname{vol}(L)$, and $\operatorname{vol}(L') = 2 \int_0^\infty F$, since $L'$ is symmetric in $u^\perp$. Part 1 of @lem:plbd-one-dimensional with $A = B = \frac12 \operatorname{vol}(L)$ gives
$$ M(\operatorname{St}_u K) = \operatorname{vol}(L') \ge 2A = \operatorname{vol}((K - z)^\circ) \ge M(K) , $$
where $K$ is again the body before the translation.
:::

::: example ex:plbd-half-disc-steiner (Symmetrization of the half-disc)
Let $H$ be the half-disc of @ex:plbd-half-disc and $u = e_2$. The chord of $H$ over $x_1$ is $[0, \sqrt{1 - x_1^2}]$, so $\operatorname{St}_u H$ is the ellipse with the semi-axes $1$ and $\frac12$. Its volume product is $\pi^2 \approx 9.8696$, and $\mathcal{P}(H) = 8.7163$. So in this case the product grows by $13$ percent in one step. @fig:plbd-steiner shows the polars of Step 3 for this example.
:::

::: figure fig:plbd-steiner {fig=g26-plbd-steiner width=0.8}
The half-disc $H$ and $u = e_2$. The polar $L = (H - z)^\circ$, where $z = (0, 0.3582)$ halves its area by the axis $x_2 = 0$ (solid), and the polar $L'$ of the symmetral, an ellipse with the semi-axes $1$ and $2$ (dashed). The sections $L(t_1)$ at $t_1 = 1$ and $L(-t_2)$ at $t_2 = 0.5$, and their combination $\frac13 L(t_1) + \frac23 L(-t_2)$ at the height $\tau = \frac23$, which lies in $L'(\tau)$. The three segments have the half-lengths $0.9191$, $0.8209$ and $0.8536$, and $L'(\tau)$ has the half-length $0.9428$.
:::

## The inequality

The next theorem is the **Blaschke-Santaló inequality**.

::: theorem thm:plbd-blaschke-santalo (The Blaschke-Santaló inequality) {lean="none: Mathlib has no volume product and no Santaló point"}
Let $K \subseteq \mathbb{R}^n$ be a convex body with interior points. Then
$$ \mathcal{P}(K) = \operatorname{vol}(K) \operatorname{vol}((K - s(K))^\circ) \le \kappa_n^2 . $$
:::

::: proof
For $n = 1$ let $K = [-p, q]$ with $p, q > 0$. Then $K^\circ = [-1/p, 1/q]$ has the length $(p + q)/(pq)$. Among the translates of $K$, where $p + q$ is fixed, it is least for $p = q$. So $M(K) = 4/(p + q)$ and $\mathcal{P}(K) = 4 = \kappa_1^2$.

Let $n \ge 2$. By @thm:isym-convergence there is one sequence $K_0 = K$, $K_j = \operatorname{St}_{u_j} K_{j-1}$ with $K_j \to r_K B$, where $\kappa_n r_K^n = \operatorname{vol}(K)$. By part 2 of @prop:isym-steiner, $\operatorname{vol}(K_j) = \operatorname{vol}(K)$, and by @prop:plbd-steiner-step, $M(K_j) \ge M(K)$ for all $j$. Let $0 < \varepsilon < r_K$. By @prop:cbod-metric, $h_{K_j} \to r_K$ uniformly on $S^{n-1}$, so $h_{K_j} \ge r_K - \varepsilon$ for large $j$, and $(r_K - \varepsilon) B \subseteq K_j$ by part 4 of @prop:cbod-support-rules. Then $0 \in \operatorname{int} K_j$, and with @prop:plbd-polar-rules,
$$ M(K) \le M(K_j) \le \Phi_{K_j}(0) = \operatorname{vol}(K_j^\circ) \le \operatorname{vol}\big( (r_K - \varepsilon)^{-1} B \big) = \kappa_n (r_K - \varepsilon)^{-n} . $$
Let $\varepsilon \to 0$. Then $M(K) \le \kappa_n r_K^{-n} = \kappa_n^2 / \operatorname{vol}(K)$.
:::

The proof needs only one inequality in the limit: $M(K_j)$ is at most the volume of the polar at one point, and that volume is near $\kappa_n r_K^{-n}$. It does not need the continuity of $M$.

For a body with $K = -K$ the theorem reads $\operatorname{vol}(K) \operatorname{vol}(K^\circ) \le \kappa_n^2$. For the cube $[-1, 1]^n$ the polar is the cross-polytope $\{ y : |y_1| + \dots + |y_n| \le 1 \}$, of volume $2^n/n!$. So $\mathcal{P} = 4^n/n!$, and $4^3/3! = 10.667 < 17.546 = (4\pi/3)^2$.

::: check chk:plbd-inequality

1. Check @eq:plbd-three for $f = g = 1$ on $[0, 1]$ and $F = 1$ on $[0, 1]$, and compare $\int F$ with part 1 of @lem:plbd-one-dimensional.
2. Find $\operatorname{St}_u T$ for the triangle $T$ with the vertices $(0, 0)$, $(1, 0)$, $(0, 1)$ and $u = e_2$. What does @prop:plbd-steiner-step say here?
3. Where does the proof of @prop:plbd-steiner-step use that $y$ is the Santaló point of $\operatorname{St}_u K$, and where does it use that $z$ halves the polar?
:::
