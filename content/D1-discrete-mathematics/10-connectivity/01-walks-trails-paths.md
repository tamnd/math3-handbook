---
title: Walks, trails, paths and cycles
---

A traveller in a graph goes from a vertex to a neighbour, then to a neighbour of that one, and so on. The list of vertices that she passes is a walk. This section names the kinds of walks by what they may repeat, and shows that each walk between two vertices contains a path between them.

## Four kinds of walks

::: definition def:walk (Walk)
Let $G$ be a graph and $k \ge 0$. A **walk** of length $k$ in $G$ is a list $W = (v_0, v_1, \dots, v_k)$ of vertices in which $v_{i-1} v_i$ is an edge for each $i = 1, \dots, k$. It is a walk from $v_0$ to $v_k$, and the edges $v_{i-1} v_i$ are its steps. The walk is [closed]{.idx} when $v_k = v_0$.
:::

::: lean def:walk
:::

The length counts steps, not vertices. A walk of length 0 is one vertex and no step. A walk may use an edge several times, and it may go back along the edge that it used last.

::: definition def:trail (Trail)
A **trail** is a walk that uses no edge twice: the edges $v_{i-1} v_i$ for $i = 1, \dots, k$ are all different.
:::

::: lean def:trail
:::

::: definition def:path (Path)
A **path** is a walk whose vertices $v_0, v_1, \dots, v_k$ are all different.
:::

::: lean def:path
:::

::: definition def:cycle (Cycle)
A **cycle** of length $k \ge 3$ is a closed walk $(v_0, v_1, \dots, v_k = v_0)$ in which $v_0, \dots, v_{k-1}$ are all different.
:::

::: lean def:cycle
:::

A path is a trail: two equal steps would need a repeated vertex. A cycle is a closed trail, since its length is at least 3. @fig:walk-trail-path at the start of the chapter shows the three kinds in one graph.

The vertices and edges of a path of length $k$ form a subgraph of $G$ that is isomorphic to the path graph $P_{k+1}$ of Chapter 9. In the same way a cycle of length $k$ gives a subgraph isomorphic to $C_k$. So "a path in $G$" and "a subgraph of $G$ that is a path graph" mean the same thing, and we use both views. A cycle can start at any of its vertices and go in either direction: the $2k$ lists that we get this way are one cycle.

The length of a cycle is at least 3 because a closed walk $(u, v, u)$ is not a cycle in any useful sense: it goes along one edge and back. In a multigraph, two edges between $u$ and $v$ form a cycle of length 2, and a loop is a cycle of length 1. In this chapter graphs are simple except in @sec:eulerian-trails.

## From walks to paths

::: proposition prop:walk-contains-path (Walks contain paths)
If a graph has a walk from $u$ to $v$, then it has a path from $u$ to $v$, whose vertices and edges are among those of the walk. The path has at most the length of the walk.
:::

::: proof
Among all walks from $u$ to $v$ that use only vertices and edges of the given walk, take one of the smallest length, $W = (v_0, \dots, v_k)$. Suppose two of its vertices are equal, $v_i = v_j$ with $i < j$. Then $(v_0, \dots, v_i, v_{j+1}, \dots, v_k)$ is a walk from $u$ to $v$ of length $k - (j - i) < k$, since $v_i = v_j$ is adjacent to $v_{j+1}$. It uses only the vertices and edges of $W$. This contradicts the choice of $W$, so the vertices of $W$ are all different, and $W$ is a path.
:::

::: lean prop:walk-contains-path
:::

The proof cuts out the part of the walk between two visits of the same vertex. Repeat the cut until no vertex appears twice. For the walk $(1, 2, 5, 2, 3)$ of @fig:walk-trail-path, the vertex 2 appears at the places 1 and 3, and the cut gives the path $(1, 2, 3)$.

The same idea finds cycles in closed walks. A closed walk can have no cycle at all, as $(u, v, u)$ shows. A closed walk of odd length is different.

::: proposition prop:conn-odd-closed-walk (Odd closed walks contain odd cycles)
Every closed walk of odd length contains a cycle of odd length: the vertices and edges of the cycle are among those of the walk.
:::

::: proof
We use [[strong-induction|strong induction]] on the length $k$ of the closed walk $(v_0, \dots, v_k = v_0)$. The length is at least 3, since a closed walk of length 1 would be a loop. If $v_0, \dots, v_{k-1}$ are all different, the walk is a cycle of odd length. If not, take $v_i = v_j$ with $0 \le i < j \le k - 1$. The walk splits into two closed walks, $(v_i, v_{i+1}, \dots, v_j)$ of length $j - i$, and $(v_j, \dots, v_k = v_0, v_1, \dots, v_i)$ of length $k - (j - i)$. The two lengths add up to the odd number $k$, so one of them is odd, and it is shorter than $k$ and at least 1. By induction it contains an odd cycle.
:::

::: lean prop:conn-odd-closed-walk
:::

::: pitfall pit:conn-walk-length (Length counts edges)
A walk of length $k$ has $k + 1$ entries in its list. The path graph $P_n$ has $n$ vertices and length $n - 1$. When you count the steps of a path, do not count its vertices.
:::

::: check chk:conn-walks
1. In the graph of @fig:walk-trail-path, is $(1, 2, 3, 4, 5, 6, 1)$ a cycle? Is $(2, 3, 4, 5, 2, 1)$ a trail, a path, or neither?
2. Shorten the walk $(6, 5, 2, 1, 6, 5, 4)$ to a path by the cut of @prop:walk-contains-path.
3. Give a closed walk of even length in $K_3$ that is not a cycle and contains one.
:::
