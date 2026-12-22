---
title: Rays, lines and closed geodesics
---

## Rays

::: definition def:hori-ray (Ray and line)
Let $M$ be a connected Riemannian manifold. A **geodesic ray** is a geodesic $\gamma \colon [0, \infty) \to M$ of unit speed that is shortest between any two of its points: $d(\gamma(s), \gamma(t)) = |s - t|$ for all $s, t \ge 0$. A **geodesic line** is a geodesic $\gamma \colon \mathbb{R} \to M$ with the same property for all $s, t \in \mathbb{R}$.
:::

In $\mathbb{R}^n$ and $\mathbb{H}^n$ each geodesic of unit speed is a line. On the cylinder $S^1 \times \mathbb{R}$ a geodesic that turns around the cylinder is not a ray, since after half a turn the other side is shorter. The generators $\{\theta\} \times \mathbb{R}$ are lines. A compact manifold has no ray, because its distance is bounded.

::: proposition prop:hori-ray (Rays exist)
Let $M$ be complete, connected and not compact. Then a ray starts at each point $p \in M$.
:::

::: proof
By @thm:hori-hopf-rinow (b), $M$ is not bounded. So there are points $q_k$ with $r_k = d(p, q_k) \to \infty$. Let $t \mapsto \exp_p(tv_k)$, $0 \le t \le r_k$, with $|v_k| = 1$ be a shortest geodesic from $p$ to $q_k$. The unit sphere of $T_pM$ is compact. So we may pass to a subsequence with $v_k \to v$. Let $s, t \ge 0$. For large $k$ we have $r_k \ge s, t$, so $d(\exp_p(sv_k), \exp_p(tv_k)) = |s - t|$. The map $\exp_p$ and the distance are continuous. Hence $d(\exp_p(sv), \exp_p(tv)) = |s - t|$, and $t \mapsto \exp_p(tv)$ is a ray.
:::

A line does not have to exist. The manifold has one if it has two ends (@exr:hori-line).

## Closed geodesics

::: definition def:hori-closed-geodesic (Closed geodesic)
A **closed geodesic** is a geodesic $\gamma \colon \mathbb{R} \to M$ that is not constant and has a period $T > 0$: $\gamma(t + T) = \gamma(t)$ for all $t$. Its length is the length over the smallest period.
:::

A closed geodesic has no corner at the point $\gamma(0) = \gamma(T)$. A geodesic loop, which only returns to its start, can have one.

A loop is a continuous map $c \colon [0, 1] \to M$ with $c(0) = c(1)$. Two loops are freely homotopic if there is a homotopy between them that consists of loops. The base point may move. The classes are the free homotopy classes. A class is trivial if it contains a constant loop.

::: lemma lem:hori-near-loops (Loops that are close)
Let $M$ be a compact connected Riemannian manifold. There is a $\delta > 0$ with the following properties.

1. For $d(x, y) < \delta$ there is exactly one shortest geodesic $[0, 1] \to M$ from $x$ to $y$, and its velocity $V(x, y) \in T_xM$ at $x$ is a smooth function of $(x, y)$.
2. If the loops $c_0, c_1$ satisfy $d(c_0(t), c_1(t)) < \delta$ for all $t$, they are freely homotopic. A loop of a length less than $\delta$ is in the trivial class.
:::

::: proof
Cover $M$ by the sets $W$ of @lem:rgeo-uniformly-normal. The compact space $M$ has a Lebesgue number $\delta$ for this cover: two points with $d(x, y) < \delta$ lie in one $W$. By @thm:rgeo-locally-shortest there is one shortest geodesic from $x$ to $y$, and it is $\exp_x(tv)$ with the vector $v$ of the lemma. This proves 1. For 2 the homotopy is $H(s, t) = \exp_{c_0(t)}(s \, V(c_0(t), c_1(t)))$. It is continuous, and each $H(s, \cdot)$ is a loop. A loop $c$ of a length less than $\delta$ has $d(c(t), c(0)) < \delta$ for all $t$, so it is homotopic to a constant loop.
:::

::: theorem thm:hori-closed-geodesic (Shortest loops of a class)
Let $M$ be a compact connected Riemannian manifold, and let $\mathcal{C}$ be a free homotopy class of loops that is not trivial. Then $\mathcal{C}$ contains a loop of least length. With constant speed it is a closed geodesic.
:::

::: proof
*Plan: a sequence of loops whose lengths go to the infimum has a limit by Ascoli's theorem. The limit is in the class, and a corner would allow a shorter loop.*

Take $\delta$ from @lem:hori-near-loops, and let $\ell$ be the infimum of the lengths of the loops of $\mathcal{C}$.

*Broken geodesics.* Let $c \in \mathcal{C}$. Choose a partition such that the image of each part $[t_{i-1}, t_i]$ has a diameter less than $\frac{\delta}{2}$. Replace each part by the shortest geodesic between its ends. The new loop is closer than $\delta$ to $c$, so it is in $\mathcal{C}$. It is not longer than $c$. So $\ell$ is finite, and there are broken geodesics $c_k \in \mathcal{C}$ of constant speed $\ell_k \to \ell$. By @lem:hori-near-loops, $\ell \ge \delta > 0$. We may take $\ell_k \le \ell + 1$.

