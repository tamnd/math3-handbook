---
title: A critical edge
---

For which graphs $H$ is the Turán graph extremal for all large $n$? Add an edge inside a part of $T_r(n)$. If this creates no copy of $H$, then $T_r(n)$ is not extremal. It creates a copy only if $H$ has a special edge.

::: definition def:rmvl-critical (Critical edge)
Let $H$ be a graph with an edge $e$, and let $H - e$ be the graph without this edge. The edge $e$ is *critical* if $\chi(H - e) < \chi(H)$. A graph with a critical edge is a **color-critical graph**.
:::

If $e = uv$ is critical, then $\chi(H - e) = \chi(H) - 1$, since a new color for $u$ is always enough. In each coloring of $H - e$ with $\chi(H) - 1$ colors the vertices $u$ and $v$ have the same color.

::: example ex:rmvl-critical-list (Graphs with and without a critical edge)
- In an odd cycle each edge is critical: without it the cycle is a path. The chromatic number falls from 3 to 2.
- In $K_{r+1}$ each edge is critical.
- A wheel has a vertex, the hub, that is adjacent to all vertices of a cycle, the rim. If the rim is odd, the chromatic number is 4. The deletion of an edge of the rim gives a graph with chromatic number 3. So such an edge is critical.
- A wheel whose rim has an even number $k \ge 4$ of vertices has chromatic number 3 and $k$ triangles. Each edge is in at most two of them, so a triangle survives each deletion. There is no critical edge.
- The octahedron has chromatic number 3 and 8 triangles, and each edge is in two of them. It has no critical edge.
:::

::: theorem thm:rmvl-critical (Simonovits)
Let $H$ be a graph with $\chi(H) = r + 1 \ge 2$.

1. If $H$ has a critical edge, then there is an $n_0$ such that $\operatorname{ex}(n, H) = t_r(n)$ for all $n \ge n_0$, and $T_r(n)$ is the only $H$-free graph with $n$ vertices and $t_r(n)$ edges.
2. If $H$ has no critical edge, then $\operatorname{ex}(n, H) \ge t_r(n) + 1$ for all $n > r$.
:::

So for odd cycles the maximum is $\lfloor \frac{n^2}{4} \rfloor$ for large $n$, the same as for the triangle. For the wheels with an odd rim it is $t_3(n)$, the same as for $K_4$.

Let $K_r^+(t)$ be the graph that we get from the complete $r$-partite graph $K_r(t)$ by adding one edge inside one part, with $t \ge 2$. @fig:rmvl-critical shows why this graph is important.

::: figure fig:rmvl-critical {fig=d7-rmvl-critical width=0.62}
The Turán graph $T_2(10)$ with one more edge $uv$ inside the upper part, and a pentagon through this edge, drawn thick. The pentagon without $uv$ is a path with 5 vertices, which has its ends in the same part.
:::

::: lemma lem:rmvl-plus (One graph for all)
Let $H$ have $h$ vertices, a critical edge and $\chi(H) = r + 1 \ge 2$. Then $K_r^+(h)$ contains $H$.
:::

::: proof
Color $H - e$ with $r$ colors, where $e = uv$ is the critical edge. Then $u$ and $v$ have the same color. Each color class has at most $h$ vertices. Map each class into its own part of $K_r^+(h)$. The class of $u$ and $v$ goes into the part with the extra edge, with $u$ and $v$ at the ends of this edge.
:::

We also need a short lemma that finds $K_r(t)$ where few edges are missing.

::: lemma lem:rmvl-rich (Few missing pairs)
Let $c > 0$, $\beta > 0$ and $t \ge 1$ with $t^2 \beta < c^2$. Let $N_1, \dots, N_r$ be disjoint sets of vertices in a graph on $n$ vertices, each with at least $cn$ and at least $t$ vertices. Suppose that at most $\beta n^2$ pairs of vertices from two different sets are not adjacent. Then there are sets $P_i \subseteq N_i$ with $t$ vertices such that all vertices of $P_i$ and $P_j$ are adjacent for $i \ne j$.
:::

::: proof
Choose for each $i$ a random set $P_i$ among all subsets of $N_i$ with $t$ vertices, independently. A pair $x \in N_i$, $y \in N_j$ is chosen with probability $\frac{t}{\lvert N_i \rvert} \cdot \frac{t}{\lvert N_j \rvert} \le \frac{t^2}{c^2 n^2}$. So the expected number of chosen pairs that are not adjacent is at most $\frac{t^2}{c^2 n^2} \cdot \beta n^2 < 1$. So for some choice there is no such pair.
:::

## The proof for large smallest degree

