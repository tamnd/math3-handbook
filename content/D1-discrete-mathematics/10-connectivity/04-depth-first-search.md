---
title: Depth-first search and bridges
---

A person in a maze with a ball of string uses another strategy than the wave of the last section. She walks on as long as she finds a corridor that she has not used, and when she is stuck she follows the string back to the last place with a new corridor. This is **depth-first search**. It finds the same vertices as breadth-first search, but its tree has a property that the other tree does not have, and this property finds the weak edges of a graph.

## The search

Depth-first search is shortest to write as a function that calls itself.

::: algorithm alg:dfs (Depth-first search from s)
1. call $\mathrm{visit}(s)$, where $\mathrm{visit}(u)$ does the following:
2. $\quad$ mark $u$ as seen
3. $\quad$ for each neighbour $v$ of $u$ that is not seen:
4. $\quad\quad$ set $\mathrm{parent}(v) = u$ and call $\mathrm{visit}(v)$
:::

::: lean alg:dfs
:::

```go file=examples/D1/dfs/dfs.go region=dfs
var visit func(u int)
visit = func(u int) {
    seen[u] = true
    order = append(order, u)
    for _, v := range g.Neighbors(u) {
        if !seen[v] {
            parent[v] = u // the edge uv goes into the tree
            visit(v)      // go deeper before the next neighbour of u
        }
    }
}
visit(s)
```

The call $\mathrm{visit}(v)$ ends only when every vertex that it can reach through vertices not seen before is seen. Then the loop at $u$ goes on with the next neighbour. The search marks each vertex once and reads each adjacency list once, so its time is proportional to $n + m$, as for breadth-first search. It finds exactly the vertices that are reachable from $s$, and so it also finds the components.

The tree edges $v\,\mathrm{parent}(v)$ form the [depth-first tree]{.idx}. We draw it with $s$ on top and each vertex below its parent, as in @fig:dfs-tree. A vertex $a$ is an [ancestor]{.idx} of $v$ when $a$ lies on the way up from $v$ to $s$ along parents. The vertices that $\mathrm{visit}(a)$ marks are $a$ and the vertices below it, its [descendants]{.idx}.

::: figure fig:dfs-tree {fig=d1-dfs-tree width=0.5}
Depth-first search from $s$, with the neighbours of each vertex taken in increasing order. The numbers give the order in which the search marks the vertices. The tree edges are in colour. Each dashed edge joins a vertex to an ancestor.
:::

::: proposition prop:conn-dfs-ancestor (No cross edges)
Let $T$ be the tree of a depth-first search of a connected graph $G$. For each edge $uv$ of $G$, one of $u$ and $v$ is an ancestor of the other.
:::

::: proof
Say the search marks $u$ before $v$. When $\mathrm{visit}(u)$ starts, $v$ is not seen. The call $\mathrm{visit}(u)$ looks at its neighbour $v$ before it ends. At that time either $v$ is already seen, and then it was marked during $\mathrm{visit}(u)$, or it is not, and then $\mathrm{visit}(u)$ calls $\mathrm{visit}(v)$. In both cases $v$ is marked during $\mathrm{visit}(u)$, so $v$ is a descendant of $u$.
:::

::: lean prop:conn-dfs-ancestor
:::

Breadth-first search has the opposite property: its non-tree edges join vertices in the same layer or in two neighbouring layers, and never a vertex to an ancestor two or more layers up.

## Bridges

Some edges hold a graph together more than others. In @fig:components, the removal of any one edge of the path in the middle cuts the component in two, but the removal of an edge of the cycle on the left does not.

::: definition def:bridge (Bridge)
An edge $e$ of a graph $G$ is a **bridge** when $G - e$ has more components than $G$.
:::

::: lean def:bridge
:::

By the proof of @prop:conn-edges-components, the removal of one edge raises the number of components by at most 1. So a bridge $uv$ splits one component into exactly two, one with $u$ and one with $v$.

::: proposition prop:conn-bridge-cycle (Bridges and cycles)
An edge $e = uv$ is a bridge if and only if no cycle of $G$ contains $e$.
:::

::: proof
Suppose a cycle contains $e$. The rest of the cycle is a path from $u$ to $v$ in $G - e$. Each walk of $G$ that uses $e$ can go along this path instead, so the reachability relation of $G - e$ is that of $G$, and $e$ is not a bridge.

Suppose $e$ is not a bridge. Then $u$ and $v$ lie in one component of $G - e$, since they do in $G$ and the components of $G$ stay whole. So $G - e$ has a path $(v, \dots, u)$ from $v$ to $u$. Together with the edge $uv$ it is a cycle: its vertices are different, and its length is at least 3, since the path does not use $e$ and so has length at least 2.
:::

::: lean prop:conn-bridge-cycle
:::

A graph whose degrees are all even has no bridge: in @exr:conn-bridge-even you show it by counting odd degrees in the two parts. A road network with no bridges survives the closure of any one road.

## Finding bridges in one search

Test each edge with a search of $G - e$ to find all bridges, in time proportional to $m(n + m)$. One depth-first search is enough, by an idea of Tarjan [@tarjan1972]. By @prop:conn-dfs-ancestor, every edge that is not in the tree goes from a vertex up to an ancestor, and it closes a cycle with the tree path between the two. Such a [back edge]{.idx} from below $v$ to above $v$ puts the tree edge from $v$ to its parent on a cycle. Conversely, suppose no back edge climbs from the descendants of $v$ to a vertex above $v$. Then the only edge from the descendants of $v$ to the rest of the graph is the tree edge to the parent of $v$, and it is a bridge.

So the search numbers the vertices in the order in which it marks them. For each $v$ it computes $\mathrm{low}(v)$, the smallest number that the descendants of $v$ reach by one back edge, or the number of $v$ itself if this is smaller. The tree edge from $u$ down to $v$ is a bridge exactly when $\mathrm{low}(v)$ is larger than the number of $u$. The function `Bridges` of `examples/D1/dfs` computes $\mathrm{low}(v)$ at the end of $\mathrm{visit}(v)$, from the values of the children of $v$ and the back edges at $v$. In @fig:dfs-tree, the tree edges from the vertex with the number 3 down to 4 and from 2 down to 8 are the bridges.

::: pitfall pit:conn-dfs-deep (Too many nested calls)
The recursive search calls $\mathrm{visit}$ inside $\mathrm{visit}$, once for each vertex of the longest path from the root in the tree. On a path with a million vertices this is a million calls. Go grows its stack as needed, but many languages stop with an error. A search that keeps its own stack avoids the problem.
:::

::: check chk:conn-dfs
1. Run depth-first search on $C_5$ from one vertex. Which edge is not in the tree, and which vertices does it join?
2. Which edges of $P_n$ are bridges? Which edges of $C_n$?
3. In a graph with $n$ vertices, $m$ edges and $c$ components, how many edges do the depth-first trees of all components have together?
:::
