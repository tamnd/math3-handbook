---
title: Graphs and colorings
---

A graph gives an arrangement with one hyperplane for each edge. Its points off the hyperplanes are colorings of the graph, and its characteristic polynomial is the chromatic polynomial. In this section $\mathbb{K}$ is a field, and graphs are simple: they have no loops and no parallel edges.

::: definition def:har-graphical (Graphical arrangement) {lean="none: Mathlib has `SimpleGraph` but no arrangements; planned for Math3/D13/Ch12Arrangements.lean, which is not written yet"}
Let $G$ be a graph with the vertex set $[n]$ and the edge set $E$. The **graphical arrangement** of $G$ is the arrangement
$$ \mathcal{A}_G = \bigl\{ \{ x \in \mathbb{K}^n : x_i = x_j \} : ij \in E \bigr\} $$
in $\mathbb{K}^n$. The **braid arrangement** is $\mathcal{B}_n = \mathcal{A}_{K_n}$, with the $\binom{n}{2}$ hyperplanes $x_i = x_j$ for $1 \le i < j \le n$.
:::

For an edge $ij$ with $i < j$, write the hyperplane as $(u_j - u_i) \cdot x = 0$, where $u_1, \dots, u_n$ is the standard basis. Its normal vector $u_j - u_i$ is the vector $x_e$ of @eq:mtd-edge-vector for the edge $e = ij$ oriented from $i$ to $j$. Two different edges have different pairs of ends. Their normal vectors have different sets of nonzero entries, so they are not multiples of each other, and they give different hyperplanes by @lem:har-same-hyperplane. So $\mathcal{A}_G$ has $\lvert E \rvert$ hyperplanes. The letter in $\mathcal{B}_n$ has nothing to do with the reduced subsets $\mathcal{B}_p$ of @sec:har-finite-field.

::: proposition prop:har-graphical (Graphical arrangements) {lean="none: Mathlib has `SimpleGraph.Coloring` but no arrangements; planned for Math3/D13/Ch12Arrangements.lean, which is not written yet"}
Let $G$ be a graph with the vertex set $[n]$ and $c$ components. Then $\mathcal{A}_G$ is central of rank $n - c$, its intersection poset is isomorphic to $L(M(G))$ and to the bond lattice $L_G$, and
$$ \chi(\mathcal{A}_G, t) = P(G, t) . $$ {#eq:har-graphical}
:::

::: proof
Each hyperplane $x_i = x_j$ contains $0$, so $\mathcal{A}_G$ is central. Let $M$ be the vector matroid of the normal vectors, as in @prop:har-geometric, part 1. Identify each hyperplane with its edge. By the paragraph above and @prop:mtd-graphs, a set of edges is independent in $M$ exactly when it is a forest. So $M = M(G)$. By @prop:har-geometric, part 1, $L(\mathcal{A}_G) \cong L(M(G))$, and @prop:glt-examples, part 2, gives $L(M(G)) \cong L_G$. The rank of $\mathcal{A}_G$ is the rank of $M(G)$, which is $n - c$ by @eq:mtd-graph-rank. Now @eq:har-matroid and @eq:glt-chromatic give, for each integer $t \ge 0$,
$$ \chi(\mathcal{A}_G, t) = t^{n - (n - c)} \, \chi(M(G), t) = t^{c} \, \chi(M(G), t) = P(G, t) . $$
Both sides are polynomials in $t$ that agree at infinitely many values, so they are equal.
:::

The proposition holds over every field. Over $\mathbb{F}_p$ there is a second view. Let $\mathcal{C}$ be an arrangement in $\mathbb{F}_p^n$. Part 3 of the proof of @thm:har-finite-field works for $\mathcal{C}$ in place of $\mathcal{A}_p$, with @eq:har-whitney over $\mathbb{F}_p$. So the number of points on no hyperplane of $\mathcal{C}$ is $\chi(\mathcal{C}, p)$. A point $x \in \mathbb{F}_p^n$ is on no hyperplane of $\mathcal{A}_G$ exactly when $x_i \neq x_j$ for each edge $ij$. This is a proper coloring of $G$ that uses the $p$ elements of $\mathbb{F}_p$ as colors, with the color $x_i$ on the vertex $i$. So the count is $P(G, p)$ for every prime $p$, as @eq:har-graphical says.

For the braid arrangement, $L(\mathcal{B}_n) \cong L(M(K_n)) \cong \Pi_n$ by @prop:glt-examples, part 2. An element $y$ of $L(\mathcal{B}_n)$ corresponds to the partition of $[n]$ in which $i$ and $j$ lie in one block exactly when $y$ is a subset of the hyperplane $x_i = x_j$. Since $K_n$ is connected,
$$ \chi(\mathcal{B}_n, t) = P(K_n, t) = t (t - 1) (t - 2) \cdots (t - n + 1) . $$ {#eq:har-braid}
A coloring of $K_n$ gives the $n$ vertices different colors, so this is also a direct count.

For $n \ge 1$, the subspace $W$ of @prop:har-essential is the line spanned by $(1, 1, \dots, 1)$, since its vectors $w$ have $w_i = w_j$ for all $i$ and $j$. So $\mathcal{B}_n$ has the rank $n - 1$, and it is not essential. Over $\mathbb{R}$, the subspace $U = \{ x : x_1 + \dots + x_n = 0 \}$ has the dimension $n - 1$ and meets $W$ only in $0$. So we can draw the essential form of $\mathcal{B}_n$ in $U$. For $n = 3$ it is three lines through one point of the plane $U$, case 2 of @sec:har-opening. By @eq:har-essential, $\chi(\mathcal{B}_3, t) = t (t^2 - 3t + 2) = t (t - 1)(t - 2)$, as @eq:har-braid says.

@fig:har-braid shows the braid arrangements for $n = 3$ and $n = 4$. A point of $\mathbb{R}^n$ on no hyperplane of $\mathcal{B}_n$ has $n$ different coordinates, and these have one of $n!$ orders. So $\mathcal{B}_n$ cuts $\mathbb{R}^n$ into $n!$ pieces, and $(-1)^n \chi(\mathcal{B}_n, -1) = n(n-1) \cdots 1 = n!$.

::: figure fig:har-braid {fig=d13-har-braid width=0.85}
Left: the braid arrangement $\mathcal{B}_3$ drawn in the plane $x_1 + x_2 + x_3 = 0$ of $\mathbb{R}^3$. The three lines $x_i = x_j$ cut the plane into $6$ pieces, one for each order of $x_1, x_2, x_3$. Right: for $n = 4$ the space $U$ has the dimension $3$. The six planes $x_i = x_j$ of $U$ cut the unit sphere of $U$ in six great circles, that is, circles with the center $0$. The back halves of the circles are dashed.
:::

::: check chk:har-graphs

1. Find $\chi(\mathcal{A}_G, t)$ for the path $G$ with the edges $12$ and $23$, and draw its essential form.
2. Let $G$ have no edges. What is $\mathcal{A}_G$, and what is $\chi(\mathcal{A}_G, t)$?
3. How many points of $\mathbb{F}_5^4$ lie on no hyperplane of $\mathcal{B}_4$? How many points of $\mathbb{F}_3^4$?
:::
