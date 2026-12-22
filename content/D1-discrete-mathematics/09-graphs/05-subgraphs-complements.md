---
title: Subgraphs and complements
---

A graph often contains a smaller graph that matters for a question: a triangle of friends, a path between two towns, the exams of one class. This section makes "contains" precise in two ways, and then turns a graph inside out with its complement.

## Subgraphs

::: definition def:subgraph (Subgraph)
A graph $H$ is a **subgraph** of a graph $G$ when $V(H) \subseteq V(G)$ and $E(H) \subseteq E(G)$. We write $H \subseteq G$. When $V(H) = V(G)$, the subgraph is [spanning]{.idx}.
:::

::: lean def:subgraph
:::

A subgraph keeps some vertices and some edges, and each edge that it keeps must keep its two ends, since $H$ is a graph. A spanning subgraph keeps all vertices and drops some edges. Chapter 11 looks for spanning subgraphs that are trees, and Chapter 12 for spanning subgraphs in which each vertex has degree 1.

::: definition def:induced-subgraph (Induced subgraph)
Let $G = (V, E)$ be a graph and $S \subseteq V$. The subgraph **induced** by $S$ is the graph $G[S]$ with the vertex set $S$ and as edges all edges of $G$ with both ends in $S$.
:::

::: lean def:induced-subgraph
:::

So $G[S]$ is the largest subgraph of $G$ with the vertex set $S$: it keeps every edge that it can. A subgraph $H$ of $G$ is an [induced subgraph]{.idx} when $H = G[V(H)]$. @fig:subgraph-induced shows the difference.

::: figure fig:subgraph-induced {fig=d1-subgraph-induced width=1.0}
Left: a graph $G$ with five vertices and seven edges. Middle: a subgraph $H$ with the vertex set $S = \{1, 2, 3, 4\}$ and the three edges $12$, $23$, $34$. The dashed edges $14$ and $13$ of $G$ join vertices of $S$ but are not in $H$, so $H$ is not induced. Right: the induced subgraph $G[S]$, which keeps all five edges of $G$ inside $S$.
:::

Two operations give induced subgraphs and spanning subgraphs. For a vertex $v$, the graph $G - v = G[V \setminus \{v\}]$ removes $v$ and all edges at $v$. For an edge $e$, the graph $G - e = (V, E \setminus \{e\})$ removes $e$ and keeps both its ends. Proofs by induction on the number of vertices often remove a vertex, as the proof of @thm:graph-havel-hakimi did.

A set $S$ of vertices is a [clique]{.idx} when $G[S]$ is complete, and an [independent set]{.idx} when $G[S]$ has no edges. In a graph of friends, a clique is a group in which all know each other, and an independent set is a group of strangers. Chapter 14 shows that every large graph has a large clique or a large independent set.

::: example ex:graph-subgraph-count (How many subgraphs?)
How many spanning subgraphs does $K_4$ have? A spanning subgraph is the choice of a subset of the 6 edges, so there are $2^6 = 64$. How many induced subgraphs does $K_4$ have with at least one vertex? An induced subgraph is the choice of a nonempty subset of the 4 vertices, so there are $2^4 - 1 = 15$, and each is a complete graph.
:::

## The complement

::: definition def:complement-graph (Complement)
The **complement** of a graph $G = (V, E)$ is the graph $\overline{G}$ with the same vertex set $V$ in which two different vertices are adjacent exactly when they are not adjacent in $G$.
:::

::: lean def:complement-graph
:::

The edges of $G$ and of $\overline{G}$ together are all the $\binom{n}{2}$ pairs, and no pair is in both. So
$$ \lvert E(G) \rvert + \lvert E(\overline{G}) \rvert = \binom{n}{2} , \qquad \deg_G(v) + \deg_{\overline{G}}(v) = n - 1 $$ {#eq:graph-complement-counts}
for each vertex $v$: each of the other $n - 1$ vertices is a neighbour of $v$ in exactly one of the two graphs. The complement of the complement is $G$ again. @fig:complement shows a graph with 6 edges and its complement with 4. The complement of $K_n$ is the empty graph on $n$ vertices. A clique of $G$ is an independent set of $\overline{G}$, and the converse holds too.

::: figure fig:complement {fig=d1-complement width=0.75}
Left: the graph $G$ with the cycle $1, 2, 3, 4, 5$ and the chord $13$. Right: its complement $\overline{G}$, with the four edges $14$, $24$, $25$, $35$ in colour and the edges of $G$ faint. Together the two graphs have all 10 pairs, and each vertex has 4 neighbours in the two graphs together.
:::

In @fig:complement, the degrees in $G$ are $3, 2, 3, 2, 2$ for the vertices $1, \dots, 5$, and in $\overline{G}$ they are $1, 2, 1, 2, 2$, which agrees with @eq:graph-complement-counts. Some graphs have the same shape as their complement. The cycle $C_5$ is one: its complement is the five-pointed star, which is again a cycle of length 5. Such a graph is [self-complementary]{.idx}, and @exr:graph-self-complementary finds which $n$ allow one.

::: example ex:graph-complement-bipartite (The complement of $K_{p,q}$)
The complement of $K_{p,q}$ has no edge between the sides, since $K_{p,q}$ has all of them. It has every edge inside each side, since $K_{p,q}$ has none. So it is a $K_p$ and a $K_q$ side by side, with no edge between them.
:::

::: pitfall pit:graph-subgraph-not-induced (A subgraph need not be induced)
"The graph $G$ contains a triangle" means that $K_3$ is a subgraph. "The graph $G$ contains $C_4$" means a subgraph, so a $K_4$ contains $C_4$, although no 4 vertices of $K_4$ induce a $C_4$. Some books say "contains" for induced subgraphs. Check which meaning a statement uses.
:::

::: check chk:graph-subgraphs
1. Let $G$ be the graph of @fig:subgraph-induced. Find $G[\{3, 4, 5\}]$ and $G - 3$.
2. How many edges does the complement of $C_6$ have, and what is its degree sequence?
3. Is every induced subgraph of a bipartite graph bipartite? Is every subgraph?
:::
