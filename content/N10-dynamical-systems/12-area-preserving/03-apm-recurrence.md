---
title: Recurrence
---

In @fig:apm-area the disc of panel (a) turns about $(\pi, 0)$ and comes back close to where it started, while the disc of panel (b) is drawn out along the line through $(0, 0)$. On the torus the needle of panel (b) also returns, since it keeps its area and the torus has a finite area. Poincaré turned this into a theorem.

::: theorem thm:apm-recurrence (Poincaré's recurrence theorem)
Let $f \colon W \to \mathbb{R}^2$ keep area, let $D \subseteq W$ be compact and Jordan measurable with $f(D) \subseteq D$, and let $U \subseteq D$ be compact and Jordan measurable with $v(U) > 0$.

1. There are $n$ with $1 \le n \le v(D)/v(U)$ and $\mathbf{x} \in U$ with $f^n(\mathbf{x}) \in U$.
2. If $U$ has interior points, some $\mathbf{y} \in U$ has $f^n(\mathbf{y}) \in U$ for infinitely many $n$.
:::

::: proof
1. Let $N$ be the integer part of $v(D)/v(U)$. By @thm:change-of-variables the sets $U, f(U), \dots, f^N(U)$ are compact and Jordan measurable, and each has the area $v(U)$. They lie in $D$. If they were pairwise disjoint, @prop:volume-additive would give $v(D) \ge (N + 1) v(U) > v(D)$. So $f^i(U) \cap f^j(U)$ is not empty for some $0 \le i < j \le N$. Since $f^i$ is injective, $U \cap f^{j - i}(U)$ is not empty, and $n = j - i$ works.
2. Let $B_0 \subseteq U$ be a closed disc of positive radius. Suppose that a closed disc $B_k$ of positive radius has been found, for some $k \ge 0$. Let $B'_k$ be the closed disc with the same centre and half the radius. The map $g = f^{k+1}$ keeps area and maps $D$ into $D$, so part 1 for $g$ and $B'_k$ gives $\mathbf{x} \in B'_k$ and $n_k = (k + 1) j$, with $j \ge 1$, such that $f^{n_k}(\mathbf{x}) \in B'_k$. Both points lie inside $B_k$, so by continuity a closed disc $B_{k+1}$ about $\mathbf{x}$ of positive radius has $B_{k+1} \subseteq B_k$ and $f^{n_k}(B_{k+1}) \subseteq B_k$. The nested compact discs $B_k$ have a common point $\mathbf{y}$. For every $k$, $f^{n_k}(\mathbf{y}) \in B_k \subseteq U$, and $n_k \ge k + 1$, so the times $n_k$ are unbounded.
:::

The same proof works on the torus $\mathbb{S} \times \mathbb{S}$ with $D$ the whole torus, of area $4\pi^2$. So under $T_K$ every disc of the torus meets one of its images, whatever $K$ is, and some of its points come back to it again and again. The theorem says nothing about how long that takes for a single point, and nothing about the other points.

::: proposition prop:apm-no-attractor (No attractors)
An area-preserving map $f \colon W \to \mathbb{R}^2$ has no attracting fixed point (@def:orb-attracting-point).
:::

::: proof
Suppose that $\mathbf{p}$ is attracting, with a neighbourhood $U$ such that $f(U) \subseteq U$ and $f^n(\mathbf{x}) \to \mathbf{p}$ for every $\mathbf{x} \in U$. Let $B \subseteq U$ be the closed disc of radius $\rho > 0$ about $\mathbf{p}$. Every $\mathbf{x} \in B$ has some $n_{\mathbf{x}} \ge 1$ with $f^{n_{\mathbf{x}}}(\mathbf{x})$ in the open disc of radius $\rho/2$ about $\mathbf{p}$, and by continuity so does every point near $\mathbf{x}$. Finitely many of these neighbourhoods cover $B$, so there is an $N$ such that every orbit from $B$ comes back to $B$ within $N$ steps.

Let $D = B \cup f(B) \cup \dots \cup f^N(B)$, a compact Jordan measurable subset of $U$. An orbit from $B$ visits $B$ at times $0 = t_0 < t_1 < \cdots$ with gaps of at most $N$, so all its points lie in $D$, and $f(D) \subseteq D$. Let $E \subseteq B$ be the closed disc of radius $\rho/4$ about a point at the distance $3\rho/4$ from $\mathbf{p}$. By part 2 of @thm:apm-recurrence some $\mathbf{y} \in E$ has $f^n(\mathbf{y}) \in E$ for infinitely many $n$. But $E$ is closed and does not contain $\mathbf{p}$, so $f^n(\mathbf{y}) \not\to \mathbf{p}$.
:::

The same argument rules out attracting periodic orbits, by applying it to $f^n$. So a phase portrait of an area-preserving map has no sinks. Its orbits either stay on invariant curves, as in the loops of @fig:apm-opening, or wander and return, as in the sea.

::: remark rem:apm-elliptic-stability (Stability of elliptic points)
A fixed point $\mathbf{p}$ is stable if every neighbourhood of $\mathbf{p}$ contains a smaller one whose points stay in the first for ever. Near an elliptic point the derivative turns points by the angle $\beta$ of @prop:apm-trace, and the linear terms say nothing more. Stability holds if arbitrarily small invariant closed curves surround $\mathbf{p}$. Each such curve bounds a disc that $f$ maps onto itself, so orbits that start inside stay inside. Moser proved that such curves exist if $f$ is smooth enough and $e^{i\beta}$ is not a root of unity of order $3$ or $4$ [@moser1973]. He also needs a coefficient of the Taylor series of $f$, its twist, to be nonzero. This is a case of @thm:apm-kam. The loops about $(\pi, 0)$ in @fig:apm-opening are such curves.
:::

::: check chk:apm-recurrence
1. For the map $(x, y) \mapsto (x/2, y/2)$ of the closed unit disc and $U$ the annulus $\frac34 \le |\mathbf{x}| \le 1$, show that the conclusion of @thm:apm-recurrence fails. Which hypothesis fails?
2. Which hypothesis fails for the translation $(x, y) \mapsto (x + 1, y)$ of the plane?
3. Show directly that a linear map of the plane with determinant $1$ has no attracting fixed point.
:::
