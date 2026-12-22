---
title: First consequences
---

## Which manifolds are complete

A compact manifold is complete. If it is connected, each two of its points are joined by a shortest geodesic. The next result covers many manifolds that are not compact.

::: proposition prop:hori-homogeneous (Homogeneous manifolds)
Each homogeneous Riemannian manifold $M$ is complete.
:::

::: proof
Let $p \in M$. There is an $\varepsilon > 0$ such that $\exp_p$ is defined on $B_{2\varepsilon}(0) \subset T_pM$. An isometry $\varphi$ with $\varphi(p) = q$ maps geodesics to geodesics, so $\exp_q$ is defined on $B_{2\varepsilon}(0) \subset T_qM$, with the same $\varepsilon$ for each $q$. Hence a geodesic of unit speed that is defined at a time $t$ is defined up to the time $t + \varepsilon$ and back to $t - \varepsilon$. So its largest interval has no finite end.
:::

A left-invariant metric makes a Lie group homogeneous, so it is complete.

::: proposition prop:hori-submanifold (Closed submanifolds)
Let $M$ be a complete Riemannian manifold, and let $N \subseteq M$ be an embedded submanifold that is a closed subset. Then $N$ with the induced metric is complete.
:::

::: proof
A component of $N$ is closed in $N$, so it is closed in $M$. Hence we may take $N$ and $M$ connected. A curve in $N$ is a curve in $M$ of the same length, so $d_M \le d_N$ on $N$. Let $(x_k)$ be a Cauchy sequence for $d_N$. It is one for $d_M$, so it has a limit $x \in M$. Since $N$ is closed, $x \in N$. The topology of $N$ is the one that $M$ induces, and $d_N$ gives it (@thm:tlie-distance-metrizes). So $d_N(x_k, x) \to 0$. By @thm:hori-hopf-rinow $N$ is complete.
:::

So each closed surface in $\mathbb{R}^3$ is complete, for example a paraboloid or a hyperboloid. The converse fails (@exr:hori-closed-subset).

The next test does not need the geodesics. A curve $c \colon [0, \infty) \to M$ leaves each compact set if for each compact $K \subseteq M$ there is a time $T$ with $c(t) \notin K$ for $t \ge T$.

::: proposition prop:hori-divergent (Curves that leave each compact set)
A connected Riemannian manifold $M$ is complete exactly if each piecewise smooth curve $c \colon [0, \infty) \to M$ that leaves each compact set has infinite length.
:::

The idea is that a curve of finite length stays in a closed ball. In the other direction, a geodesic that stops leaves each compact set, and it has finite length. @exr:hori-divergent asks for the details.

## Compact Lie groups

::: corollary cor:hori-group-exp (The exponential map of a compact group)
Let $G$ be a compact connected Lie group. Then $\exp \colon T_eG \to G$ is onto: each element lies on a one-parameter group.
:::

::: proof
By @prop:rmet-biinvariant $G$ has a bi-invariant metric. By @prop:rgeo-lie-group its geodesics through $e$ are the curves $t \mapsto \exp(tX)$. Since $G$ is compact, the metric is complete. By @thm:hori-hopf-rinow each $g \in G$ lies on a geodesic through $e$, so $g = \exp(X)$ for some $X$.
:::

::: example ex:hori-sl2 (The group SL(2, R))
Each left-invariant metric on $SL(2, \mathbb{R})$ is complete by @prop:hori-homogeneous. So each element lies on a geodesic through the unit $1$. But the exponential map of the group is not onto (@prop:lgp-sl2-not-onto). Let
$$ g = \begin{pmatrix} -2 & 0 \\ 0 & -\frac12 \end{pmatrix} , $$
and suppose that $g = \exp(X)$. Then $h = \exp(\frac12 X)$ is a real matrix with $h^2 = g$. It commutes with $g$, and $g$ is diagonal with two different eigenvalues, so $h$ is diagonal. Its first entry $a$ satisfies $a^2 = -2$, which is not possible.

So for no left-invariant metric all geodesics through $1$ are one-parameter groups. In particular no metric on this group is bi-invariant, which agrees with @exr:rmet-sl2.
:::

## A factor that makes a metric complete

A factor $e^{2u}$ in front of the metric can move the missing points to infinity. In @ex:hori-powers the factor $1/y^2$ does this on the lower side of the flat half-plane.

::: theorem thm:hori-nomizu-ozeki (Nomizu and Ozeki)
Let $(M, g)$ be a connected Riemannian manifold.

1. There is a smooth function $f > 0$ on $M$ such that $f^2 g$ is complete.
2. There is a smooth function $f > 0$ on $M$ such that the distance of $f^2 g$ is bounded.
:::