*A limit.* By @prop:pou-compact-embedding there is an embedding $\iota \colon M \to \mathbb{R}^N$. The continuous function $|d\iota(v)|$ has a maximum $\Lambda$ on the unit vectors of the compact $M$. So $|\iota(x) - \iota(y)| \le \Lambda \, d(x, y)$, as the lengths of curves show. Thus
$$ |\iota(c_k(s)) - \iota(c_k(t))| \le \Lambda \, d(c_k(s), c_k(t)) \le \Lambda(\ell + 1) |s - t| . $$ {#eq:hori-equicontinuous}
The maps $\iota \circ c_k \colon [0, 1] \to \mathbb{R}^N$ are equicontinuous and bounded. By @thm:fsp-ascoli and @prop:fsp-comparison a subsequence converges uniformly. The limit has values in the compact set $\iota(M)$. The inverse map $\iota(M) \to M$ is uniformly continuous for the distance $d$, since $\iota(M)$ is compact. So there is a loop $c$ in $M$ such that $d(c_k(t), c(t)) \to 0$ uniformly in $t$.

By @lem:hori-near-loops $c$ is freely homotopic to $c_k$ for large $k$, so $c \in \mathcal{C}$. By @lem:hori-semicontinuous $L(c) \le \ell$, so $L(c) = \ell$. The limit of $d(c_k(s), c_k(t)) \le \ell_k |s - t|$ is $d(c(s), c(t)) \le \ell |s - t|$.

*No corners.* Extend $c$ to $\mathbb{R}$ with the period $1$. The last inequality still holds. Let $s < t$ with $\ell(t - s) < \frac{\delta}{2}$. We claim that $d(c(s), c(t)) = \ell(t - s)$. If not, replace $c$ on $[s, t]$ by the shortest geodesic from $c(s)$ to $c(t)$, and let $c'$ be the new loop, from $s$ to $s + 1$. On $[s, t]$ both loops stay closer than $\frac{\delta}{2}$ to $c(s)$, so $c'$ is freely homotopic to $c$. The part of $c$ on $[t, s + 1]$ has at most the length $\ell(1 - (t - s))$. So $L(c') < \ell(t - s) + \ell(1 - (t - s)) = \ell$, which contradicts the choice of $\ell$. This proves the claim, and by @lem:hori-metric-geodesic $c$ is a geodesic on $\mathbb{R}$. It has the period $1$ and the speed $\ell > 0$.
:::

The base point has no special role in the last step, since $s$ can be any time. This is why the limit has no corner there.

::: example ex:hori-torus-classes (Flat tori)
A loop in $\mathbb{R}^2/\mathbb{Z}^2$ lifts to a curve in $\mathbb{R}^2$ from $x$ to $x + (a, b)$ with $(a, b) \in \mathbb{Z}^2$. A homotopy of loops lifts too, so $(a, b)$ does not change, and it determines the class. The curve has a length of at least $\sqrt{a^2 + b^2}$, with equality for the segment. So the shortest loops of the class $(1, 2)$ are the segments with the direction $(1, 2)$, and their length is $\sqrt5$. @fig:hori-classes shows six classes. Through each point goes one loop of this length, so the shortest loop is not unique.
:::

::: figure fig:hori-classes {fig=g8-hori-classes width=1.0}
A shortest loop of six classes $(a, b)$ on the square torus, drawn in the unit square with opposite sides glued. The lengths are $\sqrt{a^2 + b^2}$.
:::

::: example ex:hori-cylinder-geodesic (The hyperbolic cylinder)
A loop once around the cylinder $C_\lambda$ of @ex:hori-hyperbolic-cylinder lifts to a curve from $(s, \varphi)$ to $(s + \log\lambda, \varphi)$. By @eq:hori-cylinder its length is at least $\int |ds|/\sin\varphi \ge \log\lambda$. Equality holds only for $\varphi = \frac{\pi}{2}$. So this class has the shortest length $\log\lambda$, and the shortest loop is the image of the half-line $x = 0$.

There is no other closed geodesic, up to the parameter. Let $\tilde{\gamma}$ be a lift of a closed geodesic to $\mathbb{H}^2$. Then $\tilde{\gamma}(t + T) = \lambda^k \tilde{\gamma}(t)$ for some $k$, and $k \ne 0$, since $\mathbb{H}^2$ has no closed geodesic. So the image of $\tilde{\gamma}$ is invariant under $z \mapsto \lambda^k z$. A half-circle and a half-line $x = x_0 \ne 0$ are not, so it is the half-line $x = 0$.
:::

The surface $C_\lambda$ is not compact, and the shortest loop exists. In general it does not.

::: example ex:hori-horn (A class without a shortest loop)
Let $M = \mathbb{R} \times S^1$ with the metric $dr^2 + e^{-2r} d\theta^2$. It is complete by @exr:rgeo-cylinder. The circle at the height $r$ has the length $2\pi e^{-r}$, which goes to $0$ for $r \to \infty$. All these circles are in one class, which is not trivial. So the infimum of the lengths is $0$, and no loop of the class has the length $0$ (@fig:hori-horn). A sequence of loops with lengths going to the infimum slides to infinity.
:::

::: figure fig:hori-horn {fig=g8-hori-horn width=0.85}
The part $r \ge 0$ of the horn is the surface of revolution in $\mathbb{R}^3$ with the radius $e^{-r}$. The circles at $r = 0$, $0.5$, $1$, $1.5$ and $2$ are in one class. Their lengths are $6.28$, $3.81$, $2.31$, $1.40$ and $0.85$.
:::

::: check chk:hori-closed
1. Does the paraboloid $z = x^2 + y^2$ have a ray from its lowest point?
2. In which step of the proof of @thm:hori-closed-geodesic does the horn fail?
3. The class of the constant loops on $S^2$ is the only class. What does the theorem say about closed geodesics on $S^2$?
:::
