---
title: Trees and forests
---

A tree is a graph that holds together and has nothing more than it needs to hold together. This section gives the definition, counts the edges of trees and forests, and proves that six descriptions of a tree agree.

## Definitions

::: definition def:tree (Tree)
A **tree** is a connected graph with no cycle.
:::

::: lean def:tree
:::

::: definition def:forest (Forest)
A **forest** is a graph with no cycle. A graph with no cycle is also called [acyclic]{.idx}.
:::

::: lean def:forest
:::

Each component of a forest is a connected graph with no cycle, so it is a tree, and a forest is a union of trees with no common vertices. The path $P_n$ and the star $K_{1,n-1}$ are trees. The cycle $C_n$ is not, and neither is $K_n$ for $n \ge 3$. The graph with one vertex is a tree, and the graph with no vertex is not, since it has no component and we do not call it connected.

## Counting the edges

By @prop:conn-edges-components a graph with $n$ vertices, $m$ edges and $c$ components has $c \ge n - m$, so $m \ge n - c$. Forests are exactly the graphs where this bound is reached.

::: proposition prop:tree-forest-edges (The edges of a forest)
Let $G$ be a graph with $n$ vertices, $m$ edges and $c$ components. Then $m = n - c$ if $G$ is a forest, and $m > n - c$ if $G$ has a cycle.
:::

::: proof
We use two facts from Chapter 10. An edge lies on no cycle exactly when it is a bridge (@prop:conn-bridge-cycle). The proof of @prop:conn-edges-components shows that a new edge lowers the number of components by at most 1, so the removal of a bridge raises it by exactly 1.

Let $G$ be a forest. We use induction on $m$. For $m = 0$ each vertex is a component, and $c = n$. For $m \ge 1$ take an edge $e$. It lies on no cycle, so it is a bridge, and $G - e$ is a forest with $m - 1$ edges and $c + 1$ components. By induction $m - 1 = n - (c + 1)$, so $m = n - c$.

Let $G$ have a cycle, and let $e$ be an edge of the cycle. Then $e$ is not a bridge, so $G - e$ has $n$ vertices, $m - 1$ edges and $c$ components. By @prop:conn-edges-components, $c \ge n - (m - 1)$, so $m \ge n - c + 1$.
:::

::: lean prop:tree-forest-edges
:::

A tree is a connected forest, so a tree with $n$ vertices has exactly $n - 1$ edges. A forest of 3 trees on 20 vertices has 17 edges, whatever the shape of the trees.

## Six descriptions of a tree

::: theorem thm:tree-characterizations (Descriptions of a tree)
Let $G$ be a graph with $n \ge 1$ vertices and $m$ edges. The following statements are equivalent.

1. $G$ is connected and has no cycle.
2. For each two vertices $u$ and $v$, $G$ has exactly one path from $u$ to $v$.
3. $G$ is connected, and $m = n - 1$.
4. $G$ has no cycle, and $m = n - 1$.
5. $G$ is connected, and each edge of $G$ is a bridge.
6. $G$ has no cycle, and for each two vertices $u$ and $v$ that are not adjacent, $G + uv$ has a cycle.
:::

::: proof
1, 3 and 4 are equivalent. If 1 holds, $G$ is a forest with $c = 1$, so $m = n - 1$ by @prop:tree-forest-edges, and 3 and 4 hold. If 3 holds, then $c = 1$ and $m = n - c$, so $G$ has no cycle by @prop:tree-forest-edges. If 4 holds, $G$ is a forest, so $m = n - c$, and $m = n - 1$ gives $c = 1$.

1 and 5 are equivalent, since an edge is a bridge exactly when it lies on no cycle (@prop:conn-bridge-cycle).

2 implies 5. By 2 the graph is connected. Let $uv$ be an edge. The path $(u, v)$ is the only path from $u$ to $v$, so $G - uv$ has no path from $u$ to $v$, and $uv$ is a bridge.

5 implies 2. By 5 the graph is connected, so a path from $u$ to $v$ exists. Suppose $P$ and $Q$ are two different paths from $u$ to $v$. Follow both from $u$. At each vertex of $Q$ only one edge of $Q$ goes on, so if all edges of $P$ were edges of $Q$, then $P$ would follow $Q$ step by step, and $P = Q$. So $P$ has an edge $xy$ that is not on $Q$, with $x$ before $y$ on $P$. In $G - xy$ there is a walk from $x$ to $y$: along $P$ back from $x$ to $u$, along $Q$ to $v$, and along $P$ back from $v$ to $y$. So $xy$ is not a bridge, against 5.

1 and 6 are equivalent. Let 1 hold, and let $u$, $v$ be vertices that are not adjacent. A path from $u$ to $v$ and the new edge $vu$ form a cycle of $G + uv$. Conversely, let 6 hold, and suppose $u$ and $v$ lie in different components. A cycle of $G + uv$ must use the new edge, since $G$ has no cycle, and the rest of the cycle is a path from $u$ to $v$ in $G$. This contradicts the choice of $u$ and $v$. So $G$ is connected, and 1 holds.
:::

::: lean thm:tree-characterizations
:::

Statement 5 says that a tree is a connected graph that is minimal: no edge can go. Statement 6 says that a tree is a graph with no cycle that is maximal: no edge can come in. Statement 3 is the one to use when you count, and statement 2 is the one to use when you walk in a tree.

::: example ex:tree-check (Testing for a tree)
A graph has the vertices $1, \dots, 7$ and the edges $12$, $23$, $24$, $45$, $56$, $57$. It has $6 = 7 - 1$ edges, and a search from 1 reaches all vertices, so it is a tree by statement 3. Add the edge $36$. By statement 6 there is now a cycle: the path $(3, 2, 4, 5, 6)$ of the tree closes with the edge $63$.
:::

::: pitfall pit:tree-edge-count (Two conditions, not one)
A graph with $n$ vertices and $n - 1$ edges need not be a tree. The disjoint union of a triangle and a single vertex has 4 vertices and 3 edges, and it is neither connected nor free of cycles. Statements 3 and 4 each need their second condition.
:::

::: check chk:tree-forests
1. A forest has 50 vertices and 42 edges. How many trees does it have?
2. Is the graph with the vertices $1, \dots, 6$ and the edges $12$, $13$, $23$, $45$, $56$ a tree? Which statements of @thm:tree-characterizations fail?
3. Show that a tree with at least one edge is bipartite.
:::
