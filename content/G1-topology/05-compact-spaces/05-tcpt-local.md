---
title: Local compactness
---

The line $\mathbb{R}$ is not compact, but each point of it has the compact neighbourhood $[x - 1, x + 1]$. Many spaces of analysis are compact in this local sense.

::: definition def:tcpt-locally-compact (Locally compact space)
A topological space $X$ is **locally compact** when each point $x$ of $X$ has an open set $U$ and a compact set $K$ with $x \in U \subseteq K$.
:::

::: lean def:tcpt-locally-compact
:::

Each compact space is locally compact, with $K = X$. So are $\mathbb{R}^n$, each discrete space, and each open or closed subset of $\mathbb{R}^n$. The space $\mathbb{Q}$ is not locally compact. Suppose that $0 \in U \subseteq K$ with $U$ open and $K$ compact. Then $U$ contains a set $(-\varepsilon, \varepsilon) \cap \mathbb{Q}$. Take an irrational $\delta < \varepsilon$. The set $[-\delta, \delta] \cap \mathbb{Q}$ is closed in $\mathbb{Q}$ and lies in $K$, so it would be compact by @thm:tcpt-closed-subset. It is not: a sequence of its points that tends to $\delta$ in $\mathbb{R}$ has no subsequence that converges in it, against @thm:cpt-sequential-equivalence.

A locally compact Hausdorff space that is not compact lacks only a little. We add one point, called $\infty$, and let the neighbourhoods of $\infty$ be the complements of compact sets.

::: definition def:tcpt-one-point (One-point compactification)
Let $X$ be a topological space, and let $\infty$ be a point not in $X$. On $X^* = X \cup \{ \infty \}$, call a set open when it is an open set of $X$, or when it has the form $X^* \setminus K$ with $K$ a closed compact subset of $X$. The space $X^*$ is the **one-point compactification** of $X$.
:::

::: lean def:tcpt-one-point
:::

::: theorem thm:tcpt-one-point (The one-point compactification)
Let $X$ be a topological space.

1. The open sets of @def:tcpt-one-point form a topology on $X^*$. The space $X^*$ is compact, and $X$ is an open subspace of it.
2. If $X$ is a locally compact Hausdorff space, then $X^*$ is a Hausdorff space.
3. Let $X$ be a locally compact Hausdorff space, let $Y$ be a compact Hausdorff space, and let $p \in Y$. If $h \colon X \to Y \setminus \{ p \}$ is a homeomorphism, then $h$ and $\infty \mapsto p$ give a homeomorphism $X^* \to Y$.
:::

::: proof
1. The empty set and $X^* = X^* \setminus \varnothing$ are open. For two sets of the second kind, $(X^* \setminus K_1) \cap (X^* \setminus K_2) = X^* \setminus (K_1 \cup K_2)$, and a finite union of closed compact sets is closed and compact. For $U$ open in $X$ we have $U \cap (X^* \setminus K) = U \setminus K$, which is open in $X$. For unions, a union of open sets of $X$ is open in $X$. A union of sets $X^* \setminus K_i$ is $X^* \setminus \bigcap_i K_i$, and $\bigcap_i K_i$ is closed in each $K_i$, so compact by @thm:tcpt-closed-subset. Finally $(X^* \setminus K) \cup U = X^* \setminus (K \setminus U)$, and $K \setminus U$ is closed and compact. A union of open sets of both kinds reduces to these cases. The open sets of $X^*$ inside $X$ are the open sets of $X$, so $X$ is an open subspace. Given an open cover of $X^*$, one set $X^* \setminus K$ of it contains $\infty$, and finitely many more cover $K$.
2. Two points of $X$ lie in disjoint open sets of $X$. For $x \in X$ and $\infty$, take $U$ open and $K$ compact with $x \in U \subseteq K$. The set $K$ is closed by @thm:tcpt-compact-closed, so $U$ and $X^* \setminus K$ are disjoint open sets about $x$ and $\infty$.
3. Let $g \colon X^* \to Y$ be the bijection of the statement. A set $V \subseteq Y$ with $p \notin V$ is open in $Y$ exactly when it is open in $Y \setminus \{ p \}$, so exactly when $g^{-1}(V)$ is open in $X$. Let $p \in V$, and let $C = Y \setminus V$. If $V$ is open, then $C$ is closed in $Y$, so it is compact, and $g^{-1}(C) = h^{-1}(C)$ is a compact subset of $X$, closed since $X$ is a Hausdorff space. If $g^{-1}(C)$ is compact, then so is $C = h(g^{-1}(C))$, and it is closed in the Hausdorff space $Y$. So $V$ is open exactly when $g^{-1}(V) = X^* \setminus g^{-1}(C)$ is open, and $g$ is a homeomorphism.
:::