The main step treats graphs in which no vertex has a small degree. The smallest degree of $T_r(n)$ is $n - \lceil \frac{n}{r} \rceil$.

::: lemma lem:rmvl-critical-degree (The case of large degrees)
Let $H$ have a critical edge and $\chi(H) = r + 1 \ge 3$. There is an $n_1$ such that the following holds for all $n \ge n_1$. If $G$ is an $H$-free graph on $n$ vertices with $e(G) \ge t_r(n)$ and $\delta(G) \ge n - \lceil \frac{n}{r} \rceil$, then $G = T_r(n)$.
:::

The plan has three steps. By stability $G$ is nearly $T_r(n)$. A vertex with many neighbors in its own part would give a copy of $K_r^+(h)$. So would an edge inside a part.

::: proof
Let $h = v(H) \ge 3$, and set
$$ c = \frac{1}{4r} , \qquad \varepsilon = \frac{1}{(48 r h)^2} . $$
Then $h^2 \cdot 2 \varepsilon < c^2$ and $6 \sqrt{\varepsilon} \le \frac{1}{8r}$. By @lem:rmvl-plus the graph $G$ does not contain $K_r^+(h)$. We take $n$ as large as each step needs.

*Step 1: the partition.* By @thm:rmvl-stability the graph $G$ has distance at most $\varepsilon n^2$ from $T_r(n)$. So there is a partition of the vertices into $r$ parts with at most $\varepsilon n^2$ edges inside the parts. Let $V_1, \dots, V_r$ be a partition with the smallest number $i$ of edges inside the parts, so $i \le \varepsilon n^2$. Then each vertex $v \in V_j$ has in each other part at least as many neighbors as in $V_j$, because otherwise a move of $v$ makes $i$ smaller.

