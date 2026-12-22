---
title: Directed graphs and their storage
---

A one-way street, a link from one web page to another, and the rule that a task must wait for another task all have a direction. A graph whose edges have directions is a directed graph. D3 treats directed graphs in depth. This chapter needs only the words of the next definition.

::: definition def:gra-digraph (Directed graph)
A directed graph $G = (V, E)$ is a finite set $V$ of vertices and a set $E$ of ordered pairs $(u, v)$ of different vertices, the arcs. The arc $(u, v)$ leaves its tail $u$ and enters its head $v$. Then $v$ is an out-neighbour of $u$, and $u$ is an in-neighbour of $v$. The out-degree $d^+(u)$ is the number of arcs that leave $u$, and the in-degree $d^-(v)$ is the number of arcs that enter $v$.

A directed walk from $u$ to $v$ is a sequence of vertices $u = v_0, v_1, \dots, v_k = v$ in which each $(v_{i-1}, v_i)$ is an arc. Its length is $k$, and $k = 0$ is allowed. It is a directed path if its vertices are different, and a directed cycle if $k \ge 2$, $v_k = v_0$ and the vertices $v_0, \dots, v_{k-1}$ are different. The vertex $v$ is reachable from $u$ if there is a directed walk from $u$ to $v$.
:::

::: lean def:gra-digraph
:::

We write $n = |V|$ and $m = |E|$, and in this chapter "path" and "cycle" always mean directed ones. Each arc leaves one vertex and enters one vertex, so $\sum_u d^+(u) = \sum_v d^-(v) = m$. The two arcs $(u, v)$ and $(v, u)$ are different, and both may be present, so $m \le n(n - 1)$. A walk from $u$ to $v$ contains a path from $u$ to $v$: as in @prop:walk-contains-path, cut out the part between two visits of the same vertex until no vertex repeats.

## Lists of arcs and the table

A program stores a directed graph in one of two ways. The vertices are $0, \dots, n - 1$. The [[adjacency-list|adjacency lists]] keep, for each vertex $u$, a list $\mathrm{Out}(u)$ of the arcs that leave $u$. They take $O(n + m)$ words, and a program visits the out-neighbours of $u$ in $O(1 + d^+(u))$ steps. The $n$ by $n$ table has the entry 1 at row $u$ and column $v$ when $(u, v)$ is an arc, and 0 otherwise. It takes $n^2$ entries, and it answers the question "is $(u, v)$ an arc?" in $O(1)$ steps. A scan of the out-neighbours of $u$ reads the whole row, in $n$ steps.

Most graphs of practice have far fewer than $n^2$ arcs, so the algorithms of this chapter use the lists. They visit each list once, and their running time contains the term $n + m$. The table is the natural form for the all-pairs methods of @sec:gra-all-pairs, which fill a table of $n^2$ entries anyway.

The reverse graph $G^R$ has the same vertices and the arc $(v, u)$ for each arc $(u, v)$ of $G$. One pass over the lists of $G$ builds the lists of $G^R$ in $O(n + m)$ steps. A vertex $v$ reaches $u$ in $G^R$ exactly when $u$ reaches $v$ in $G$, since a walk reversed is a walk of the reverse graph.

The Go type of this chapter keeps lists of weighted arcs. The weights are used from @sec:gra-bellman-ford on, and the searches ignore them.

```go file=examples/D12/graphs/digraph.go region=digraph-type
// Arc is an arc to the vertex To with the weight W.
type Arc struct {
    To int
    W  int
}

// Digraph is a directed graph on the vertices 0, ..., n-1. Out[u] lists the arcs
// that leave u, in the order in which they were added. The algorithms of the
// package do not need loops or parallel arcs, but the type allows them.
type Digraph struct {
    Out [][]Arc
}
```

The methods `N`, `M`, `Reverse` and `InDegrees` give $n$, $m$, the reverse graph and the list of in-degrees, each in $O(n + m)$ steps.

## Breadth-first search and reachability

Breadth-first search (@alg:bfs) needs no change for a directed graph. Line 4 reads "each out-neighbour $v$ of $u$" instead of "each neighbour". The proof of @thm:bfs-distance uses only that the search moves along edges from $u$ to $v$, so it holds word for word with arcs. When the search from $s$ stops, it has found exactly the vertices that $s$ reaches, and $\mathrm{dist}(v)$ is the least length of a path from $s$ to $v$. Each vertex enters the queue at most once and each list is read at most once, so the search takes $O(n + m)$ steps.

So one search answers "which vertices does $s$ reach?" in linear time. The question "which vertices reach $t$?" is one search from $t$ in the reverse graph. To know the reachability of all pairs, $n$ searches take $O(n(n + m))$ steps. @sec:gra-all-pairs gives a method with $O(n^3)$ steps that is short to write.

Reachability in a directed graph is not symmetric. In the graph with the single arc $(u, v)$, the vertex $u$ reaches $v$ but $v$ does not reach $u$. So reachability does not split the vertices into classes as the connected components of D1 do (@def:connected-component). @sec:gra-strong finds the classes of the symmetric relation "each reaches the other".

::: check chk:gra-digraphs
1. A directed graph has the vertices $1, 2, 3, 4$ and the arcs $(1, 2), (2, 3), (3, 1), (3, 4)$. Give the in-degrees and out-degrees, and the vertices that 4 reaches.
2. Write the lists of the reverse graph.
3. Which vertices reach 4? Use one search.
:::
