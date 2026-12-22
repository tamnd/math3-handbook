---
title: Spanning trees
---

Every connected graph has a tree inside it that reaches all its vertices. This section proves this in two ways, and shows how to change one such tree into another.

::: definition def:spanning-tree (Spanning tree)
A **spanning tree** of a graph $G$ is a subgraph of $G$ that is a tree and contains all vertices of $G$.
:::

::: lean def:spanning-tree
:::

::: theorem thm:spanning-tree-exists (Spanning trees exist)
A graph has a spanning tree if and only if it is connected.
:::

::: proof
A spanning tree is connected and contains all vertices, so a walk between two vertices in the tree is a walk in $G$. So a graph with a spanning tree is connected.

Let $G$ be connected. While the graph has a cycle, remove one edge of a cycle. The removed edge is not a bridge (@prop:conn-bridge-cycle), so the graph stays connected. The process stops, since there are only $m$ edges, and it ends with a connected graph on all vertices with no cycle.
:::

::: lean thm:spanning-tree-exists
:::

A second proof builds the tree directly. Run breadth-first search from a vertex $s$ (@alg:bfs). Each vertex $v \ne s$ gets a parent, and the $n - 1$ edges from the vertices to their parents form a subgraph $T$. Following parents from $v$ leads back to $s$, since each step lowers the distance by 1. So $T$ is connected, with $n$ vertices and $n - 1$ edges, and it is a tree by @thm:tree-characterizations. Depth-first search gives a spanning tree in the same way. @fig:spanning-tree shows that the two trees can differ.

::: figure fig:spanning-tree {fig=d1-spanning-tree width=0.75}
Two spanning trees of the cube $Q_3$, coloured, with the other edges in grey. Left: the tree of breadth-first search from $s$. Right: the tree of depth-first search from $s$, which is a path through all eight vertices.
:::

For a graph that is not connected, the same argument gives a [spanning forest]{.idx}: a spanning tree in each component. The search of `Components` in `examples/D1/bfs` finds one.

## Exchanging edges

A graph has in general many spanning trees. The next fact shows how to move from one to another, one edge at a time, and it is the tool for the next section.

::: proposition prop:tree-exchange (Exchange of edges)
Let $T$ be a spanning tree of $G$, and let $e = uv$ be an edge of $G$ that is not in $T$. Then $T + e$ has exactly one cycle, formed by $e$ and the path from $u$ to $v$ in $T$. For each edge $f$ on this cycle, $T + e - f$ is a spanning tree of $G$.
:::

::: proof
A cycle of $T + e$ must use $e$, since $T$ has none. The rest of the cycle is a path from $v$ to $u$ in $T$, and by @thm:tree-characterizations there is only one. Let $f$ be an edge of this cycle. Then $f$ is not a bridge of $T + e$ (@prop:conn-bridge-cycle), so $T + e - f$ is connected. It has $n$ vertices and $n - 1$ edges, so it is a tree.
:::

::: lean prop:tree-exchange
:::

## How many?

The number of spanning trees of $G$ is written $\tau(G)$. A tree has one spanning tree, itself. In $C_n$ the spanning trees are $C_n$ with one edge removed, so $\tau(C_n) = n$. @sec:cayley-formula proves that $\tau(K_n) = n^{n-2}$.

::: example ex:tree-count-small (Spanning trees of a small graph)
Let $G$ be $K_4$ with one edge $xy$ removed. A spanning tree has 3 of the 5 edges, and there are $\binom{5}{3} = 10$ sets of 3 edges. A set fails exactly when it contains a triangle. $G$ has two triangles, and each is a set of 3 edges. So $\tau(G) = 10 - 2 = 8$.
:::

::: check chk:tree-spanning
1. How many spanning trees does $K_{1,n}$ have? And the graph of two triangles with one common vertex?
2. A connected graph has 10 vertices and 14 edges. How many edges must be removed to get a spanning tree?
3. In @fig:spanning-tree, find an edge $e$ outside the left tree and the cycle that it closes. Which edges $f$ can leave in exchange?
:::
