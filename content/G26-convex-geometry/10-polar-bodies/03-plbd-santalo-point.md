---
title: The Santaló point
---

## The polar volume as a function of the centre

Let $K$ be a convex body with interior points. For $z \in \operatorname{int} K$ the body $K - z$ has $0$ in its interior, and by part 2 of @prop:cbod-support-rules, $h_{K - z}(u) = h_K(u) - \langle z, u \rangle$. So part 4 of @prop:plbd-radial gives
$$ \Phi_K(z) = \operatorname{vol}((K - z)^\circ) = \frac1n \int_{S^{n-1}} \big( h_K(u) - \langle z, u \rangle \big)^{-n} \, d\sigma(u) . $$ {#eq:plbd-phi}
The square in @eq:plbd-square has $\Phi_Q(a, b) = 2/((1 - a^2)(1 - b^2))$. This function is convex, it tends to infinity at the boundary, and it is least at the centre. We show that each body behaves in this way.

First a fact on the sphere. Near a point $u_0$ the function $|u - u_0|^{-n}$ is too large to be integrable, because the sphere has only dimension $n - 1$.

::: lemma lem:plbd-divergent (A divergent integral on the sphere) {lean="none: Mathlib has no surface measure on the sphere in this form"}
Let $u_0 \in S^{n-1}$ and let $N \subseteq S^{n-1}$ contain all $u$ with $|u - u_0| < \varepsilon$, for some $\varepsilon > 0$. Then $\int_N |u - u_0|^{-n} \, d\sigma(u) = \infty$.
:::

::: proof
For $n = 1$ the sphere is $\{1, -1\}$, the measure $\sigma$ counts points, and the integrand is $\infty$ at $u_0$. Let $n \ge 2$ and $f(u) = |u - u_0|^{-n}$ for $u \in N$, $f(u) = 0$ otherwise. By @thm:cvar-polar, applied to $f(x/|x|)$ on the shell $\frac12 \le |x| \le 1$,
$$ \int_{1/2 \le |x| \le 1} f \Big( \frac{x}{|x|} \Big) \, dx = \frac{1 - 2^{-n}}{n} \int_N |u - u_0|^{-n} \, d\sigma(u) . $$
For $x$ in the shell, $1 - |x| = |u_0| - |x| \le |x - u_0|$, so $|x/|x| - u_0| \le (1 - |x|) + |x - u_0| \le 2|x - u_0|$. Let $r = \min(\frac12, \frac{\varepsilon}{2})$ and let $\Gamma$ be the set of $w$ with $0 < |w| < r$ and $\langle w, u_0 \rangle \le -|w|/2$. For $w \in \Gamma$ the point $x = u_0 + w$ has $|x|^2 = 1 + 2\langle w, u_0 \rangle + |w|^2 \le 1 - |w| + |w|^2 \le 1$ and $|x| \ge \frac12$. Also $|x/|x| - u_0| \le 2|w| < \varepsilon$, so $f(x/|x|) \ge 2^{-n} |w|^{-n}$. With @thm:cvar-polar once more,
$$ \int_{1/2 \le |x| \le 1} f \Big( \frac{x}{|x|} \Big) \, dx \ge 2^{-n} \int_\Gamma |w|^{-n} \, dw = 2^{-n} \sigma(A) \int_0^r \frac{dt}{t} = \infty , $$
where $A$ is the set of $v \in S^{n-1}$ with $\langle v, u_0 \rangle \le -\frac12$. The cone over $A$ contains a ball, so $\sigma(A) > 0$ by @def:cvar-surface-measure.
:::

## Existence and uniqueness

The main theorem of this section has a long proof. Here is the plan.

- For each $u$ the integrand of @eq:plbd-phi is a convex function of $z$, and it is strictly convex on lines that are not parallel to $u^\perp$.
- Near the boundary the integrand is large on a neighbourhood of a normal, and @lem:plbd-divergent with Fatou's lemma gives $\Phi_K \to \infty$.
- A continuous function that tends to infinity at the boundary has a least value, and strict convexity makes it unique.
- The derivative under the integral sign is a moment of the polar body.

::: theorem thm:plbd-santalo-point (The Santaló point) {lean="none: Mathlib has no Santaló point"}
Let $K \subseteq \mathbb{R}^n$ be a convex body with interior points. Then:

1. $\Phi_K$ is strictly convex and continuously differentiable on $\operatorname{int} K$, with
$$ \nabla \Phi_K(z) = \int_{S^{n-1}} u \, \big( h_K(u) - \langle z, u \rangle \big)^{-n-1} \, d\sigma(u) . $$

2. If $z_j \in \operatorname{int} K$ and $z_j \to z_0 \in \partial K$, then $\Phi_K(z_j) \to \infty$.

3. $\Phi_K$ has exactly one least point in $\operatorname{int} K$.
4. For $z \in \operatorname{int} K$, $\int_{(K - z)^\circ} y \, dy = \nabla \Phi_K(z)/(n + 1)$. So the least point is the only $z \in \operatorname{int} K$ for which $(K - z)^\circ$ has its centroid at $0$.
5. Let $T x = Ax + b$ with an invertible matrix $A$. Then $\Phi_{TK}(Tz) = |\det A|^{-1} \Phi_K(z)$ for $z \in \operatorname{int} K$, and $T$ maps the least point of $\Phi_K$ to the least point of $\Phi_{TK}$.
:::

::: proof
Write $g(z, u) = h_K(u) - \langle z, u \rangle$. If $z \in \operatorname{int} K$ and $z + \delta B \subseteq K$, then $h_K(u) \ge \langle z + \delta u, u \rangle$, so $g(z, u) \ge \delta$ for all $u \in S^{n-1}$. Let $C \subseteq \operatorname{int} K$ be compact. The function $g$ is continuous and positive on the compact set $C \times S^{n-1}$, so $g \ge \delta_C > 0$ there.

Part 1. Let $z \ne z'$ in $\operatorname{int} K$, $w = z' - z$ and $0 < t < 1$. For fixed $u$ the function $t \mapsto g(z + tw, u)$ is affine and positive, and $s \mapsto s^{-n}$ is convex and decreasing on $(0, \infty)$. So $g(z + tw, u)^{-n} \le (1 - t) g(z, u)^{-n} + t g(z', u)^{-n}$, with strict inequality if $\langle w, u \rangle \ne 0$, since $s^{-n}$ is strictly convex. The $u$ with $\langle w, u \rangle = 0$ form a set whose cone lies in a hyperplane, so this set has $\sigma$-measure $0$. Integration gives $\Phi_K(z + tw) < (1 - t)\Phi_K(z) + t\Phi_K(z')$. The derivative of $\frac1n g(z, u)^{-n}$ with respect to $z_i$ is $u_i g(z, u)^{-n-1}$. On a compact ball $C \subseteq \operatorname{int} K$ it is bounded by $\delta_C^{-n-1}$, and $\sigma$ is finite. So @thm:mct-parameter-derivative gives the formula for $\nabla \Phi_K$, and @thm:mct-dominated shows that the partial derivatives are continuous.

Part 2. Let $u_0$ be an outer unit normal of $K$ at $z_0$, so $h_K(u_0) = \langle z_0, u_0 \rangle$. It exists by part 2 of @thm:cvxh-separation, applied to $\{z_0\}$ and $\operatorname{int} K$. Let $K \subseteq RB$. Since $h_K$ is sublinear and $h_K \le R$ on $S^{n-1}$,
$$ g(z_0, u) = \big( h_K(u) - h_K(u_0) \big) + \langle z_0, u_0 - u \rangle \le h_K(u - u_0) + R|u - u_0| \le 2R |u - u_0| . $$
For each $u$, $g(z_j, u)^{-n} \to g(z_0, u)^{-n}$, with the value $\infty$ where $g(z_0, u) = 0$. By Fatou's lemma (@thm:mct-fatou) and @lem:plbd-divergent with $N = S^{n-1}$,
$$ \liminf_j \Phi_K(z_j) \ge \frac1n \int_{S^{n-1}} g(z_0, u)^{-n} \, d\sigma(u) \ge \frac{1}{n (2R)^n} \int_{S^{n-1}} |u - u_0|^{-n} \, d\sigma(u) = \infty . $$

Part 3. Fix $z_1 \in \operatorname{int} K$ and let $L$ be the set of $z \in \operatorname{int} K$ with $\Phi_K(z) \le \Phi_K(z_1)$. A limit of points of $L$ lies in $K$, and by part 2 it is not on $\partial K$. So it lies in $\operatorname{int} K$, and by continuity it lies in $L$. Thus $L$ is closed and bounded, so compact, and the continuous function $\Phi_K$ has a least point on $L$. This is a least point on all of $\operatorname{int} K$. If $z \ne z'$ were two least points, then part 1 would give a smaller value at $(z + z')/2$.

