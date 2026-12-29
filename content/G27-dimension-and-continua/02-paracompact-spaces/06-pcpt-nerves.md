---
title: Nerves and canonical maps
---

A cover gives a simplicial complex, its nerve, and a partition of unity maps the space into that complex. This map carries questions about covers to questions about complexes.

::: definition def:pcpt-nerve (Nerve of a cover) {lean="none: Mathlib has no nerve of a cover; the tie waits for Math3/G27/Ch02Paracompact.lean"}
Let $\mathcal{U} = (U_s)_{s \in S}$ be a cover of a set $X$ by nonempty sets. The **nerve** $N(\mathcal{U})$ is the simplicial complex on $S$ (@def:shom-simplicial-complex) whose simplices are the finite nonempty sets $\sigma \subseteq S$ with $\bigcap_{s \in \sigma} U_s \neq \emptyset$.
:::

Each $U_s$ is nonempty, so each one point set $\{ s \}$ is a simplex. A nonempty subset of a simplex is a simplex, because fewer sets have a larger intersection.

::: example ex:pcpt-circle-nerve (Arcs of a circle)
Cover the circle $S^1$ by three open arcs $U_0, U_1, U_2$, each a little longer than a third of the circle. Each two arcs overlap, and no point lies in all three. The nerve has three vertices and three edges and no triangle, so its space is the boundary of a triangle, a circle again (@fig:pcpt-nerve shows the same cover thickened to an annulus). Two open arcs that cover $S^1$ give a single edge as nerve, and the loop is lost.
:::

::: figure fig:pcpt-nerve {fig=g27-pcpt-nerve width=0.9}
(a) An annulus, a thick circle, covered by three open bands. Each two bands meet and no point lies in all three, so the nerve is the boundary of a triangle. (b) Three discs with a common point, and their nerve, a full triangle.
:::

## The space of a complex

G5 puts the space of a finite complex in $\mathbb{R}^{m+1}$. A nerve can have infinitely many vertices, so we use functions on the vertex set.

::: definition def:pcpt-space (Space of a simplicial complex) {lean="none: Mathlib has no geometric realization of a simplicial complex with these two topologies; the tie waits for Math3/G27/Ch02Paracompact.lean"}
Let $\mathcal{K}$ be a simplicial complex on a set $V$. Its space $|\mathcal{K}|$ is the set of the functions $t \colon V \to [0, 1]$ whose carrier $\{ v : t_v > 0 \}$ is a simplex of $\mathcal{K}$ and whose values have sum $1$. For a simplex $\sigma$, the closed simplex $|\sigma|$ is the set of the $t \in |\mathcal{K}|$ with $t_v = 0$ for all $v \notin \sigma$.

1. The *metric topology* comes from the distance $d(t, t') = \sum_{v \in V} |t_v - t'_v|$. We write $|\mathcal{K}|_m$.
2. In the *weak topology* a set $A$ is closed when $A \cap |\sigma|$ is closed in $|\sigma|_m$ for each simplex $\sigma$. We write $|\mathcal{K}|_w$.
:::

The sum for $d$ has finitely many nonzero terms. Each coordinate $t \mapsto t_v$ is continuous on $|\mathcal{K}|_m$, since $|t_v - t'_v| \le d(t, t')$. If $\sigma$ has $n + 1$ vertices, then $|\sigma|_m$ is the standard simplex of $\mathbb{R}^{n+1}$ with the distance of the $\ell^1$ norm, so it is compact.

For $V = \{ 0, 1, \ldots, m \}$, the map $t \mapsto \sum_v t_v e_v$ is a bijection from $|\mathcal{K}|$ onto the space of G5, and $d$ becomes the distance of the $\ell^1$ norm on $\mathbb{R}^{m+1}$. All norms on $\mathbb{R}^{m+1}$ are equivalent, so $|\mathcal{K}|_m$ is the space of G5, the polyhedron of $\mathcal{K}$. The weak topology is the same here: if each $A \cap |\sigma|$ is closed, then $A$ is a finite union of compact sets, so $A$ is closed. For an infinite complex, the weak topology is the topology of a CW complex (@def:cw-complex), in which a set is closed when it meets the closure of each cell in a closed set [@hatcher2002, Appendix].

