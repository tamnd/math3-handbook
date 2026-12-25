---
title: Graphs and bouquets
---

Chapter 1 proved that a connected finite graph has the homotopy type of a wedge of circles (@prop:htpy-graph-wedge). With @prop:svk-wedge we now know the group of that wedge. This section sets up graphs with any number of edges, and computes the group of a graph directly from a maximal tree, with a free basis that we can read off the picture.

## Graphs and trees

::: definition def:svk-graph (Graph) {lean="none: this library has no graphs as spaces yet"}
A **topological graph** $X$ is given by a set $X^0$ of vertices, a set $E$ of edges, and for each edge $e$ a start and an end in $X^0$, which may be equal. As a space, $X$ is a quotient of the disjoint union of $X^0$ and of one copy $I_e$ of $I$ for each edge. In it, $0 \in I_e$ is glued to the start of $e$ and $1 \in I_e$ to its end. The image of $I_e$ is the closed edge $e$.
:::

By the definition of the quotient topology, a set $W \subseteq X$ is open exactly when its preimage in each $I_e$ is open, and $W \cap X^0$ is open in the discrete space $X^0$, which is no condition. The same holds for closed sets. A *subgraph* is a union of vertices and closed edges that contains the ends of its edges. By the test above, each subgraph is closed. A finite graph is the finite graph of Chapter 1. A graph is connected exactly when it is path-connected. The reason is that each point lies on a path to a vertex, and the vertices that a path can reach from one vertex span an open and closed subgraph.

A *tree* is a connected graph in which no closed walk of positive length runs through distinct edges, as in Chapter 1. A finite tree is contractible (@lem:htpy-tree). A tree with infinitely many edges is contractible too. The induction of @lem:htpy-tree no longer ends, and @exr:svk-tree-contractible gives another proof, for all trees [@hatcher2002, Section 1.A].

::: definition def:svk-maximal-tree (Maximal tree) {lean="none: Mathlib has spanning trees only for simple graphs"}
A **maximal tree** of a graph $X$ is a subgraph that is a tree and contains every vertex of $X$.
:::

A tree $T$ in $X$ that contains every vertex is maximal among the subgraphs of $X$ that are trees. An edge of $X$ outside $T$ has both its ends in $T$, so adding it to $T$ makes a closed walk through distinct edges. The converse is the next lemma, which also proves that maximal trees exist.

::: lemma lem:svk-maximal-tree (Maximal trees exist) {lean="none: Mathlib has spanning trees only for simple graphs"}
Each connected graph $X$ has a maximal tree.
:::

::: proof
Order the subgraphs of $X$ that are trees by inclusion. A single vertex is one of them. The union of a chain of trees is a tree. It is connected, since any two of its points lie in one tree of the chain. It has no cycle, since a closed walk through distinct edges uses finitely many edges, which all lie in one tree of the chain. By Zorn's lemma (@thm:cho-zorn) there is a tree $T$ that is maximal under inclusion. Suppose that a vertex of $X$ is not in $T$. Since $X$ is connected, some edge $e$ has one end in $T$ and the other end $v$ outside $T$. Otherwise the vertices of $T$ with the edges between them, and the other vertices with the edges between them, would be two disjoint nonempty subgraphs, both closed, with union $X$. Then $T \cup e$ is a tree larger than $T$, which is not possible.
:::

For a finite graph, Chapter 1 builds a maximal tree by adding one edge at a time, with no need for Zorn's lemma. A finite tree with $V$ vertices has $V - 1$ edges. @fig:svk-maximal-tree shows a maximal tree in a graph with $5$ vertices.

::: figure fig:svk-maximal-tree {fig=g5-svk-maximal-tree width=0.75}
A graph with $5$ vertices and $7$ edges. The four thick edges form a maximal tree $T$. The three thin edges $e_1$, $e_2$ and $e_3$ lie outside $T$. Each gives the loop $\gamma_{e_i}$ that runs in $T$ from $x_0$ to the start of $e_i$, along $e_i$, and back in $T$. The group of the graph is free on these three loops.
:::

## The group of a graph

Let $X$ be a connected graph, $T$ a maximal tree and $x_0$ a vertex. For each edge $e$ outside $T$ let $\gamma_e$ be the following loop at $x_0$. It runs in $T$ to the start of $e$, then along $e$, and then in $T$ back from the end of $e$ to $x_0$. The paths in $T$ are unique up to homotopy with fixed ends. Indeed, $T$ is contractible (@exr:svk-tree-contractible), so its group is trivial (@thm:fgrp-homotopy-invariance). For two paths $p$ and $p'$ in $T$ with the same ends, the loop $p \cdot \bar{p}'$ is nullhomotopic, so $p \simeq p'$. Thus the class $[\gamma_e]$ depends only on $e$.

::: theorem thm:svk-graph-free (The group of a graph is free) {lean="none: the proof needs the theorem of Seifert and van Kampen, which Mathlib does not have"}
Let $X$ be a connected graph with a maximal tree $T$. Then $\pi_1(X, x_0)$ is the free group with the basis $[\gamma_e]$, for the edges $e$ of $X$ that are not in $T$.
:::

::: proof
We use that $T$ is contractible, which @exr:svk-tree-contractible proves for an infinite tree. If each edge lies in $T$, then $X = T$ is contractible and its group is the free group on no letters. Otherwise, let $Y$ be a subgraph that contains all vertices. Let $N(Y)$ be the union of $Y$ and of the points of the other edges at distance less than $\frac13$ from an end, measured in $I_e$. Its preimage in each $I_e$ is open, so $N(Y)$ is open. Shrinking the short end pieces of these edges into their ends is a deformation retraction of $N(Y)$ onto $Y$. It comes from a homotopy of the disjoint union that respects the gluing. The preimage of $N(Y)$ is open and saturated, so the quotient map restricts to a quotient map onto $N(Y)$, as in @ex:htpy-punctured-torus, and @cor:htpy-quotient-homotopy applies.