::: proof
For a continuous function $\kappa > 0$ on $M$ there is a smooth function $f > \kappa$. Take a partition of unity $(\psi_i)$ with compact supports (@thm:pou-partition-exists), constants $c_i > \max_{\operatorname{supp} \psi_i} \kappa$, and $f = \sum_i c_i \psi_i$.

*Part 1.* If $g$ is complete, take $f = 1$. Let $g$ not be complete. For $p \in M$ let $\rho(p)$ be the supremum of all $r > 0$ such that $\bar{B}_r(p)$ is compact. It is positive, since small closed balls are compact. It is finite: otherwise all closed balls around $p$ are compact, so each closed bounded set is compact, and $g$ is complete.

The function $\rho$ satisfies $|\rho(p) - \rho(q)| \le d(p, q)$. In fact, if $0 < r < \rho(p) - d(p, q)$, then $\bar{B}_r(q)$ is a closed subset of $\bar{B}_{r + d(p, q)}(p)$, which is compact. So $\rho(q) \ge \rho(p) - d(p, q)$. Hence $\rho$ is continuous, but it can have corners. Choose a smooth $f > 1/\rho$, and let $d'$ be the distance of $g' = f^2 g$. We claim that
$$ d'(p, q) < \tfrac13 \quad \Longrightarrow \quad d(p, q) < \tfrac12 \rho(p) . $$ {#eq:hori-third}
Let $c$ be a curve from $p$ with the $g$-length $\ell = \frac12 \rho(p)$. On $c$ we have $\rho \le \rho(p) + \ell = \frac32 \rho(p)$, so $f > \frac{2}{3\rho(p)}$. Thus the $g'$-length of $c$ is more than $\frac{2}{3\rho(p)} \cdot \frac{\rho(p)}{2} = \frac13$. A curve whose $g$-length is larger than $\ell$ has a part like this. So a curve from $p$ to $q$ with a $g'$-length less than $\frac13$ has a $g$-length less than $\frac12\rho(p)$. This proves @eq:hori-third.

Let $(x_k)$ be a Cauchy sequence for $d'$. There is an $m$ with $d'(x_m, x_k) < \frac13$ for all $k \ge m$. By @eq:hori-third these $x_k$ lie in the closed $g$-ball around $x_m$ of the radius $\frac12\rho(x_m)$, which is compact. So a subsequence converges, and $(x_k)$ converges. Both distances give the topology of $M$, so this holds for $d'$ too. By @thm:hori-hopf-rinow $g'$ is complete.

*Part 2.* By part 1 we may take $g$ complete, since the product of two factors is a factor. Fix $p \in M$, and choose a smooth function $h$ with $h(x) > d(p, x)$ for all $x$. Let $f = e^{-h}$. For $x \in M$ let $\gamma \colon [0, r] \to M$ be a shortest $g$-geodesic of unit speed from $p$ to $x$. Then $d(p, \gamma(t)) = t$, so the length of $\gamma$ for $f^2 g$ is
$$ \int_0^r e^{-h(\gamma(t))} \, dt \le \int_0^r e^{-t} \, dt < 1 . $$ {#eq:hori-bounded}
So each two points have a distance less than $2$ for $f^2 g$.
:::

::: figure fig:hori-conformal {fig=g8-hori-conformal width=1.0}
The unit disc with two metrics. A dot marks each length $1$ on the eight rays from the centre. (a) The metric of the plane. The first dot would lie on the boundary, so each ray stops after the length $1$. The circle has the radius $\frac12$. (b) The metric $4|dx|^2/(1 - |x|^2)^2$, with the circles at the distances $1$, $2$, $3$ and $4$ from the centre. Each ray has infinite length.
:::

::: example ex:hori-bounded (A bounded metric on the plane)
On $\mathbb{R}^2$ let $g = |dx|^2/(1 + |x|^2)^2$. A ray from $0$ has the length $\int_0^\infty \frac{ds}{1 + s^2} = \frac{\pi}{2}$. So each two points have a distance less than $\pi$, and $g$ is not complete: the ray is a geodesic that stops after the time $\frac{\pi}{2}$. By @prop:tlie-round-metric, $4g$ is the round metric of the unit sphere in the stereographic chart. So $(\mathbb{R}^2, g)$ is the sphere of radius $\frac12$ without one point, and the largest distances are in fact at most $\frac{\pi}{2}$. The point at infinity is the missing point.
:::

::: check chk:hori-consequences
1. Is $\mathbb{R}^n \setminus \{0\}$ homogeneous with the metric $|dx|^2/|x|^2$? Is it complete?
2. Let $M$ be compact and $g$ a metric on $M$. Which metrics $f^2 g$ are complete?
3. What are $\rho$ and a factor $f$ with $f > 1/\rho$ for the flat half-plane $y > 0$?
:::
