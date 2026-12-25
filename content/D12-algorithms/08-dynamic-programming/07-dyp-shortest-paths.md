---
title: Shortest paths as dynamic programs
---

## Three tables of Chapter 6

The shortest path algorithms of Chapter 6 are dynamic programs, and their subproblems explain their running times.

- In an acyclic graph, the subproblem of a vertex $v$ is the distance from $s$ to $v$, and its arcs are the arcs into $v$. The topological order (@def:gra-topological) is an order of the subproblem graph, and @alg:gra-dag-paths fills the table in $O(n + m)$ steps.
- With cycles, the distances to the vertices depend on each other, and the subproblem graph would have a cycle. Bellman-Ford adds a count of arcs: let $d_k(v)$ be the least weight of a walk from $s$ to $v$ with at most $k$ arcs. Then $d_k(v) = \min\bigl(d_{k-1}(v), \min_{(u, v)} (d_{k-1}(u) + w(u, v))\bigr)$, and $k \le n - 1$ is enough when there is no negative cycle. This is @alg:gra-bellman-ford, with $n$ rounds of $m$ relaxations.
- Floyd-Warshall restricts the inner vertices. Let $d_k(i, j)$ be the least weight of a path from $i$ to $j$ whose inner vertices lie in $\{1, \dots, k\}$. A best such path uses $k$ once or not at all, so $d_k(i, j) = \min\bigl(d_{k-1}(i, j), d_{k-1}(i, k) + d_{k-1}(k, j)\bigr)$. The table has $n^3$ entries, each in $O(1)$ steps (@alg:gra-floyd-warshall).

In each case the new parameter $k$ cuts the cycles of the subproblem graph, as $j$ did for the prefixes in @sec:dyp-intervals.

## The principle of optimality

All the proofs of this chapter use one property: a part of an optimal solution is an optimal solution of a subproblem. Bellman called this the principle of optimality [@bellman1957]. For paths it reads as follows.

::: proposition prop:dyp-optimality (Subpaths of shortest paths)
Let $G$ be a directed graph with arc weights and no cycle of negative weight. If $P$ is a shortest path from $s$ to $t$, and $u$ comes before $v$ on $P$, then the part of $P$ from $u$ to $v$ is a shortest path from $u$ to $v$.
:::

::: proof
Write $P$ as $P_1 P_2 P_3$, with $P_2$ the part from $u$ to $v$. If a path $Q$ from $u$ to $v$ had a smaller weight than $P_2$, then the walk $P_1 Q P_3$ would have a smaller weight than $P$. A walk from $s$ to $t$ that repeats a vertex contains a cycle, and removing the cycle does not increase the weight, since no cycle is negative. Repeat until the walk is a path. This gives a path from $s$ to $t$ lighter than $P$, which is false.
:::

::: lean prop:dyp-optimality
:::

The principle fails for the longest simple path, a path with no repeated vertex and the largest number of arcs. A longest simple path from $s$ to $t$ may contain a part from $u$ to $v$ that is not the longest from $u$ to $v$. Also, two longest parts need not join to a simple path, since they can share a vertex (@exr:dyp-longest-path). The subproblems are no longer independent: the best route from $u$ to $v$ depends on the vertices that the rest of the path has used. To remember those vertices, the state must hold a set, as in @thm:dyp-held-karp, and the table becomes exponential. In an acyclic graph no path can repeat a vertex, the principle holds again, and the longest path takes $O(n + m)$ steps.

::: check chk:dyp-shortest-paths
1. Write $d_k(v)$ for $k = 0, 1, 2, 3$ for the path $s \to a \to b \to c$ with all weights 1.
2. Where does the proof of @prop:dyp-optimality use that no cycle is negative?
:::