Part 4. The radial function of $(K - z)^\circ$ is $1/g(z, \cdot)$ by part 2 of @prop:plbd-radial. With @thm:cvar-polar,
$$ \int_{(K - z)^\circ} y \, dy = \int_{S^{n-1}} \int_0^{1/g(z, u)} r u \, r^{n-1} \, dr \, d\sigma(u) = \frac{1}{n + 1} \int_{S^{n-1}} u \, g(z, u)^{-n-1} \, d\sigma(u) . $$
A differentiable convex function on an open convex set has its least value exactly at the points where its gradient is $0$ (@thm:convex-critical-global). So the least point is the only zero of $\nabla \Phi_K$.

Part 5. $TK - Tz = A(K - z)$, so @prop:plbd-polar-rules gives $(TK - Tz)^\circ = (A^{\mathsf T})^{-1} (K - z)^\circ$, of volume $|\det A|^{-1} \Phi_K(z)$. Since $T$ maps $\operatorname{int} K$ onto $\operatorname{int} TK$, it maps the least point to the least point.
:::

::: definition def:plbd-santalo-point (Santaló point and volume product) {lean="none: Mathlib has no Santaló point"}
Let $K$ be a convex body with interior points. The least point of $\Phi_K$ is the **Santaló point** $s(K)$ of $K$. We write $M(K) = \Phi_K(s(K))$ for the least volume of a polar $(K - z)^\circ$, and
$$ \mathcal{P}(K) = \operatorname{vol}(K) \, M(K) $$
for the **volume product** of $K$.
:::

