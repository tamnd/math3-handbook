---
title: Directed graphs recalled
---

Chapter 1 defined a directed graph $D$ by its vertices and its arcs (@def:kcon-directed-graph). An arc $uv$ goes from its tail $u$ to its head $v$, and $D$ may have both arcs $uv$ and $vu$. The out-degree $\deg^{+}(v)$ counts the arcs that leave $v$, and the in-degree $\deg^{-}(v)$ counts the arcs that enter $v$. This section adds walks and cycles, and orders the vertices of a directed graph without directed cycles.

## Walks, paths and cycles

A [directed walk]{.idx} from $v_0$ to $v_k$ is a sequence of vertices $v_0, v_1, \dots, v_k$ in which each $v_{i-1}v_i$ is an arc. Its length is $k$, the number of arcs. It is a directed path when its vertices are different. It is a [directed cycle]{.idx} when $k \ge 2$, $v_k = v_0$ and the vertices $v_0, \dots, v_{k-1}$ are different. So the two arcs $uv$ and $vu$ form a directed cycle of length 2. We say that $u$ [reaches]{.idx} $v$ when $D$ has a directed path from $u$ to $v$. Each vertex reaches itself.

A directed walk from $u$ to $v$ contains a directed path from $u$ to $v$: cut out the part between two visits of the same vertex, and repeat. In the same way, a closed directed walk of positive length contains a directed cycle.

The handshake lemma of Chapter 1 (@eq:kcon-directed-handshake) has a local form. For a set $X$ of vertices, let $a^{+}(X)$ be the number of arcs with the tail in $X$ and the head outside $X$. Let $a^{-}(X)$ be the number of arcs with the head in $X$ and the tail outside $X$.

::: proposition prop:dig-degree-sum (Degree sums)
Let $D$ be a directed graph with $m$ arcs. Then $\sum_{v} \deg^{+}(v) = \sum_{v} \deg^{-}(v) = m$. Moreover, for every set $X$ of vertices,
$$ \sum_{v \in X} \bigl(\deg^{+}(v) - \deg^{-}(v)\bigr) = a^{+}(X) - a^{-}(X) . $$ {#eq:dig-degree-sum}
:::

::: proof
Each arc adds 1 to the out-degree of its tail and 1 to the in-degree of its head, so both sums are $m$. In @eq:dig-degree-sum, an arc with both ends in $X$ adds $1 - 1 = 0$ to the left side. An arc that leaves $X$ adds 1, an arc that enters $X$ adds $-1$, and an arc with no end in $X$ adds nothing.
:::

::: lean prop:dig-degree-sum
:::

## Directed acyclic graphs

::: definition def:dig-topological-order (Directed acyclic graph and topological order)
A **directed acyclic graph** is a directed graph with no directed cycle. A **topological order** of a directed graph $D$ is an order $v_1, v_2, \dots, v_n$ of its vertices such that every arc goes forward: for each arc $v_i v_j$ we have $i < j$.
:::

::: lean def:dig-topological-order
:::

A [source]{.idx} is a vertex with in-degree 0, and a [sink]{.idx} is a vertex with out-degree 0. In a topological order the first vertex is a source and the last is a sink.

::: theorem thm:dig-topological-order (Topological orders) {lean="none: this library has only that a graph with a topological order is acyclic, not the converse"}
A directed graph has a topological order if and only if it is acyclic.
:::

::: proof
Let $v_1, \dots, v_n$ be a topological order. Along a directed cycle the index of the vertex grows at each arc, so it cannot come back to its start. So $D$ is acyclic.

Conversely, let $D$ be acyclic with $n \ge 1$ vertices. First, $D$ has a source. Take a longest directed path $P$, with the first vertex $u$. An arc $wu$ with $w$ on $P$ closes a directed cycle, and an arc $wu$ with $w$ off $P$ gives a longer path. So no arc enters $u$. Now use induction on $n$. Put the source $u$ first. The graph $D - u$ is acyclic, so it has a topological order by induction, and we put it after $u$. Every arc at $u$ leaves $u$, so it goes forward.
:::

The proof is an algorithm. It removes a source again and again, and it fails exactly when the graph has a directed cycle. A. B. Kahn gave it in 1962 for the networks of large projects [@kahn1962].

::: algorithm alg:dig-topological (Topological order by sources)
Input: a directed graph $D$.

1. compute $\deg^{-}(v)$ for every vertex $v$, and let $R$ be the set of the sources
2. while $R$ is not empty: take a vertex $v$ out of $R$ and put $v$ next in the order. For each arc $vw$, reduce $\deg^{-}(w)$ by 1 and add $w$ to $R$ if it becomes 0
3. if the order has all $n$ vertices, return it; otherwise $D$ has a directed cycle
:::

Each arc is looked at once, so the algorithm runs in time proportional to $n + m$. In `examples/D3/digraph` the function `Topological` keeps $R$ as a stack:

```go file=examples/D3/digraph/digraph.go region=topological
indeg := make([]int, n)
for _, heads := range out {
    for _, w := range heads {
        indeg[w]++
    }
}
var ready []int // the vertices that no arc enters from the vertices not yet in the order
for v := range n {
    if indeg[v] == 0 {
        ready = append(ready, v)
    }
}
for len(ready) > 0 {
    v := ready[len(ready)-1]
    ready = ready[:len(ready)-1]
    order = append(order, v)
    for _, w := range out[v] { // remove v and its arcs
        indeg[w]--
        if indeg[w] == 0 {
            ready = append(ready, w)
        }
    }
}
```

Directed acyclic graphs describe dependencies. In a course the vertices are the topics, and an arc $uv$ says that topic $v$ uses topic $u$. A topological order is an order in which to teach them. A library of formal proofs, as in F4, has the same structure: each lemma points to the results that use it, and a proof checker reads the lemmas in a topological order. @fig:dig-topological draws a directed acyclic graph in layers. The layer of a vertex is the number of vertices of a longest directed path that ends at it, so every arc goes to a higher layer.

::: figure fig:dig-topological {fig=d3-dig-topological width=0.75}
A directed acyclic graph on eight vertices, drawn in four layers from left to right. Every arc goes to a later layer, so any order that lists the layers one after another is a topological order. The numbers below the vertices give one such order.
:::

A directed acyclic graph has in general many topological orders. It has exactly one if and only if it has a directed path through all its vertices (@exr:dig-topological-count).

::: check chk:dig-basics
1. The vertices are $1, \dots, 4$ and the arcs are $12$, $13$, $24$ and $34$. List all topological orders.
2. Use @eq:dig-degree-sum to show that a directed graph in which every vertex has $\deg^{+}(v) = \deg^{-}(v)$ has as many arcs leaving each set $X$ as entering it.
3. Why does a directed acyclic graph with at least one vertex have a sink?
:::
