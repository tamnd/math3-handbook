---
title: Many edges force triangles
---

A triangle in a graph is a set of three vertices, each two of them joined. Many olympiad problems say that a group with enough acquaintances contains three people who all know each other. Chapter 6 proved the basic bound of this kind by double counting (@ex:dbc-mantel). This section proves it again by induction, and then counts how many triangles the extra edges force.

## Mantel's bound by induction

::: proposition prop:ogr-triangle (Mantel)
A graph on $n$ vertices with no triangle has at most $n^2/4$ edges.
:::

::: proof
We use induction on $n$, in steps of two. A graph on one vertex has $0 \le 1/4$ edges, and a graph on two vertices has at most $1 = 4/4$ edge. Let $n \ge 3$, and let $G$ be a graph on $n$ vertices with no triangle. If $G$ has no edge, there is nothing to prove. Otherwise take an edge $uv$.

No vertex is joined to both $u$ and $v$, since such a vertex would close a triangle. So the neighbours of $u$ and the neighbours of $v$ are disjoint sets of vertices, and $\deg(u) + \deg(v) \le n$. The edges at $u$ or at $v$ number $\deg(u) + \deg(v) - 1 \le n - 1$, because the edge $uv$ is counted twice. Remove $u$ and $v$. The rest is a graph on $n - 2$ vertices with no triangle, and by the induction hypothesis it has at most $(n - 2)^2/4$ edges. So
$$ e \le \frac{(n - 2)^2}{4} + n - 1 = \frac{n^2 - 4n + 4 + 4n - 4}{4} = \frac{n^2}{4} . $$
:::

::: lean prop:ogr-triangle
:::

For even $n$ the bound is attained by the [[complete-bipartite-graph|complete bipartite graph]] $K_{n/2, n/2}$. It has no triangle, because its two sides have no edges inside them, and a triangle would need two of its three vertices on one side. @fig:ogr-triangle-free shows this graph for $n = 8$, and the step of the proof.

::: figure fig:ogr-triangle-free {fig=d11-ogr-triangle-free}
Left: the complete bipartite graph $K_{4,4}$, with $16 = 8^2/4$ edges and no triangle. One more edge inside the top side (dashed) closes a triangle, in colour. Right: an edge $uv$ in a graph on eight vertices with no triangle. No vertex is joined to both $u$ and $v$, so $\deg(u) + \deg(v) \le 8$; here the sum is 7.
:::

Mantel proved the bound in 1907. For a [[clique|clique]] of $r$ vertices in place of a triangle, the extremal graphs split the vertices into $r - 1$ nearly equal parts and join each two vertices in different parts. This is Turán's theorem, the subject of D3 Chapter 8, and @exr:ogr-k4-free treats the case $r = 4$.

## Counting the triangles

A graph on $n$ vertices with more than $n^2/4$ edges has a triangle. With more edges it has more triangles, and the proof of @prop:ogr-triangle shows how to count them. Let $t$ be the number of triangles.

::: proposition prop:ogr-many-triangles (Triangles from edges)
A graph on $n$ vertices with $m$ edges has at least
$$ t \ge \frac{m (4m - n^2)}{3n} $$ {#eq:ogr-many-triangles}
triangles.
:::

::: proof
Take an edge $uv$. The neighbours of $u$ and the neighbours of $v$ lie among the $n$ vertices. So at least $\deg(u) + \deg(v) - n$ vertices are neighbours of both, and each of them makes a triangle with $u$ and $v$. Add this over the $m$ edges. A triangle has three edges, so it is counted three times:
$$ 3t \ge \sum_{uv} \bigl( \deg(u) + \deg(v) \bigr) - mn = \sum_{v} \deg(v)^2 - mn . $$
The second step counts each vertex $v$ once for each of its $\deg(v)$ edges, as in @ex:dbc-mantel. The degrees add up to $2m$, and their average is $d = 2m/n$. Then
$$ 0 \le \sum_v \bigl( \deg(v) - d \bigr)^2 = \sum_v \deg(v)^2 - 2d \cdot 2m + n d^2 = \sum_v \deg(v)^2 - \frac{4m^2}{n} . $$
So $3t \ge 4m^2/n - mn = m(4m - n^2)/n$.
:::

For $m \le n^2/4$ the bound says nothing, in agreement with $K_{n/2, n/2}$. Above $n^2/4$ it grows fast.

::: example ex:ogr-ten-people (Ten people, 26 friendships)
In a group of 10 people there are 26 pairs of friends. Then @eq:ogr-many-triangles gives
$$ t \ge \frac{26 \cdot (104 - 100)}{30} = \frac{104}{30} > 3 , $$
so there are at least four triples of people in which each two are friends. The bound $n^2/4 = 25$ guarantees only one.
:::

The bound is not always sharp, but it is sharp for some graphs. A [[regular-graph|regular graph]] in which each edge lies in exactly $2d - n$ triangles attains it, because then both inequalities of the proof are equalities. The complete graph $K_n$ is an example: $m = \binom{n}{2}$, $d = n - 1$, and the bound gives $\binom{n}{3}$, the number of its triangles. A sharper count is the subject of @exr:ogr-rademacher.

::: check chk:ogr-many-edges
1. Find a graph on 5 vertices with 6 edges and no triangle. Why does no such graph have 7 edges?
2. In the proof of @prop:ogr-triangle with $n = 6$, how many edges can touch $u$ or $v$?
3. Evaluate @eq:ogr-many-triangles for $K_4$ and compare with the number of triangles of $K_4$.
4. A graph on 8 vertices has 20 edges. How many triangles does @prop:ogr-many-triangles guarantee?
:::
