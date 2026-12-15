---
title: Counting in graphs
---

A graph is a set system whose sets are its edges, each of size 2. The handshake lemma (@thm:handshake) is @eq:dbc-rows-columns for this system: the degrees add up to twice the number of edges. This section counts the next larger pattern, a path with two edges.

## Cherries

In a simple graph, a cherry is a path $u - v - w$ with two edges $uv$ and $vw$, where $u \ne w$. The vertex $v$ is its middle, and $\{u, w\}$ is its pair of ends. The order of $u$ and $w$ does not matter, so $u - v - w$ and $w - v - u$ are the same cherry. @fig:dbc-cherries counts the cherries of one graph in two ways.

::: figure fig:dbc-cherries {fig=d11-dbc-cherries}
Left: a graph on six vertices, each vertex marked with $\binom{\deg(v)}{2}$, the number of cherries with middle $v$. The cherry $1 - 0 - 5$ is thick. The marks add up to $6 + 3 + 3 + 3 + 3 + 1 = 19$. Right: the same graph, with the pair $\{1, 3\}$ and its three common neighbours $0$, $2$ and $4$. This pair ends three cherries. The common neighbours of all 15 pairs add up to 19 as well.
:::

By middles: a vertex $v$ of degree $\deg(v)$ is the middle of one cherry for each pair of its neighbours, so of $\binom{\deg(v)}{2}$ cherries. By ends: a pair $\{u, w\}$ of different vertices ends one cherry for each common neighbour. So
$$ \sum_{v} \binom{\deg(v)}{2} = \sum_{\{u, w\}} \lvert N(u) \cap N(w) \rvert , $$ {#eq:dbc-cherries}
where $N(u)$ is the set of neighbours of $u$, and the sum on the right runs over the $\binom{n}{2}$ pairs of different vertices. This is @eq:dbc-pairs for the set system whose sets are the neighbourhoods $N(v)$: the set $N(v)$ holds the pair $\{u, w\}$ exactly when $v$ is a common neighbour.

The left side of @eq:dbc-cherries depends only on the degrees, and @lem:dbc-convex bounds it below. The right side is small when the graph has no small cycles. The two bounds below come from this tension.

## No triangle

::: example ex:dbc-mantel (Mantel's bound)
A graph on $n$ vertices with no triangle has at most $n^2/4$ edges. Let $e$ be the number of edges. If $uv$ is an edge, then $u$ and $v$ have no common neighbour, since a common neighbour would close a triangle. So $N(u)$ and $N(v)$ are disjoint, and $\deg(u) + \deg(v) \le n$. Add this over the $e$ edges:
$$ \sum_{uv} \bigl( \deg(u) + \deg(v) \bigr) \le n e . $$
On the left, each vertex $v$ appears once for each of its $\deg(v)$ edges, so the left side is $\sum_v \deg(v)^2$. By the proof of @lem:dbc-convex and the handshake lemma, $\sum_v \deg(v)^2 \ge (\sum_v \deg(v))^2 / n = 4e^2/n$. So $4e^2/n \le ne$, and $e \le n^2/4$.
:::

The bound is sharp for even $n$. The complete bipartite graph $K_{n/2, n/2}$ has $n^2/4$ edges and no triangle, since a triangle would need an odd cycle. @exr:dbc-mantel-sharp treats odd $n$. W. Mantel proved the bound in 1907. Its general form for graphs with no complete subgraph on $r$ vertices is Turán's theorem, the subject of D3 Chapter 8.

The proof counted each edge $uv$ with the weight $\deg(u) + \deg(v)$, and then counted the same total by vertices. That is @eq:dbc-swap for the table of vertices and edges, with the weight $\deg(v)$ in the cell of $v$ and an edge at $v$.

## No 4-cycle

A graph has a cycle $u - w - v - w' - u$ of length 4 exactly when two different vertices $u$ and $v$ have two common neighbours $w \ne w'$. So a graph with no 4-cycle has $\lvert N(u) \cap N(w) \rvert \le 1$ for each pair, and the right side of @eq:dbc-cherries is at most $\binom{n}{2}$. The Petersen graph of @fig:dbc-no-c4 is an example. It has no cycle of length 3 or 4, and its 30 cherries have 30 different pairs of ends.

::: figure fig:dbc-no-c4 {fig=d11-dbc-no-c4}
The Petersen graph: ten vertices of degree 3, fifteen edges, and no cycle of length 3 or 4. Its $10 \binom{3}{2} = 30$ cherries end in 30 different pairs, among the $\binom{10}{2} = 45$ pairs of vertices. The two marked vertices are not adjacent, and the thick cherry is the only one that joins them.
:::

::: proposition prop:dbc-no-c4 (Graphs with no 4-cycle)
A graph on $n$ vertices with no cycle of length 4 has at most
$$ \frac{n}{4} \bigl( 1 + \sqrt{4n - 3} \bigr) $$
edges.
:::

::: proof
Let $e$ be the number of edges, so that the mean degree is $d = 2e/n$ by the handshake lemma. Two different vertices have at most one common neighbour, so the right side of @eq:dbc-cherries is at most $\binom{n}{2}$. By @lem:dbc-convex the left side is at least $n \binom{d}{2}$. So
$$ n \cdot \frac{d (d - 1)}{2} \le \frac{n (n - 1)}{2} , \qquad \text{that is,} \qquad d^2 - d - (n - 1) \le 0 . $$
The roots of $t^2 - t - (n - 1)$ are $\frac12 (1 \pm \sqrt{4n - 3})$, and $d$ lies between them. So $d \le \frac12 (1 + \sqrt{4n - 3})$, and $e = nd/2$ gives the bound.
:::

For large $n$ the bound is about $\frac12 n^{3/2}$, much less than the $n^2/4$ edges that a graph with no triangle may have. For the Petersen graph, $n = 10$ gives the bound $\frac{10}{4}(1 + \sqrt{37}) \approx 17.7$, and the graph has 15 edges. Graphs built from the points and lines of finite planes, such as the Fano plane of Section 1, come close to the bound for large $n$. @exr:dbc-bipartite-c4 proves the same kind of bound for bipartite graphs, where the incidence graph of the Fano plane meets it exactly.

The same count works for other patterns. If each pair of vertices has at most $s$ common neighbours, the right side of @eq:dbc-cherries is at most $s \binom{n}{2}$. @exr:dbc-imo1989 uses this with $s = 2$ for points and circles in the plane. If the pattern is the complete bipartite graph $K_{t,t}$, then the pairs become sets of $t$ vertices, and the count gives the bound of Kővári, Sós and Turán (@exr:dbc-kst).

::: check chk:dbc-graphs
1. Count the cherries of the cube graph $Q_3$, which is 3-regular on 8 vertices, by middles. Then count them by ends. Which pairs of vertices have common neighbours, and how many?
2. Check @eq:dbc-cherries for the cycle $C_5$. How many pairs of vertices have no common neighbour?
3. Compute the bound of @prop:dbc-no-c4 for $n = 5$, and find a graph on 5 vertices with 6 edges and no 4-cycle.
:::