A set that is closed in $|\mathcal{K}|_m$ meets each $|\sigma|$ in a closed set, since $d$ restricts to the distance of $|\sigma|_m$. So the identity map $|\mathcal{K}|_w \to |\mathcal{K}|_m$ is continuous. Its inverse need not be. Take the edges $\{ 0, n \}$ for $n \ge 1$, and let $p_n$ have $t_0 = 1 - 1/n$ and $t_n = 1/n$. Then $p_n$ tends to the vertex $0$ in $|\mathcal{K}|_m$. The set of all $p_n$ meets each closed simplex in at most one point, so it is closed in $|\mathcal{K}|_w$.

## The canonical map

::: definition def:pcpt-canonical (Canonical map into the nerve) {lean="none: Mathlib has no nerve of a cover; the tie waits for Math3/G27/Ch02Paracompact.lean"}
Let $\mathcal{U} = (U_s)_{s \in S}$ be an open cover of a space $X$ by nonempty sets, and let $(\varphi_s)_{s \in S}$ be a partition of unity dominated by $\mathcal{U}$, with locally finite supports as in G1 (@thm:metz-partition). The **canonical map into the nerve** is the map $\varphi \colon X \to |N(\mathcal{U})|$ with $\varphi(x) = (\varphi_s(x))_{s \in S}$.
:::

The map is well defined. The supports are locally finite, so only finitely many values $\varphi_s(x)$ are positive. If $\varphi_s(x) > 0$, then $x \in \operatorname{supp} \varphi_s \subseteq U_s$. So $x$ lies in each $U_s$ with $s$ in the carrier of $\varphi(x)$, and the carrier is a simplex of the nerve. The coordinates have sum $1$.

::: example ex:pcpt-interval-canonical (Four intervals)
On $X = [0, 3]$, take $U_0 = [0, 1)$, $U_1 = (0, 2)$, $U_2 = (1, 3)$ and $U_3 = (2, 3]$. Only consecutive sets meet, so the nerve is the path with the edges $\{ 0, 1 \}$, $\{ 1, 2 \}$ and $\{ 2, 3 \}$. Let $h(x) = \min(1, \max(0, 3x - 1))$, which rises from $0$ at $1/3$ to $1$ at $2/3$. Put

$$ \begin{aligned} \varphi_0(x) &= 1 - h(x), & \varphi_1(x) &= h(x) - h(x - 1), \\ \varphi_2(x) &= h(x - 1) - h(x - 2), & \varphi_3(x) &= h(x - 2). \end{aligned} $$

The sum telescopes to $1$. The supports $[0, 2/3]$, $[1/3, 5/3]$, $[4/3, 8/3]$ and $[7/3, 3]$ lie in $U_0, U_1, U_2, U_3$. The canonical map sends $[0, 1/3]$ to the vertex $0$, sends $[1/3, 2/3]$ onto the edge $\{ 0, 1 \}$, rests at the vertex $1$ on $[2/3, 4/3]$, and so on (@fig:pcpt-canonical).
:::

::: figure fig:pcpt-canonical {fig=g27-pcpt-canonical width=0.9}
(a) The four functions $\varphi_0, \ldots, \varphi_3$ of the partition of unity on $[0, 3]$. (b) The nerve, a path with four vertices. The canonical map rests at each vertex on an interval and runs along each edge on an interval.
:::

::: theorem thm:pcpt-nerve-map (Canonical maps are continuous) {lean="none: Mathlib has no nerve of a cover; the tie waits for Math3/G27/Ch02Paracompact.lean"}
Let $\mathcal{U} = (U_s)_{s \in S}$ be an open cover of a space $X$ by nonempty sets, let $(\varphi_s)_{s \in S}$ be a partition of unity dominated by $\mathcal{U}$, and let $\varphi$ be the canonical map. Then:

