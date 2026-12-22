---
title: Factor-critical graphs
---

In @fig:gmat-opening each odd component falls short of a perfect matching by one vertex, whichever vertex it gives up. Such graphs are the pieces of the structure theorem of @sec:gmat-gallai-edmonds.

## Factor-critical graphs and odd ears

::: definition def:gmat-factor-critical (Factor-critical graph)
A graph $G$ is **factor-critical** when $G - v$ has a perfect matching for every vertex $v$ of $G$.
:::

::: lean def:gmat-factor-critical
:::

The graph $K_1$, the odd cycles and the complete graphs $K_{2k+1}$ are factor-critical. A factor-critical graph has an odd number of vertices. It is also connected. If $G$ had two components $K$ and $L$, then $G - v$ with $v \in K$ would make $\lvert L \rvert$ even, and $G - u$ with $u \in L$ would make $\lvert L \rvert$ odd. A bipartite graph with at least two vertices is not factor-critical: the removal of a vertex of the smaller side leaves sides of different sizes.

Ears describe these graphs, as they describe the 2-connected graphs in Chapter 1. Recall from @def:kcon-ear-decomposition that an ear of a subgraph $H$ is a path with its two ends in $H$ and its inner vertices outside $H$. A closed ear of $H$ is a cycle with exactly one vertex in $H$.

::: definition def:gmat-odd-ear (Odd ear decomposition)
An **odd ear decomposition** of a graph $G$ is a sequence $P_0, P_1, \dots, P_k$ of subgraphs whose union is $G$. Here $P_0$ is a single vertex, and each $P_i$ with $i \ge 1$ is an ear or a closed ear of $P_0 \cup \dots \cup P_{i-1}$ with an odd number of edges.
:::

::: lean def:gmat-odd-ear
:::

An ear with $\ell$ edges brings $\ell - 1$ new vertices, an even number. So a graph with an odd ear decomposition has an odd number of vertices, and the decomposition has $m - n + 1$ ears after $P_0$. @fig:gmat-odd-ears shows an odd ear decomposition with four ears.

::: figure fig:gmat-odd-ears {fig=d3-gmat-odd-ears width=0.45}
An odd ear decomposition: $P_0 = w$, the closed ear $P_1 = w\,x\,y\,w$, the ear $P_2 = x\,p\,q\,y$, the closed ear $P_3 = w\,s\,t\,w$ and the ear $P_4 = qs$. Each has an odd number of edges.
:::

::: theorem thm:gmat-factor-critical-ears (Lovász's ear theorem) {lean="none: Mathlib has no odd ear decompositions; the proof is long"}
A graph is factor-critical if and only if it has an odd ear decomposition. Then for each vertex $w$ there is an odd ear decomposition with $P_0 = w$.
:::

::: proof
Adding an odd ear or an odd closed ear to a factor-critical graph gives a factor-critical graph (@exr:gmat-factor-critical-ears). By induction on the number of ears, a graph with an odd ear decomposition is factor-critical, since $K_1$ is.

For the converse let $G$ be factor-critical, let $w$ be a vertex, and let $M$ be a perfect matching of $G - w$. Call a subgraph $H$ good when it has an odd ear decomposition with $P_0 = w$, and each edge of $M$ with an end in $H$ is an edge of $H$. The subgraph $\{w\}$ is good, since $w$ is free. Let $H$ be a good subgraph with the largest number of edges. We show $H = G$.

If an edge $uv$ of $G$ with $u, v \in H$ is not in $H$, then it is an odd ear of $H$ with one edge. It is not in $M$, so $H + uv$ is good, a contradiction. So if $H \ne G$, then $G$ has a vertex outside $H$, and since $G$ is connected, an edge $uv$ with $u \in H$ and $v \notin H$. The vertex $v$ is not $w$, so $M$ covers it. Let $M'$ be a perfect matching of $G - v$.

In the symmetric difference $M \triangle M'$ the vertex $v$ has degree 1, since only $M$ covers it, and so does $w$. Every other vertex has degree 0 or 2. So the component of $v$ is a path $Q$ from $v$ to $w$ whose edges lie alternately in $M$ and $M'$. Let $z$ be the first vertex of $Q$ in $H$. The edge of $Q$ that enters $z$ is not in $M$, since $H$ is good, so it is in $M'$. The part of $Q$ from $v$ to $z$ starts with an edge of $M$ and ends with one of $M'$, so it has an even number of edges.

Then $P = u\,v\,Q[v, z]$ has an odd number of edges, its inner vertices lie outside $H$, and its ends $u$ and $z$ lie in $H$. It is an ear of $H$, or a closed ear when $u = z$. Each new vertex has its $M$-edge on $P$, so $H \cup P$ is good, a contradiction.
:::

@fig:gmat-odd-ears is factor-critical by the theorem. For instance $G - q$ has the perfect matching $\{xp, wy, st\}$.

## Gallai's lemma

A vertex $v$ is missed by some maximum matching of $G$ if and only if $\nu(G - v) = \nu(G)$. In a factor-critical graph every vertex has this property. For connected graphs the converse holds. This lemma of Gallai is the step from single vertices to the structure of @sec:gmat-gallai-edmonds.

::: lemma lem:gmat-gallai (Gallai's lemma) {lean="none: Mathlib has no matching number; the proof is long"}
Let $G$ be connected, and let every vertex of $G$ be missed by some maximum matching. Then $G$ is factor-critical.
:::

::: proof
If some maximum matching misses only one vertex, then $\nu(G) = (n - 1)/2$. For each $v$, a maximum matching that misses $v$ misses no other vertex, so it is a perfect matching of $G - v$. So suppose that every maximum matching misses at least two vertices.

Among all maximum matchings $M$ and pairs $u, v$ of vertices that $M$ misses, choose one with the smallest distance between $u$ and $v$. If $u$ and $v$ were adjacent, $M + uv$ would be a larger matching, so the distance is at least 2. Let $w$ be the neighbour of $u$ on a shortest path from $u$ to $v$. Then $w$ is closer than $u$ to $v$. The matching $M$ covers $w$, since otherwise $u$ and $w$ would be a closer pair.

Let $N$ be a maximum matching that misses $w$, with as many edges in common with $M$ as possible. If $N$ missed $u$ or $v$, then $w$ with that vertex would be a closer pair. So $N$ covers $u$ and $v$. The matchings $M$ and $N$ miss the same number of vertices. Two vertices missed by $M$ are covered by $N$, so besides $w$ some vertex $x$ is missed by $N$ and covered by $M$.

In $M \triangle N$ the vertex $x$ has degree 1. So it is an end of a path $P$ whose edges lie alternately in $M$ and $N$, starting with the $M$-edge at $x$. If $P$ ends with an edge of $M$, it is an augmenting path for $N$, which is impossible. So $P$ ends with an edge of $N$, at a vertex that $M$ misses. Then $P$ has as many edges of $M$ as of $N$, and $N' = N \triangle P$ is a maximum matching. The vertex $w$ is not on $P$: it has degree 1, and it is neither $x$ nor the end of $P$, which $M$ misses. So $N'$ misses $w$ and has more edges in common with $M$ than $N$, a contradiction.
:::

::: check chk:gmat-factor-critical
1. Give odd ear decompositions of $C_5$ and of $K_5$.
2. Find a perfect matching of $G - w$ and of $G - t$ for the graph of @fig:gmat-odd-ears.
3. A graph has a vertex of degree 1 and at least three vertices. Show that it is not factor-critical.
:::