Let $a_j = \lvert V_j \rvert$. There are $\frac{1}{2}(n^2 - \sum_j a_j^2)$ pairs of vertices in different parts. Let $m$ of them be not adjacent. Then
$$ t_r(n) \le e(G) = i + \frac{1}{2} \Bigl( n^2 - \sum_j a_j^2 \Bigr) - m . $$ {#eq:rmvl-critical-count}
The part sizes of $T_r(n)$ differ from $\frac{n}{r}$ by less than 1, so $t_r(n) \ge \left(1 - \frac{1}{r}\right) \frac{n^2}{2} - \frac{r}{2}$. Since $\sum_j a_j^2 - \frac{n^2}{r} = \sum_j (a_j - \frac{n}{r})^2$, the inequality @eq:rmvl-critical-count gives
$$ m + \frac{1}{2} \sum_j \Bigl( a_j - \frac{n}{r} \Bigr)^2 \le i + \frac{r}{2} \le 2 \varepsilon n^2 $$
for large $n$. So at most $2 \varepsilon n^2$ pairs in different parts are not adjacent, and $\lvert a_j - \frac{n}{r} \rvert \le 2 \sqrt{\varepsilon} \, n$ for each $j$.

*Step 2: few neighbors in the own part.* Suppose that a vertex $v \in V_1$ has at least $cn$ neighbors in $V_1$. Then it has at least $cn$ neighbors in each part. Apply @lem:rmvl-rich to the sets $N_j = N(v) \cap V_j$ with $\beta = 2 \varepsilon$ and $t = h$. It gives sets $P_1, \dots, P_r$ with $h$ vertices that form $K_r(h)$, and $v$ is adjacent to all of them. Take a vertex $p \in P_1$ and replace another vertex of $P_1$ by $v$. This gives a $K_r(h)$ with the extra edge $vp$ in the first part, so $G$ contains $K_r^+(h)$, a contradiction. The same holds for the other parts. So each vertex has fewer than $cn$ neighbors in its own part.

*Step 3: no edge inside a part.* Suppose that $uv$ is an edge with $u, v \in V_1$. The vertex $u$ has at least $n - \frac{n}{r} - 1$ neighbors, and fewer than $cn$ of them are in $V_1$. Outside $V_1$ there are at most $n - \frac{n}{r} + 2 \sqrt{\varepsilon} \, n$ vertices. So at most $(c + 2\sqrt{\varepsilon}) n + 1$ of them are not adjacent to $u$. The same holds for $v$. Let $N_j$ be the set of the common neighbors of $u$ and $v$ in $V_j$ for $j \ge 2$, and let $N_1 = V_1 \setminus \{u, v\}$. Then for each $j$
$$ \lvert N_j \rvert \ge \frac{n}{r} - 2 \sqrt{\varepsilon} \, n - 2 (c + 2 \sqrt{\varepsilon}) n - 2 = \frac{n}{2r} - 6 \sqrt{\varepsilon} \, n - 2 \ge \frac{3n}{8r} - 2 \ge cn $$
for large $n$. By @lem:rmvl-rich there are sets $P_j \subseteq N_j$ with $h$ vertices that form $K_r(h)$. Replace two vertices of $P_1$ by $u$ and $v$. Both are adjacent to all vertices of $P_2, \dots, P_r$, so this is $K_r^+(h)$ with the extra edge $uv$, a contradiction.

So $G$ is $r$-partite, and it is a subgraph of the complete $r$-partite graph with the parts $V_j$. By @prop:tur-edge-count this graph has at most $t_r(n)$ edges, with equality only for $T_r(n)$. As $e(G) \ge t_r(n)$, we get $G = T_r(n)$.
:::

## The end of the proof

::: proof (Proof of @thm:rmvl-critical)
*Part 2.* Let $n > r$. Then a part of $T_r(n)$ has two vertices, and we add an edge $f$ between them. Suppose that the new graph contains a copy of $H$. The copy without $f$ is in $T_r(n)$, so it has a coloring with $r$ colors. As $\chi(H) = r + 1$, the copy must contain $f$, and $f$ is a critical edge of it. So if $H$ has no critical edge, the new graph is $H$-free with $t_r(n) + 1$ edges.

*Part 1 for $r = 1$.* Here $H - e$ has chromatic number 1, so $H$ has one edge. For $n \ge v(H)$ an $H$-free graph has no edges, and $T_1(n)$ has none.

*Part 1 for $r \ge 2$.* The graph $T_r(n)$ is $H$-free, since it has a coloring with $r$ colors. Let $n_1 \ge 2$ be the number of @lem:rmvl-critical-degree, and let $n \ge n_0 = n_1^2$. Let $G$ be an $H$-free graph on $n$ vertices with $e(G) \ge t_r(n)$. We must show that $G = T_r(n)$.

Write $\delta_m = m - \lceil \frac{m}{r} \rceil$ for the smallest degree of $T_r(m)$. If we delete a vertex of this degree from $T_r(m)$, we get $T_r(m - 1)$. So $t_r(m - 1) = t_r(m) - \delta_m$. Start with $G_n = G$. As long as $m > n_1$ and $G_m$ has a vertex with a degree of at most $\delta_m - 1$, delete this vertex to get $G_{m-1}$. Then
$$ e(G_{m-1}) - t_r(m-1) \ge e(G_m) - (\delta_m - 1) - t_r(m) + \delta_m = e(G_m) - t_r(m) + 1 . $$
So $e(G_m) \ge t_r(m) + (n - m)$ for each graph in the sequence. If the sequence reached $m = n_1$, then $G_{n_1}$ would have at least $n - n_1 \ge n_1^2 - n_1 > \binom{n_1}{2}$ edges, which is impossible. So it stops at some $m > n_1$ with $\delta(G_m) \ge \delta_m$. By @lem:rmvl-critical-degree $G_m = T_r(m)$, so $e(G_m) = t_r(m)$. This gives $n - m \le 0$. So $m = n$, and $G = T_r(n)$.
:::

The sequence of deletions is a trick that is worth remembering. A statement about all graphs with many edges is reduced to graphs with a large smallest degree, and the extra edges that we collect on the way exclude long sequences.

::: example ex:rmvl-pentagon (The pentagon)
The cycle $C_5$ has a critical edge and $r = 2$, so $\operatorname{ex}(n, C_5) = \lfloor \frac{n^2}{4} \rfloor$ for all large $n$. For small $n$ this is false. On 4 vertices no graph contains $C_5$, so $\operatorname{ex}(4, C_5) = 6 > 4$. On 5 vertices, $K_4$ and one more vertex with one edge have 7 edges, and $\lfloor \frac{25}{4} \rfloor = 6$. On 7 vertices, two copies of $K_4$ with one common vertex have $12 = \lfloor \frac{49}{4} \rfloor$ edges. So $T_2(7)$ is not the only graph with this number of edges and without $C_5$.
:::

::: pitfall pit:rmvl-large-n (The condition on $n$)
The $n_0$ of the proof comes from the regularity lemma, so it is enormous. For a given graph $H$ a direct proof can give a much smaller number. The theorem says only that the exceptions end somewhere.
:::

::: check chk:rmvl-critical
1. Which edges of a wheel with a rim of 5 vertices are critical?
2. The Petersen graph has chromatic number 3 and many odd cycles. Does it have a critical edge? What follows for $\operatorname{ex}(n, H)$?
3. Where does Step 3 of the proof of @lem:rmvl-critical-degree use the smallest degree of $G$?
:::
