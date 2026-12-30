---
title: Solutions
---

## Check yourself

::: answer chk:anrs-opening
1. No. The image of a map on $[-1, 1]$ is connected, and it would contain $-1$ and $1$, but $\{ -1, 1 \}$ is not connected. Yes. Let $U = [-1, 0) \cup (0, 1]$ and $F(x) = x / |x|$.
2. Extend $g$ to a map $G \colon X \to \mathbb{R}$ by @thm:ury-tietze-unbounded, and put $F(x) = (\cos 2 \pi G(x), \sin 2 \pi G(x))$.
3. Extend the first coordinate with values in $[0, 1]$ and the second with values in $[-1, 2]$. Each closed interval works by the affine change of variable.
:::

::: answer chk:anrs-definitions
1. Yes. The map $t \mapsto t / (1 - t)$ is a homeomorphism of $[0, 1)$ onto $[0, \infty)$, so it suffices that $[0, \infty)$ is an AE, by the argument of @ex:anrs-two-retractions. A map $f \colon A \to [0, \infty)$ extends to $G \colon X \to \mathbb{R}$ by @thm:ury-tietze-unbounded, and $\max(G, 0)$ extends $f$ with values in $[0, \infty)$. The set $[0, 1)$ is not closed in $\mathbb{R}$, so G5's fact is no contradiction.
2. Let $Y' = \{ p, q \}$ be closed in $X$ and let $\delta = d(p, q) / 2$. The open balls $B(p, \delta)$ and $B(q, \delta)$ are disjoint. Their union $U$ is open, and the map that is $p$ on the first ball and $q$ on the second is continuous, since it is constant on each of two disjoint open sets. It is a retraction of $U$ onto $Y'$. With $X = [0, 1]$ and $Y' = \{ 0, 1 \}$ there is no retraction, since $[0, 1]$ is connected and $Y'$ is not.
3. The set $Y'$ is the set of the points $x$ with $r(x) = x$, and in a Hausdorff space this set is closed (@prop:htpy-retract-closed). So only closed copies can be retracts, and the definition asks only for them.
:::

::: answer chk:anrs-dugundji
1. The values lie in $\operatorname{conv} \{ -1, 1 \} = [-1, 1]$. In this case $a_x$ is $0$ or $1$, so $F(y)$ is a convex combination of $-1$ and $1$.
2. For $A = \emptyset$ the hull $\operatorname{conv} f(A)$ is empty, and no map from a nonempty $X$ takes values in it. The proof also needs points $a_x \in A$.
3. A closed set need not contain a nearest point. For $X = \mathbb{R}^2 \setminus \{ (0, 0) \}$, $A = \{ (t, 0) : t > 0 \} \cap X$ is closed in $X$, and the point $(-1, 0)$ has distance $1$ to $A$ with no point of $A$ at distance $1$.
:::
