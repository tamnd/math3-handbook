---
title: Theorems by compactness
---

## The method

A statement of the form "for each $\varepsilon$ there is a $\delta$" can be proved by contradiction. If it is false for some $\varepsilon$, there are counterexamples $G_1, G_2, \dots$ for $\delta = 1, \frac{1}{2}, \frac{1}{3}, \dots$ A subsequence converges to a graphon $W$, and in $W$ the small errors have disappeared. We study $W$, and then carry its structure back to the graphs. The price is that the proof gives no value for $\delta$.

The next lemma is the way back. It says that a partition of $[0, 1]$ gives a partition of the vertices with nearly the same numbers of edges.

::: lemma lem:glim-assign (From a limit to a graph)
Let $G$ be a graph with $n \ge 1$ vertices, $W$ a graphon, $\eta \ge 0$ and $\varphi$ a rearrangement with $\lVert W_G - W^\varphi \rVert_\square \le \eta$. Let $J_1, \dots, J_M$ be a partition of $[0, 1]$ into Borel sets, and let $B$ be a set of pairs $(a, b)$ with $1 \le a, b \le M$ that contains $(b, a)$ with $(a, b)$. Then there is a map $\alpha \colon V(G) \to \{1, \dots, M\}$ such that the number of edges $ij$ of $G$ with $(\alpha(i), \alpha(j)) \in B$ is at most
$$ \frac{n^2}{2} \Big( \sum_{(a, b) \in B} \int_{J_a \times J_b} W + \lvert B \rvert \, \eta \Big) . $$ {#eq:glim-assign}
:::

::: proof
Let $K_a = \varphi^{-1}(J_a)$. Choose $\alpha(i)$ at random, independently for all vertices, with $\mathbb{P}(\alpha(i) = a) = n \lvert I_i \cap K_a \rvert$. For fixed $(a, b)$ the expected number of ordered pairs $(i, j)$ with $ij \in E(G)$, $\alpha(i) = a$ and $\alpha(j) = b$ is
$$ \sum_{(i, j) \colon ij \in E(G)} n^2 \lvert I_i \cap K_a \rvert \lvert I_j \cap K_b \rvert = n^2 \int_{K_a \times K_b} W_G \le n^2 \Big( \int_{K_a \times K_b} W^\varphi + \eta \Big) = n^2 \Big( \int_{J_a \times J_b} W + \eta \Big) . $$
We add this over $B$. Each edge gives two ordered pairs, so the expected number of the edges in the lemma is at most the number @eq:glim-assign. Some choice of $\alpha$ is not above the mean.
:::

## The removal lemma again

::: theorem thm:glim-removal (Graph removal lemma, by limits)
Let $H$ be a graph with $h$ vertices and at least one edge. For each $\varepsilon > 0$ there is a $\delta > 0$ with the following property. If a graph on $n \ge 1$ vertices has at most $\delta n^h$ copies of $H$, then we can delete at most $\varepsilon n^2$ edges so that the rest is $H$-free.
:::

This is @thm:rmvl-graph-removal. The new proof does not use Szemerédi's regularity lemma.

::: proof
Plan: a limit $W$ of counterexamples has $t(H, W) = 0$. We cut $[0, 1]$ into small intervals and delete the edges in all blocks where $W$ is not positive almost everywhere.

*The limit.* Suppose that the theorem is false for $H$ and $\varepsilon$. Then for each $k \ge 1$ there is a graph $G_k$ with $n_k$ vertices and at most $\frac{1}{k} n_k^h$ copies of $H$ that does not become $H$-free by the deletion of $\varepsilon n_k^2$ edges or fewer. $G_k$ has at least one copy, so $n_k^h \ge k$, and $n_k \to \infty$. Each copy comes from at most $h!$ injective maps, and at most $\binom{h}{2} n_k^{h-1}$ maps are not injective. So $t(H, G_k) \le \frac{h!}{k} + \binom{h}{2} \frac{1}{n_k} \to 0$. By @thm:glim-compactness we may suppose that $\delta_\square(G_k, W) \to 0$ for a graphon $W$. By @thm:glim-counting $t(H, W) = 0$.

*Good blocks.* Let $Z = \{ (x, y) : W(x, y) > 0 \}$. For $m \ge 1$ cut $[0, 1]$ into $M = 2^m$ intervals $J_1, \dots, J_M$ of the same length. Call a block $J_a \times J_b$ *good* if $Z$ covers more than the share $1 - \frac{1}{2e(H)}$ of its area, and *bad* otherwise. Suppose that there is a map $\theta \colon V(H) \to \{1, \dots, M\}$ such that $J_{\theta(u)} \times J_{\theta(v)}$ is good for every edge $uv$ of $H$. Choose independent points $x_v$, uniform in $J_{\theta(v)}$. For each edge the probability of $(x_u, x_v) \notin Z$ is less than $\frac{1}{2e(H)}$. So with a probability of more than $\frac{1}{2}$ all factors $W(x_u, x_v)$ are positive, and $t(H, W) > 0$. This is a contradiction. So no such map $\theta$ exists.

*Bad blocks are small.* Let $g_m$ be the average of $\mathbf{1}_Z$ on each block. The functions $g_1, g_2, \dots$ form a bounded martingale on the square, and by @thm:mconv-levy-upward $g_m \to \mathbf{1}_Z$ in $L^1$, because the blocks of all steps generate the Borel sets of $[0, 1)^2$. At a point of $Z$ in a bad block $\mathbf{1}_Z - g_m \ge \frac{1}{2e(H)}$. So the part of $Z$ in bad blocks has at most the area $2e(H) \lVert \mathbf{1}_Z - g_m \rVert_1$, and the integral of $W$ over all bad blocks is not larger. We fix an $m$ for which it is at most $\varepsilon$.

*The deletion.* Let $B$ be the set of the pairs $(a, b)$ of bad blocks. Choose $k$ so large that $\delta_\square(G_k, W) < \eta$ with $\eta = \frac{\varepsilon}{M^2}$. @lem:glim-assign gives a map $\alpha \colon V(G_k) \to \{1, \dots, M\}$ for which at most $\frac{n_k^2}{2} (\varepsilon + M^2 \eta) = \varepsilon n_k^2$ edges $ij$ have a bad block $(\alpha(i), \alpha(j))$. Delete them. If the rest contained a copy of $H$, then $\alpha$ would give a map $\theta$ from $V(H)$ that takes each edge to a good block. There is no such map. So the rest is $H$-free, which contradicts the choice of $G_k$.
:::

## Stability without numbers

Mantel's theorem (@thm:tur-mantel) has a stability form: a triangle-free graph with nearly $\frac{n^2}{4}$ edges is nearly the graph $T_2(n)$, the complete bipartite graph with sides as equal as possible. In Chapter 1 this has an explicit $\delta$ (@thm:tstb-stability). With limits we only have to solve the extremal problem for graphons, where it has one exact solution.

::: proposition prop:glim-stability (Stability of the triangle problem)
For each $\varepsilon > 0$ there is a $\delta > 0$ such that for all $n \ge 1$ every triangle-free graph with $n$ vertices and at least $\frac{n^2}{4} - \delta n^2$ edges has distance at most $\varepsilon n^2$ from $T_2(n)$ (@def:tstb-edit-distance).
:::

::: proof
Suppose that this is false for some $\varepsilon$, and let $G_k$ be a counterexample with $n_k$ vertices for $\delta = \frac{1}{k}$. If some $n$ occurs infinitely often among the $n_k$, then $\frac{n^2}{4} - \frac{n^2}{k} > \lfloor \frac{n^2}{4} \rfloor - 1$ for large $k$. So $G_k$ has $\lfloor \frac{n^2}{4} \rfloor$ edges and is $T_2(n)$ by @thm:tur-mantel, a contradiction. So $n_k \to \infty$, and we may suppose that $\delta_\square(G_k, W) \to 0$.

*The limit.* We have $t(K_3, W) = 0$ and $t(K_2, W) = \lim \frac{2 e(G_k)}{n_k^2} \ge \frac{1}{2}$. Let $d = d_W$. For almost every $(x, y)$ with $W(x, y) > 0$ we have $\int W(x, z) W(y, z) \, dz = 0$. So $W(x, \cdot)$ and $W(y, \cdot)$ are positive on sets with a null intersection, and $d(x) + d(y) \le 1$. We multiply by $W(x, y)$ and integrate:
$$ 2 \int_0^1 d(x)^2 \, dx = \int W(x, y) \big( d(x) + d(y) \big) \, dx \, dy \le \int W = \int_0^1 d(x) \, dx . $$
With $q = \int_0^1 d$ we get $2 q^2 \le 2 \int d^2 \le q$. So $q \le \frac{1}{2}$, and therefore $q = \frac{1}{2}$ and $\int d^2 = q^2$. This means that $d = \frac{1}{2}$ almost everywhere. For almost every $(x, y)$ with $W(x, y) > 0$ the two sets with a null intersection have at least the measure $d(x) = d(y) = \frac{1}{2}$ each. So both have the measure $\frac{1}{2}$, and $W(x, \cdot) = 1$ on the first. We fix such an $x$ for which also $\int W(x, z) W(x, z') W(z, z') \, dz \, dz' = 0$, and let $A = \{ z : W(x, z) > 0 \}$. Then $\lvert A \rvert = \frac{1}{2}$ and $W = 0$ almost everywhere on $A \times A$. Since $d = \frac{1}{2}$, we get $W = 1$ on $A \times A^c$ and on $A^c \times A$, and then $W = 0$ on $A^c \times A^c$, almost everywhere.

*Back to the graphs.* Let $\eta > 0$. For large $k$ we have $\frac{1}{k} < \eta$, $\frac{1}{n_k} < \eta$ and $\delta_\square(G_k, W) < \eta$. We apply @lem:glim-assign with $J_1 = A$, $J_2 = A^c$ and $B = \{ (1, 1), (2, 2) \}$. It gives a partition of the $n = n_k$ vertices into sets $X$ and $Y$ with at most $\eta n^2$ edges inside $X$ and $Y$. At least $\frac{n^2}{4} - 2 \eta n^2$ edges go from $X$ to $Y$. So $\lvert X \rvert \lvert Y \rvert \ge \frac{n^2}{4} - 2 \eta n^2$, which means $\big\lvert \lvert X \rvert - \frac{n}{2} \big\rvert \le \sqrt{2 \eta} \, n$, and at most $2 \eta n^2$ pairs between $X$ and $Y$ are not edges. After at most $3 \eta n^2$ changes $G_k$ is the complete bipartite graph with the sides $X$ and $Y$. If we move at most $\sqrt{2 \eta} \, n + 1$ vertices to the other side, with at most $n$ changes for each, it becomes $T_2(n)$. So the distance is at most $(4 \eta + \sqrt{2 \eta}) n^2$. For small $\eta$ this is less than $\varepsilon n^2$, a contradiction.
:::

## Quasirandom graphs have a constant limit

::: proposition prop:glim-quasirandom (Constant limits)
Let $0 \le p \le 1$, and let $G_1, G_2, \dots$ be graphs whose numbers of vertices tend to infinity. These statements are equivalent: (a) the sequence is quasirandom with the density $p$; (b) $\delta_\square(G_n, p) \to 0$; (c) $t(K_2, G_n) \to p$ and $t(C_4, G_n) \to p^4$.
:::

::: proof
A constant does not change under a rearrangement, so $\delta_\square(G_n, p) = \lVert W_{G_n} - p \rVert_\square$. By @eq:glim-discrepancy (a) and (b) are equivalent. (b) implies (c) by @thm:glim-counting. Now let (c) hold, and suppose that $\delta_\square(G_n, p) \ge \varepsilon > 0$ for infinitely many $n$. By compactness some of these graphs converge to a graphon $W$ with $\delta_\square(W, p) \ge \varepsilon$. Also $t(K_2, W) = p$ and $t(C_4, W) = p^4$. By @exr:glim-c4-equality $W = p$ almost everywhere, a contradiction.
:::

This is the main part of @thm:szrl-quasirandom, and one sentence explains why the many properties in that theorem are equivalent: each of them forces the limit to be a constant.

::: check chk:glim-applications
1. In the proof of @thm:glim-removal, why is it not enough to delete the edges in the blocks where $W = 0$ almost everywhere?
2. Which graphon is the limit of the graphs $T_3(n)$, up to equivalence? Find its edge density and its triangle density.
3. Let $G_n$ be graphs with $n$ vertices, $t(K_2, G_n) \to \frac{1}{2}$ and $t(C_4, G_n) \to \frac{1}{16}$. What is the limit of $t(K_3, G_n)$?
:::