::: lean thm:tcpt-one-point
:::

When $X$ is compact, the set $X^* \setminus X = \{ \infty \}$ is open, and $\infty$ is an isolated point. So the construction is of interest only for spaces that are not compact. Then $X$ is dense in $X^*$, since each open set about $\infty$ meets $X$.

::: proposition prop:tcpt-sphere (Spheres)
For $n \ge 1$ the one-point compactification of $\mathbb{R}^n$ is homeomorphic to the sphere $S^n = \{ (u, v) \in \mathbb{R}^n \times \mathbb{R} : |u|^2 + v^2 = 1 \}$.
:::

::: proof
Let $N = (0, 1)$ be the north pole. The map $\sigma(u, v) = u / (1 - v)$ from $S^n \setminus \{ N \}$ to $\mathbb{R}^n$ is continuous. As in @prop:tmap-stereographic, which treats $n = 1$, a direct computation shows that it is a bijection, with the continuous inverse
$$ \tau(t) = \Big( \frac{2 t}{|t|^2 + 1}, \frac{|t|^2 - 1}{|t|^2 + 1} \Big) . $$
The sphere is closed and bounded in $\mathbb{R}^{n + 1}$, so it is compact and Hausdorff. Part 3 of @thm:tcpt-one-point applies to $\tau$.
:::

::: lean prop:tcpt-sphere
:::

@fig:tcpt-sphere shows the map for $n = 2$. Points of the plane far from $0$ go to points of the sphere near $N$, so the point at infinity goes to $N$. For $n = 2$ this is the Riemann sphere of complex analysis.

::: figure fig:tcpt-sphere {fig=g1-tcpt-sphere width=0.8}
Stereographic projection from the north pole $N$. The line from $N$ through a point $t$ of the plane meets the sphere in one more point $\tau(t)$. The circles of radius $1/2$, $1$ and $2$ about $0$ go to circles of the sphere that come closer to $N$.
:::

A second example is $\mathbb{N}$ with the discrete topology. Its compact sets are its finite sets, so the open sets about $\infty$ are the sets that hold $\infty$ and all but finitely many numbers. The subspace $L = \{ 1/n : n \ge 1 \} \cup \{ 0 \}$ of $\mathbb{R}$ is compact and Hausdorff, and $n \mapsto 1/(n + 1)$ is a homeomorphism from $\mathbb{N}$ onto $L \setminus \{ 0 \}$. By part 3 of the theorem, $\mathbb{N}^*$ is homeomorphic to $L$, as @fig:tcpt-onepoint-n shows.

::: figure fig:tcpt-onepoint-n {fig=g1-tcpt-onepoint-n width=0.9}
Top: the discrete space $\mathbb{N}$, with the point $\infty$ added at the right. Bottom: the subspace $\{ 1/n \} \cup \{ 0 \}$ of $\mathbb{R}$. The map $n \mapsto 1/(n + 1)$ and $\infty \mapsto 0$ is a homeomorphism; an open set about $\infty$ holds all but finitely many points.
:::

::: check chk:tcpt-local
1. Is $[0, 1) \cup \{ 2 \}$, as a subspace of $\mathbb{R}$, locally compact?
2. Describe the one-point compactification of $[0, 1)$.
3. Show that $\mathbb{N}^*$ is a Hausdorff space directly from @def:tcpt-one-point.
:::
