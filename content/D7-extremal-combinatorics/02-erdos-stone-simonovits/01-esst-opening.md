---
title: The octahedron
---

Write $K_{r+1}(t)$ for the [[complete-multipartite-graph|complete multipartite graph]] with $r + 1$ parts of size $t$, as D3 does. The octahedron is $K_3(2) = K_{2,2,2}$. Two vertices are adjacent unless they are opposite, so there are $\binom{6}{2} - 3 = 12$ edges. Its [[chromatic-number|chromatic number]] is 3: the three opposite pairs are the color classes, and it contains triangles.

## Six vertices

For $n = 6$ we look at the missing edges. A graph $G$ on 6 vertices contains $K_{2,2,2}$ exactly when its missing edges lie inside three disjoint pairs. This says that no two missing edges share a vertex.

::: example ex:esst-six (The number $\operatorname{ex}(6, K_{2,2,2}) = 13$)
If $G$ has 14 or 15 edges, then at most one edge is missing, and $G$ contains the octahedron. Let $G$ have 13 edges, so two edges are missing. If they are disjoint, then $G$ contains the octahedron. If they share a vertex $v$, then $v$ is not adjacent to two vertices. In the octahedron each vertex misses only one other vertex, so $G$ does not contain it. This is the graph of @fig:esst-opening (b), and $\operatorname{ex}(6, K_{2,2,2}) = 13$.
:::

The number 13 is far above $6^2/4 = 9$, the extremal number of the triangle. For $n = 6$ the octahedron needs almost all edges, so the small case says little about large $n$.

## Two bounds for large $n$

The [[turan-graph|Turán graph]] $T_2(n)$ is bipartite and has $\lfloor n^2/4 \rfloor$ edges. Each of its subgraphs is bipartite, and the octahedron is not. So
$$ \operatorname{ex}(n, K_{2,2,2}) \ge \left\lfloor \frac{n^2}{4} \right\rfloor . $$
We can add a few edges to $T_2(n)$ for free. The [[bipartite-graph|bipartite]] subgraphs of the octahedron have at most 8 edges. Indeed, if a set of $s$ vertices is one side, the number of edges between the sides is at most $4s$ and at most $4(6 - s)$. For $s = 3$ the three vertices have degree sum 12 and at least 2 edges among themselves, so at most $12 - 4 = 8$ edges leave the set. So at least $12 - 8 = 4$ edges of an octahedron lie inside the two sides, and a bipartite graph with 3 more edges contains no octahedron.

From above, a graph with more than $n^2/4$ edges has one triangle by Mantel's theorem (@thm:tur-mantel). An octahedron is a triangle in which each vertex is replaced by two vertices. We call such a graph a *blow-up* of the triangle, and @sec:esst-blowup gives the definition. If triangles were rare, then a blow-up would cost much more than a triangle. @prop:tur-triangle-count says that they are not rare: with $n$ vertices and $m = (\frac{1}{4} + \varepsilon) n^2$ edges there are at least
$$ \frac{m (4m - n^2)}{3n} \ge \frac{\frac{1}{4} n^2 \cdot 4 \varepsilon n^2}{3n} = \frac{\varepsilon n^3}{3} $$
triangles. This is a positive part of all $\binom{n}{3}$ triples. A dense set of triples, seen as a hypergraph, contains a complete 3-partite one with 2 vertices in each class. Its 8 triples are the 8 triangles of an octahedron. So
$$ \operatorname{ex}(n, K_{2,2,2}) = \frac{n^2}{4} + o(n^2) . $$

## The plan

The argument has three steps, and each is a section.

1. Above the threshold for $H$ there are many copies of $H$: a positive part of all sets of $v(H)$ vertices. This is @sec:esst-density.
2. A hypergraph with a positive part of all $k$-sets contains each complete $k$-partite hypergraph of a fixed size. This is @sec:esst-partite.
3. So a blow-up of $H$ has the same threshold as $H$, up to $o(n^2)$. This is @sec:esst-blowup.

@sec:esst-logarithm asks how large the blow-up can be, and @sec:esst-second-term asks for the size of the term $o(n^2)$ for the octahedron. The last sections turn to hypergraphs, where even the first term is unknown for the smallest case.

::: check chk:esst-opening
1. How many vertices, edges and triangles does $K_3(t)$ have?
2. A graph on 7 vertices misses only the 4 edges of a 4-cycle. Does it contain an octahedron?
3. Which of the three steps of the plan fails if we ask for one octahedron in a graph with $\lfloor n^2/4 \rfloor + 1$ edges?
:::