For each edge $e$ outside $T$ let $A_e = N(T \cup e) = N(T) \cup e$. These sets are open and cover $X$, each contains $x_0$, and for $e \neq f$ each double and each triple intersection is $N(T)$. The set $N(T)$ retracts onto $T$, so it is path-connected and simply connected. The set $A_e$ retracts onto $T \cup e$. The proof of @lem:htpy-graph-hep, for the single edge $e$, shows that $(T \cup e, T)$ has the homotopy extension property. By @thm:htpy-collapse the quotient map $T \cup e \to (T \cup e)/T$ is a homotopy equivalence. The quotient is the edge $e$ with its two ends glued, a circle (@prop:spq-circle), and it sends $\gamma_e$ to the loop that runs once round. So $\pi_1(A_e) \cong \mathbb{Z}$, generated by $[\gamma_e]$ (@thm:fgrp-circle, @thm:fgrp-homotopy-invariance). By @thm:svk-van-kampen, with trivial $N$, $\pi_1(X)$ is the free product of these copies of $\mathbb{Z}$, which is the free group on the $[\gamma_e]$ (@ex:svk-free-group).
:::

This is the proof that A3 promised in its notes: the fundamental group of a graph is free.

::: corollary cor:svk-graph-rank (The rank of a graph) {lean="none: the proof needs the group of a graph, which this library has not stated yet"}
A connected finite graph with $V$ vertices and $E$ edges has the group $F_{E - V + 1}$. Two connected finite graphs have the same homotopy type exactly when they have the same number $E - V$.
:::

::: proof
A maximal tree has $V - 1$ edges, so $E - V + 1$ edges lie outside it, and @thm:svk-graph-free applies. If two graphs have the same $E - V$, both have the homotopy type of a wedge of $E - V + 1$ circles (@prop:htpy-graph-wedge). If they have the same homotopy type, their groups are isomorphic (@thm:fgrp-homotopy-invariance), and the rank of a free group is determined by the group (@prop:pres-rank).
:::

The graph of @fig:svk-maximal-tree has $7 - 5 + 1 = 3$ free generators. The complete graph on $4$ vertices has $E = 6$ and $V = 4$, so its group is $F_3$. The theta graph has $E = 3$ and $V = 2$, and its group is $F_2$, in agreement with @ex:svk-figure-eight.

::: definition def:svk-bouquet (Bouquet of circles) {lean="none: Mathlib has no bouquet of circles"}
The **bouquet of circles** indexed by a set $J$ is the wedge $\bigvee_{j \in J} S^1$. As a graph it has one vertex and one edge for each $j \in J$, with both ends at the vertex.
:::

The bouquet has the group $F(J)$, by @thm:svk-graph-free with the tree of one vertex, or by @prop:svk-wedge. The proof of @prop:htpy-graph-wedge also works for an infinite connected graph $X$, with @lem:htpy-graph-hep on all edges at once and @exr:svk-tree-contractible: $X$ has the homotopy type of the bouquet $X / T$ on the edges outside $T$.

## The Cayley graph of the free group

The Cayley graph $\Gamma$ of $F_2$ for the generators $a$ and $b$ (@def:cos-cayley-graph) is a graph in the sense of @def:svk-graph. Its vertices are the elements of $F_2$, and for each $w$ it has an edge labelled $a$ from $w$ to $w a$ and an edge labelled $b$ from $w$ to $w b$. A3 showed that $\Gamma$ is a tree: a walk from $1$ that does not turn back reads a reduced word, and two different reduced words name different elements. @fig:svk-cayley-tree draws the vertices at distance at most $4$ from $1$. The number of reduced words of length $n \ge 1$ is $4 \cdot 3^{n - 1}$, since the first letter has $4$ choices and each later letter $3$. So the ball of radius $4$ has $1 + 4 + 12 + 36 + 108 = 161$ vertices.

::: figure fig:svk-cayley-tree {fig=g5-svk-cayley-tree width=0.75}
The Cayley graph of $F_2$ to the depth $4$. The vertex $1$ is in the centre. Horizontal edges carry the letter $a$, vertical edges the letter $b$, and the edges shrink by half at each step, so that the tree does not meet itself. Each vertex of $\Gamma$ has four neighbours.
:::

Map each vertex of $\Gamma$ to the point $x_0$ of $S^1 \vee S^1$, each edge labelled $a$ once round the loop $a$, and each edge labelled $b$ once round the loop $b$. This map $p \colon \Gamma \to S^1 \vee S^1$ is continuous, by the test for open sets above. A path in $S^1 \vee S^1$ that runs through the loops in the order of a word lifts to the walk in $\Gamma$ from $1$ that reads the same word. The lift is a loop exactly when the word reduces to $1$, that is, when the path is nullhomotopic. Chapter 4 makes this precise: $p$ is the universal covering of the figure eight, and its covering graphs give a proof of the Nielsen-Schreier theorem (@thm:pres-nielsen-schreier).

::: check chk:svk-graphs
1. Find $E - V + 1$ for the graph of the edges of a triangular prism, with $6$ vertices and $9$ edges.
2. In @fig:svk-maximal-tree, replace the tree by another maximal tree. Does the number of free generators change?
3. In the Cayley graph of $F_2$, how many vertices lie at distance exactly $3$ from $1$, and which reduced word names the vertex reached by the walk $a$, $b$, $b^{-1}$, $a$?
:::
