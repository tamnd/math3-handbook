---
title: The second term
---

For a graph $H$ with $\chi(H) = 3$ we know that $\operatorname{ex}(n, H) = \frac{n^2}{4} + o(n^2)$. What is the size of the term $o(n^2)$? For the triangle it is 0 when $n$ is even. For the octahedron it is not even linear: we can add about $n^{3/2}$ edges to the Turán graph. The construction puts a graph without a 4-cycle into one part and a matching into the other.

The *join* of two graphs on disjoint vertex sets $A$ and $B$ has all edges of the two graphs and all pairs $ab$ with $a \in A$ and $b \in B$.

::: theorem thm:esst-octahedron (A lower bound for the octahedron)
For every $n \ge 2$,
$$ \operatorname{ex}(n, K_{2,2,2}) \ge \left\lfloor \frac{n^2}{4} \right\rfloor + \operatorname{ex}\left( \left\lceil \frac{n}{2} \right\rceil, C_4 \right) + \left\lfloor \frac{n}{4} \right\rfloor . $$
So $\operatorname{ex}(n, K_{2,2,2}) \ge \frac{n^2}{4} + \left( \frac{\sqrt{2}}{8} + o(1) \right) n^{3/2}$ as $n \to \infty$.
:::

::: proof
Let $A$ have $\lceil n/2 \rceil$ vertices with a $C_4$-free graph with $\operatorname{ex}(\lceil n/2 \rceil, C_4)$ edges. Let $B$ have $\lfloor n/2 \rfloor$ vertices with a matching of $\lfloor \lfloor n/2 \rfloor / 2 \rfloor = \lfloor n/4 \rfloor$ edges. Let $G$ be the join, as in @fig:esst-octahedron. The number of pairs between $A$ and $B$ is $\lceil n/2 \rceil \lfloor n/2 \rfloor = \lfloor n^2/4 \rfloor$, so $G$ has the number of edges in the theorem.

Suppose that $G$ contains an octahedron $O$ with the vertex set $X$. We count the vertices of $X$ in $A$.

*At least four in $A$.* Take four vertices of $X \cap A$. The two other vertices of $O$ are opposite or adjacent. If they are opposite, the four vertices form two opposite pairs, and $O$ has a 4-cycle on them. If they are adjacent, the four vertices are $x, x', y, z$ with $x$ opposite to $x'$ and $y$, $z$ from the two other pairs. Then $x y x' z$ is a 4-cycle of $O$. In both cases the graph on $A$ contains $C_4$, a contradiction.

*At most three in $A$.* Then three vertices of $X$ lie in $B$. In $O$ each vertex misses only one other vertex. So among three vertices at most one pair is missing, and some vertex is adjacent to the two others. In a matching no vertex has two neighbors, a contradiction.

For the second claim, @thm:tur-c4 gives $\operatorname{ex}(\lceil n/2 \rceil, C_4) = (\frac{1}{2} + o(1)) (\frac{n}{2})^{3/2}$, and $\frac{1}{2} \cdot 2^{-3/2} = \frac{\sqrt{2}}{8}$. The terms $\lfloor n/4 \rfloor$ and $\lfloor n^2/4 \rfloor - \frac{n^2}{4}$ are $o(n^{3/2})$.
:::

::: figure fig:esst-octahedron {fig=d7-esst-octahedron width=1}
The construction. (a) For $n = 9$ the part $A$ has 5 vertices with 6 edges and no 4-cycle, and $B$ has 4 vertices with a matching. With the 20 pairs between the parts this makes 28 edges. (b) An octahedron with four vertices in $A$ has a 4-cycle there. (c) An octahedron with three vertices in $B$ has a path with 3 vertices there.
:::

::: example ex:esst-octahedron-small (Exact values up to $n = 9$)
The values $\operatorname{ex}(m, C_4)$ for $m = 3, 4, 5$ are 3, 4 and 6. For $m = 3$ this is the triangle, for $m = 4$ a triangle with one more edge, and for $m = 5$ two triangles with a common vertex. @thm:esst-octahedron gives
$$ 9 + 3 + 1 = 13, \qquad 12 + 4 + 1 = 17, \qquad 16 + 4 + 2 = 22, \qquad 20 + 6 + 2 = 28 $$
edges for $n = 6, 7, 8, 9$. For $n = 6$ this is the number of @ex:esst-six. A search over the possible sets of missing edges gives $\operatorname{ex}(7, K_{2,2,2}) = 17$ (@sec:esst-computing). Now @eq:esst-average with $k = 2$ gives
$$ \operatorname{ex}(8, K_{2,2,2}) \le \left\lfloor \frac{8 \cdot 17}{6} \right\rfloor = 22, \qquad \operatorname{ex}(9, K_{2,2,2}) \le \left\lfloor \frac{9 \cdot 22}{7} \right\rfloor = 28 . $$
So the construction is best for $n = 6, 7, 8, 9$. For $n = 10$ the two bounds are 33 and 35.
:::

## How good is the construction?

Erdős and Simonovits proved that the construction is best for all large $n$ [@erdossimonovits1971]. Each extremal graph for the octahedron on $n \ge n_0$ vertices is the join of an extremal graph for $C_4$ and an extremal graph for the path with 3 vertices, that is, a largest matching. The two parts have $\frac{n}{2} + o(n)$ vertices. We state this theorem without proof. A proof starts with stability, as in Chapter 1: an extremal graph is close to $T_2(n)$, and then the few edges inside the parts are studied.

With @thm:tur-c4 the stated theorem gives the second term. If the parts have $a$ and $n - a$ vertices, the number of edges is at most
$$ a (n - a) + \operatorname{ex}(a, C_4) + \frac{n - a}{2} \le \frac{n^2}{4} + \left( \frac{1}{2} + o(1) \right) \left( \frac{n}{2} \right)^{3/2} + \frac{n}{2} . $$
So $\operatorname{ex}(n, K_{2,2,2}) = \frac{n^2}{4} + (\frac{\sqrt{2}}{8} + o(1)) \, n^{3/2}$. The second term of a graph with chromatic number 3 is a problem on [[bipartite-graph|bipartite graphs]], here on the 4-cycle. Chapter 3 studies such problems.

::: pitfall pit:esst-both-parts (One rich part only)
It is not possible to put a $C_4$-free graph with many edges into both parts. If each part has a vertex with two neighbors inside its part, then the two paths with 3 vertices and all pairs between them form a graph that contains the octahedron. The two ends of each path are one opposite pair, and the two middle vertices are the third pair.
:::

::: check chk:esst-second-term
1. The join of two paths with 3 vertices has 13 edges. Which edge can we remove such that the octahedron is left?
2. What does @thm:esst-octahedron give for $n = 12$, with $\operatorname{ex}(6, C_4) = 7$?
3. Why does the term $n^{3/2}$ not contradict @thm:esst-erdos-stone?
:::
