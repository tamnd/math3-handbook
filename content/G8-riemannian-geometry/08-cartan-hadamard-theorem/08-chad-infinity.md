---
title: The sphere at infinity
---

In a Hadamard manifold each unit speed geodesic $c \colon [0, \infty) \to H$ is shortest between any two of its points, so it is a [[geodesic-ray|ray]]. Rays that stay together have the same end.

::: definition def:chad-boundary (Points at infinity)
Two rays $c, c'$ in $H$ are *asymptotic* if $d(c(t), c'(t))$ is bounded for $t \ge 0$. This is an equivalence relation. The set $H(\infty)$ of its classes is the **sphere at infinity** of $H$, and $c(\infty)$ is the class of $c$.
:::

In $\mathbb{R}^n$ the rays $t \mapsto x + tu$ and $t \mapsto x' + tu'$ are asymptotic exactly if $u = u'$. So a point at infinity is a direction.

::: proposition prop:chad-rays (One ray from each point)
Let $p \in H$ and $\xi \in H(\infty)$. There is exactly one ray from $p$ in the class $\xi$. If $c$ is a ray in $\xi$, then the ray $\sigma$ from $p$ has $d(\sigma(t), c(t)) \le d(p, c(0))$ for all $t \ge 0$.
:::

*Plan:* join $p$ to the points $c(s)$ and let $s \to \infty$. The cosine inequality shows that the directions converge.

::: proof
*At most one.* If $\sigma, \sigma'$ are asymptotic rays from $p$, then $d(\sigma(t), \sigma'(t))$ is convex, bounded, and $0$ at $t = 0$. A bounded convex function on $[0, \infty)$ does not increase, so it is $0$.

*Convergence.* Let $D = d(p, c(0))$, let $r_s = d(p, c(s))$, and let $v_s \in T_pH$ be the unit vector of the geodesic $\sigma_s$ from $p$ to $c(s)$. By the triangle inequality $|r_s - s| \le D$. Let $D < s < t$. The triangle $p, c(s), c(t)$ has the sides $r_s, r_t, t - s$. Since $2 \cos \gamma = 2 - |v_s - v_t|^2$ for the angle $\gamma$ of $v_s$ and $v_t$, @thm:chad-cosine gives $(t - s)^2 \ge (r_t - r_s)^2 + r_s r_t |v_s - v_t|^2$. Now $(t - s) - (r_t - r_s) \le 2D$, and $(t - s) + (r_t - r_s) \le 2(t - s)$. So
$$ |v_s - v_t|^2 \le \frac{4D(t - s)}{(s - D)(t - D)} \le \frac{4D}{s - D} . $$ {#eq:chad-cauchy}
Hence $v_s$ converges for $s \to \infty$ to a unit vector $v$. Let $\sigma(u) = \exp_p(uv)$.

*The class.* The geodesics $\tau \mapsto \sigma_s(r_s \tau)$ and $\tau \mapsto c(s\tau)$ on $[0, 1]$ have the distance $D$ at $\tau = 0$ and $0$ at $\tau = 1$. By @prop:chad-convex the distance is at most $D$ between. For $\tau = \frac{u}{s}$ this gives $d(\sigma_s(u), c(u)) \le D + u|1 - \frac{r_s}{s}| \le D + \frac{uD}{s}$. For $s \to \infty$ we get $d(\sigma(u), c(u)) \le D$.
:::

So for each $p$ the unit sphere $S_pH = \{v \in T_pH : |v| = 1\}$ maps bijectively to $H(\infty)$, by $v \mapsto$ the class of $t \mapsto \exp_p(tv)$. We give $H(\infty)$ the topology for which this is a homeomorphism.

::: proposition prop:chad-boundary-topology (The topology)
The topology of $H(\infty)$ does not depend on $p$. So $H(\infty)$ is homeomorphic to $S^{n-1}$, and each isometry of $H$ acts on it by a homeomorphism.
:::

::: proof
Let $p, q \in H$ and $D = d(p, q)$. For $v \in S_pH$ and $s > D$ let $h_s(v) \in S_qH$ be the unit vector at $q$ that points to $\exp_p(sv)$. It depends continuously on $v$. By @eq:chad-cauchy, with $t \to \infty$ and with $q$ in the place of $p$, its limit $h(v)$ has $|h_s(v) - h(v)|^2 \le \frac{4D}{s - D}$ for all $v$. So $h \colon S_pH \to S_qH$ is a uniform limit of continuous maps, and it is continuous. It is the change of the base point. Its inverse is the change from $q$ to $p$, which is continuous in the same way.

An isometry $\varphi$ takes asymptotic rays to asymptotic rays. With the base points $p$ and $\varphi(p)$ it acts on $H(\infty)$ as $d\varphi_p \colon S_pH \to S_{\varphi(p)}H$.
:::

In @fig:chad-infinity rays of one class have the same end.

::: figure fig:chad-infinity {fig=g8-chad-infinity width=1.0}
(a) Rays of $\mathbb{H}^2$ from five points in one class, with the points at the times $0, 1, 2, 3$. They tend to $\xi$. The dashed ray from $p$ tends to $\eta$. The ray from $p$ to $\xi$ and the ray that starts above it have at the times $0$ to $4$ the distances $2.28$, $0.99$, $0.38$, $0.14$ and $0.055$. (b) Asymptotic rays in the plane are parallel, with constant distance.
:::

::: proposition prop:chad-ball-model (Hyperbolic space)
In the ball model of $\mathbb{H}^n$ each ray $c$ converges in $\mathbb{R}^n$ to a point of the unit sphere $S^{n-1}$. Two rays are asymptotic exactly if they have the same limit, and $c(\infty) \mapsto \lim c(t)$ is a homeomorphism $\mathbb{H}^n(\infty) \to S^{n-1}$.
:::

::: proof
The rays from the centre $0$ of the ball are $\sigma(t) = \tanh(\frac{t}{2}) u$ with $|u| = 1$, and they tend to $u$. Let $c$ be a ray and $\sigma$ the asymptotic ray from $0$, with $d(\sigma(t), c(t)) \le D$. By @ex:rmet-hyperbolic-distance
$$ 2|\sigma(t) - c(t)|^2 = (\cosh d(\sigma(t), c(t)) - 1)(1 - |\sigma(t)|^2)(1 - |c(t)|^2) \le \cosh(D) \, (1 - |\sigma(t)|^2) \to 0 . $$
So $c(t) \to u$. Two rays are asymptotic exactly if they have the same $\sigma$, that is, the same $u$. For the base point $0$ the map $c(\infty) \mapsto u$ is the identity of $S^{n-1}$, up to the factor by which the metric at $0$ differs from the one of $\mathbb{R}^n$. So it is a homeomorphism.
:::

The action at infinity separates the isometries of @ex:chad-plane-isometries. In the half plane the points at infinity are $\mathbb{R} \cup \{\infty\}$. The map $z \mapsto 4z$ fixes two of them, $0$ and $\infty$, and $z \mapsto z + 1$ fixes only $\infty$. The map $z \mapsto -1/z$ fixes none. If the curvature is at most $-1$, two different points at infinity are the ends of one geodesic (@exr:chad-join). In the plane only opposite directions are the ends of a geodesic, and then of infinitely many.

::: check chk:chad-infinity
1. How do translations of $\mathbb{R}^n$ act on $\mathbb{R}^n(\infty)$?
2. How many points does $\mathbb{R}(\infty)$ have?
3. Let $\varphi$ be an axial isometry of $H$. Name two points of $H(\infty)$ that it fixes.
:::