1. $\varphi$ is continuous into $|N(\mathcal{U})|_m$;
2. $\varphi$ is continuous into $|N(\mathcal{U})|_w$;
3. $\varphi^{-1}(\operatorname{St} s) \subseteq U_s$ for each $s \in S$, where $\operatorname{St} s = \{ t : t_s > 0 \}$ is the open star of the vertex $s$ (@def:lef-star).

In particular, each open cover of a paracompact Hausdorff space by nonempty sets has a continuous canonical map.
:::

The proof has a plan in four lines. A point has a neighbourhood that meets only finitely many supports. Near the point the map has finitely many nonzero coordinates, each continuous, so it is continuous for the $\ell^1$ distance. Near the point the image lies in a finite subcomplex, where the two topologies agree. A point with $\varphi_s(x) > 0$ lies in $U_s$.

::: proof
Fix $x \in X$. The supports are locally finite, so $x$ has an open neighbourhood $N$ that meets $\operatorname{supp} \varphi_s$ only for $s$ in a finite set $F$. For $y \in N$ and $s \notin F$ we have $\varphi_s(y) = 0$.

*Part 1.* For $y \in N$ we have $d(\varphi(y), \varphi(x)) = \sum_{s \in F} |\varphi_s(y) - \varphi_s(x)|$. This is a finite sum of continuous functions of $y$ that are $0$ at $y = x$. So it tends to $0$ as $y \to x$, and $\varphi$ is continuous at $x$.

*Part 3.* If $\varphi(y) \in \operatorname{St} s$, then $\varphi_s(y) > 0$, so $y \in \operatorname{supp} \varphi_s \subseteq U_s$.

*Part 2.* Let $A$ be closed in $|N(\mathcal{U})|_w$. For $y \in N$, the carrier of $\varphi(y)$ is a simplex inside $F$. So $\varphi(N)$ lies in the union $L$ of the closed simplices $|\sigma|$ with $\sigma \subseteq F$, and there are finitely many of them. This is the step that uses the local finiteness of the supports. Each set $A \cap |\sigma|$ is closed in the compact space $|\sigma|_m$, so it is compact, and so it is closed in $|N(\mathcal{U})|_m$. Thus $A \cap L$ is closed in $|N(\mathcal{U})|_m$. By part 1, the set $\varphi^{-1}(A) \cap N$, which is the preimage of $A \cap L$ under $\varphi$ restricted to $N$, is closed in $N$.

So each point has an open neighbourhood $N$ in which $\varphi^{-1}(A) \cap N$ is closed in $N$. Then $\varphi^{-1}(A)$ is closed in $X$. Indeed, let $z \notin \varphi^{-1}(A)$ and take $N$ for $z$. The set $N \setminus \varphi^{-1}(A)$ is open in $N$, so it is open in $X$, it contains $z$, and it misses $\varphi^{-1}(A)$. Thus $\varphi$ is continuous into $|N(\mathcal{U})|_w$.

The last sentence follows from parts 1 and 2, because a paracompact Hausdorff space has a partition of unity dominated by each open cover (@thm:metz-partition).
:::

The cover $\mathcal{U}$ need not be locally finite; the theorem asks only for locally finite supports. By part 3, the sets $\varphi^{-1}(\operatorname{St} s)$ form an open cover of $X$ that refines $\mathcal{U}$.

::: check chk:pcpt-nerves
1. What is the nerve of the cover of $\mathbb{R}$ by the intervals $(n - 1, n + 1)$ for $n \in \mathbb{Z}$?
2. Why does @def:pcpt-nerve ask that each $U_s$ be nonempty?
3. In @ex:pcpt-interval-canonical, which points go to the vertex $1$, and what is $\varphi^{-1}(\operatorname{St} 1)$?
:::