By part 5 of @thm:plbd-santalo-point, $s(TK) = T s(K)$ and $\mathcal{P}(TK) = \mathcal{P}(K)$ for each invertible affine map $T$. If $K = -K$, then part 5 with $T = -I$ gives $\Phi_K(-z) = \Phi_K(z)$. So $-s(K)$ is also a least point, and $s(K) = 0$. Thus $\mathcal{P}(K) = \operatorname{vol}(K) \operatorname{vol}(K^\circ)$ for bodies with $K = -K$, as for the polygons of @sec:plbd-opening.

## Examples

::: example ex:plbd-triangle (The Santaló point of a triangle)
Let $T$ be the regular triangle with its centroid at $0$, and let $R$ be the rotation by $2\pi/3$. Then $RT = T$, so $R s(T) = s(RT) = s(T)$, and the only fixed point of $R$ is $0$. So $s(T) = 0$. Each triangle is an affine image of $T$, and affine maps send centroids to centroids. So the Santaló point of each triangle is its centroid, and its volume product is the value $6.75$ of $P_3$ in @eq:plbd-polygons. @fig:plbd-santalo shows the level lines of $\Phi_T$. They are closed convex curves around the centroid, and they crowd together near the edges.
:::

::: figure fig:plbd-santalo {fig=g26-plbd-santalo width=0.6}
Level lines of $\Phi_T(z) = \operatorname{vol}((T - z)^\circ)$ for the triangle $T$ with the vertices $(0, 0)$, $(1, 0)$ and $(0, 1)$. The least value $13.5$ is at the centroid $(\frac13, \frac13)$, which is marked by a dot.
:::

The same argument with the permutations of the vertices shows that the Santaló point of a simplex in $\mathbb{R}^n$ is its centroid. For a body with less symmetry the Santaló point and the centroid differ.

::: example ex:plbd-half-disc (The half-disc)
Let $H = \{ x \in B : x_2 \ge 0 \}$ in the plane. The reflection $x_1 \mapsto -x_1$ keeps $H$, so as above $s(H) = (0, t)$ for some $t \in (0, 1)$. For $u = (\cos \theta, \sin \theta)$ we have $h_H(u) = 1$ for $0 \le \theta \le \pi$ and $h_H(u) = |\cos \theta|$ for $\pi < \theta < 2\pi$. By part 1 of @thm:plbd-santalo-point, $t$ is the zero of
$$ \frac{\partial \Phi_H}{\partial z_2}(0, t) = \int_0^{2\pi} \sin \theta \, \big( h_H(u) - t \sin \theta \big)^{-3} \, d\theta . $$
This function of $t$ increases by part 1. A program finds the zero by bisection: $t = 0.391641$. The centroid of $H$ is at the height $4/(3\pi) = 0.424413$, so the two points differ. The polar $(H - s(H))^\circ$ has the area $5.548998$, and $\mathcal{P}(H) = \frac{\pi}{2} \cdot 5.548998 = 8.716346$.
:::

::: check chk:plbd-santalo-point

1. Use @eq:plbd-square to find $\nabla \Phi_Q$ for $Q = [-1, 1]^2$, and check that it is $0$ only at the centre.
2. Let $K = [-1, 2]$ in $\mathbb{R}$. Find $\Phi_K(z)$ for $-1 < z < 2$, its least point and $\mathcal{P}(K)$.
3. Why does part 4 of @thm:plbd-santalo-point give a second proof that $s(K) = 0$ when $K = -K$?
:::
