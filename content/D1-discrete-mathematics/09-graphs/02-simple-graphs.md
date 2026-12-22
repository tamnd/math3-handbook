---
title: Simple graphs
---

This section gives the definition of a graph that the rest of the volume uses, and the words that go with it. The most important word is the degree of a vertex: the number of edges at it.

## Vertices and edges

::: definition def:simple-graph (Simple graph)
A **simple graph** $G = (V, E)$ is a finite set $V$ and a set $E$ of 2-element subsets of $V$. The elements of $V$ are the **vertices** of $G$, and the elements of $E$ are the **edges** of $G$. We write $V(G)$ and $E(G)$ for the two sets when several graphs are in play.
:::

::: lean def:simple-graph
:::

An edge $\{u, v\}$ is a set of two different vertices, so a simple graph has no loops. It is an element of the set $E$, so no edge appears twice. From now on, **graph** means simple graph, and multigraphs come back only where a section says so. We usually write $n = \lvert V \rvert$ and $m = \lvert E \rvert$, and we write the edge $\{u, v\}$ as $uv$ for short. Then $uv$ and $vu$ are the same edge.

::: definition def:graph-adjacent (Adjacent, neighbour)
Let $G = (V, E)$ be a graph. Two vertices $u$ and $v$ are **adjacent** when $uv \in E$. Then $u$ is a [neighbour]{.idx} of $v$, the edge $uv$ [joins]{.idx} $u$ and $v$, and $u$ and $v$ are the [ends]{.idx} of the edge. The **neighbourhood** of $v$ is the set $N(v) = \{u \in V : uv \in E\}$ of its neighbours.
:::

::: lean def:graph-adjacent
:::

A graph is the same thing as a relation with two properties. Let $R$ be a [[relation]] on $V$ with $u \mathrel{R} v$ exactly when $uv \in E$. Then $R$ is [[symmetric-relation|symmetric]], since $uv = vu$, and no vertex is related to itself, since there are no loops. Conversely, a symmetric relation on a finite set $V$ in which no element is related to itself gives a graph: take as edges the sets $\{u, v\}$ with $u \mathrel{R} v$. So the two views carry the same information. The view by sets is better for counting edges, and the view by relations is better for proofs about adjacency.

::: example ex:graph-small (A graph with five vertices)
Let $V = \{1, 2, 3, 4, 5\}$ and $E = \{12, 13, 23, 34, 45\}$. This is the graph on the left of @fig:adjacency in the last section of this chapter: a triangle $1, 2, 3$ with a tail $3, 4, 5$. Here $N(3) = \{1, 2, 4\}$ and $N(5) = \{4\}$. The vertices 1 and 4 are not adjacent, and they have the neighbour 3 in common.
:::

A graph on $n$ vertices has at most $\binom{n}{2} = n(n-1)/2$ edges, since each edge is a 2-subset of $V$ and there are $\binom{n}{2}$ of these. The graph with all of them is the complete graph of @sec:special-graphs.

## Degree

::: definition def:degree (Degree)
The **degree** of a vertex $v$ in a graph $G$ is the number of its neighbours, $\deg(v) = \lvert N(v) \rvert$. It is also the number of edges that contain $v$. When we need to name the graph, we write $\deg_G(v)$.
:::

::: lean def:degree
:::

A vertex of degree 0 is [isolated]{.idx}. The smallest degree of $G$ is $\delta(G)$ and the largest is $\Delta(G)$. The **degree sequence** of $G$ is the list of the degrees of its vertices, written in decreasing order. For the graph of @ex:graph-small the degrees of $1, 2, 3, 4, 5$ are $2, 2, 3, 2, 1$, so its degree sequence is $(3, 2, 2, 2, 1)$, with $\delta(G) = 1$ and $\Delta(G) = 3$.

::: definition def:graph-regular (Regular graph)
A graph is **regular** of degree $k$, or $k$-regular, when each of its vertices has degree $k$.
:::

::: lean def:graph-regular
:::

A 0-regular graph has no edges. A 1-regular graph is a set of edges with no common ends, such as the pairs of dancers on a dance floor. A 2-regular graph is a union of cycles, as Chapter 10 proves. A 3-regular graph is also called [cubic]{.idx}, after the cube, whose corners and edges form a 3-regular graph with 8 vertices.

The degree is a number that each vertex can know by itself: a person at a party knows how many hands they shook. Many questions about graphs are questions about degrees. Can 9 people each shake 3 hands? Must two people at a party have shaken the same number of hands? The next section answers the first question for all graphs at once, and @exr:graph-same-degree answers the second.

::: pitfall pit:graph-n-and-m (The letters n and m)
In this volume $n$ is the number of vertices and $m$ the number of edges, unless the text says otherwise. Some books use $p$ and $q$, or $\lvert G \rvert$ and $\lVert G \rVert$. A graph with $n$ vertices has $m \le n(n-1)/2$; a bound such as $m \le n$ holds for some families of graphs, as trees, and fails for others.
:::

::: check chk:graph-simple
1. List the neighbourhoods of the five vertices of @ex:graph-small, and check that $\lvert N(v) \rvert$ gives the degrees $2, 2, 3, 2, 1$.
2. A graph has the vertex set $\{a, b, c, d\}$ and every pair except $ad$ as an edge. Find its degree sequence, $\delta(G)$ and $\Delta(G)$.
3. Is the relation "is a neighbour of" an equivalence relation? Which of the three properties does it have?
:::
