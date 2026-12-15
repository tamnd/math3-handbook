---
title: Exercises
---

::: exercise exr:graph-degrees {level=1}
A graph has the vertices $a, b, c, d, e, f$ and the edges $ab$, $ac$, $bc$, $bd$, $cd$, $de$, $ef$.

1. Find the degree of each vertex, the degree sequence, $\delta(G)$ and $\Delta(G)$.
2. Check @thm:handshake for this graph.
3. Which vertices have an odd degree? Check that their number is even.
:::

::: exercise exr:graph-complement-count {level=1}
A graph $G$ has 8 vertices and 11 edges, and its degree sequence is $(4, 4, 3, 3, 3, 2, 2, 1)$.

1. How many edges does $\overline{G}$ have?
2. What is the degree sequence of $\overline{G}$?
3. Can $G$ be isomorphic to $\overline{G}$?
:::

::: exercise exr:graph-special-counts {level=1}
For each graph, give the number of vertices, the number of edges and the degree of each vertex: $K_n$, $P_n$, $C_n$, $K_{p,q}$, $Q_d$ and the Petersen graph. Which of them are regular?
:::

::: exercise exr:graph-iso-small {level=1}
Decide for each pair whether the graphs are isomorphic. Give an isomorphism or an invariant that differs.

1. $C_4$ and $K_{1,3}$.
2. $C_4$ and $K_{2,2}$.
3. $C_6$ and two disjoint triangles, each with its own three vertices.
4. $K_4$ minus one edge, and $C_4$ with one diagonal.
:::

::: exercise exr:graph-adjacency-matrix {level=1}
1. Write the adjacency lists and the adjacency table of $K_{1,3}$, with the centre as vertex 1.
2. A graph on $\{1, 2, 3, 4, 5\}$ has the adjacency table with the rows $01001$, $10100$, $01010$, $00101$, $10010$. Draw it and name it.
:::

::: exercise exr:graph-no-3331 {level=2}
1. Show that no graph has the degree sequence $(3, 3, 3, 1)$.
2. Show that no graph has the degree sequence $(5, 5, 4, 3, 2, 1)$.
3. Is there a multigraph with the degrees $3, 3, 3, 1$?
:::

::: exercise exr:graph-labelled-count {level=2}
1. How many graphs on the vertex set $\{1, \dots, n\}$ have exactly $m$ edges?
2. Use part 1 to give a second proof of @prop:graph-count-labelled.
3. How many graphs on $\{1, \dots, 5\}$ have exactly 5 edges? How many of them are cycles $C_5$?
:::

::: exercise exr:graph-same-degree {level=2}
Let $G$ be a graph with $n \ge 2$ vertices.

1. Show that two vertices of $G$ have the same degree. (Hint: the degrees lie in $\{0, \dots, n - 1\}$, but 0 and $n - 1$ cannot both occur.)
2. For each $n \ge 2$, find a graph in which exactly two vertices have the same degree.
:::

::: exercise exr:graph-bipartite-edges {level=2}
1. Show that a bipartite graph with $n$ vertices has at most $n^2 / 4$ edges.
2. For which graphs does equality hold?
:::

::: exercise exr:graph-regular-exists {level=2}
Let $0 \le r \le n - 1$. Show that there is an $r$-regular graph on $n$ vertices exactly when $nr$ is even. (Hint: place the vertices around a circle and join each vertex to the nearest ones.)
:::

::: exercise exr:graph-petersen {level=2}
Use @def:graph-petersen.

1. Show that the Petersen graph has 10 vertices and 15 edges and is 3-regular.
2. Show that it has no triangle.
3. Show that two vertices that are not adjacent have exactly one common neighbour. Deduce that the graph has no cycle $C_4$ as a subgraph.
:::

::: exercise exr:graph-triangle-six {level=3}
Let $G$ be a graph on 6 vertices.

1. Show that $G$ or $\overline{G}$ contains a triangle. (Hint: a vertex $v$ has 5 neighbours in $G$ and $\overline{G}$ together, so it has at least 3 in one of them.)
2. Give a graph on 5 vertices such that neither it nor its complement contains a triangle.
:::

::: exercise exr:graph-self-complementary {level=3}
A graph is self-complementary when $G \cong \overline{G}$.

1. Show that a self-complementary graph on $n$ vertices has $n(n-1)/4$ edges, and deduce that $n \equiv 0$ or $1 \pmod 4$.
2. Find a self-complementary graph on 4 vertices and one on 5 vertices.
3. Find a self-complementary graph on 8 vertices. (Hint: replace each vertex of $P_4$ by two vertices.)
:::

::: exercise exr:graph-hypercube {level=3}
Let $d \ge 1$.

1. Show that $Q_d$ is bipartite, with the words with an even number of 1s on one side.
2. Show that two different vertices of $Q_d$ have 0 or 2 common neighbours.
3. Count the cycles $C_4$ in $Q_d$.
:::

::: exercise exr:graph-unlabelled-four {level=3}
1. Draw the 11 graphs on 4 vertices up to isomorphism, ordered by the number of edges.
2. Pair each graph with its complement. Which of them are self-complementary?
3. For each of the 11 graphs, count the labelled graphs on $\{1, 2, 3, 4\}$ in its class, and check that the counts add up to $2^6$.
:::

::: exercise exr:graph-havel-hakimi-compute {level=3 compute=true}
A list $d_1 \ge \dots \ge d_n \ge 0$ of integers is a candidate degree sequence when each $d_i \le n - 1$.

1. Use `IsGraphic` from `examples/D1/havelhakimi` to count the graphic candidates for $n = 1, \dots, 9$.
2. Count the candidates with an even sum. Which share of them is graphic for $n = 9$?
3. Check your counts for $n \le 4$ by hand, with the 11 graphs of @exr:graph-unlabelled-four.
:::

::: exercise exr:graph-erdos-gallai {level=4}
Let $d_1 \ge d_2 \ge \dots \ge d_n \ge 0$ be integers with an even sum. Erdős and Gallai showed in 1960 that the list is graphic exactly when for each $k = 1, \dots, n$
$$ \sum_{i=1}^{k} d_i \le k(k-1) + \sum_{i=k+1}^{n} \min(d_i, k) . $$

1. Show that the condition is necessary. (Hint: count the ends of the edges at the first $k$ vertices; an edge inside the set gives 2, and an edge to a vertex $i > k$ gives 1.)
2. Show that the condition holds for $(3, 3, 3, 3)$ and fails for $(4, 4, 4, 1, 1)$, and find the first $k$ at which it fails.
3. Prove that the condition is sufficient. (Hint: use induction on the sum. Subtract 1 from $d_n$ and from the last entry before $d_n$ that equals $d_1$, and show that the new list satisfies the condition again [@choudum1986].)
:::
