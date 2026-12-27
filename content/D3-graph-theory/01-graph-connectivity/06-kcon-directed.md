---
title: Directed graphs and augmenting paths
---

Göring's proof of Menger's theorem is short, but it does not say how to find the paths. D1 found a largest matching of a bipartite graph by [[augmenting-path|augmenting paths]] (@alg:bipartite-matching). The same idea finds disjoint paths, and it works best on directed graphs.

## Directed graphs

::: definition def:kcon-directed-graph (Directed graph)
A **directed graph** $D$ is a finite set $V(D)$ of vertices with a set $A(D)$ of [arcs]{.idx}, each an ordered pair $(u, v)$ of different vertices, written $uv$. The arc $uv$ goes from its [tail]{.idx} $u$ to its [head]{.idx} $v$. The **out-degree** $\deg^{+}(v)$ of a vertex $v$ is the number of arcs with the tail $v$, and the **in-degree** $\deg^{-}(v)$ is the number of arcs with the head $v$.
:::

::: lean def:kcon-directed-graph
:::

Each arc has one tail and one head, so
$$ \sum_{v} \deg^{+}(v) = \sum_{v} \deg^{-}(v) = \lvert A(D) \rvert , $$ {#eq:kcon-directed-handshake}
the directed form of the handshake lemma (@thm:handshake). A [directed path]{.idx} from $s$ to $t$ is a sequence of different vertices $s = v_0, v_1, \dots, v_k = t$ in which each $v_{i-1}v_i$ is an arc. Directed paths are [arc-disjoint]{.idx} when no arc lies on two of them.

::: theorem thm:kcon-menger-directed (Menger's theorem for directed graphs) {lean="none: needs directed paths and flows, and the Digraph library of Mathlib has no walks"}
Let $s \ne t$ be vertices of a directed graph $D$. The largest number of arc-disjoint directed paths from $s$ to $t$ equals the least number of arcs whose removal leaves no directed path from $s$ to $t$. Moreover, this least number is attained by the set of all arcs from $X$ to $V(D) \setminus X$, for some set $X$ that contains $s$ and not $t$.
:::

One inequality is as in Section 5, and the other comes from an algorithm.

## Unit flows and the residual graph

As the algorithm runs, a path may give up an arc to another one, so the algorithm keeps only the set of the arcs in use. A [unit flow]{.idx} from $s$ to $t$ is a set $F$ of arcs such that at every vertex other than $s$ and $t$ as many arcs of $F$ enter as leave. Its [value]{.idx} is the number of arcs of $F$ that leave $s$ minus the number that enter $s$. The union of $k$ arc-disjoint paths from $s$ to $t$ is a unit flow of value $k$, and the converse holds as well.

::: lemma lem:kcon-flow-paths (A unit flow contains its paths) {lean="none: needs network flows and their split into directed paths, which Mathlib does not have"}
A unit flow of value $k$ contains $k$ arc-disjoint directed paths from $s$ to $t$.
:::

::: proof
Use induction on $k$. Let $k \ge 1$ and walk from $s$ along arcs of $F$, never using an arc twice. At a vertex $v \notin \{s, t\}$ the walk has used one more arc into $v$ than out of it, so an unused arc of $F$ leaves $v$. At $s$ an unused arc leaves too, since more arcs of $F$ leave $s$ than enter it. So the walk stops at $t$, and it contains a directed path $P$ from $s$ to $t$. The arcs of $F$ not on $P$ form a unit flow of value $k - 1$.
:::

::: definition def:kcon-residual-graph (Residual graph)
Let $F$ be a unit flow in $D$. The **residual graph** $D_F$ has the vertices of $D$ and one arc for each arc $uv$ of $D$: the arc $uv$ if $uv \notin F$, and the reversed arc $vu$ if $uv \in F$. An [augmenting path]{.idx} for $F$ is a directed path from $s$ to $t$ in $D_F$.
:::

::: lean def:kcon-residual-graph
:::

Each arc of $D_F$ keeps the arc of $D$ that it comes from. A reversed arc in an augmenting path means that a path of $F$ gives up the arc $uv$ and takes another route.

::: algorithm alg:kcon-augment (Disjoint paths by augmenting paths)
1. set $F = \varnothing$
2. repeat:
3. $\quad$ search $D_F$ from $s$ by breadth-first search
4. $\quad$ if the search does not reach $t$: stop, and return $F$ and the set $X$ of the vertices reached
5. $\quad$ for each arc of the path found to $t$: if it comes from an arc $a \notin F$, add $a$ to $F$; else remove $a$ from $F$
:::

The next proof shows that the algorithm is correct, and so it proves @thm:kcon-menger-directed.

::: proof
After each step $F$ is a unit flow, and its value grows by one. Indeed, take an arc $uv$ of the path. Adding $uv$ to $F$, or removing $vu$ from it, adds one to the balance of arcs out minus arcs in at $u$, and takes one from it at $v$. So the balance changes only at $s$ and $t$.

Now suppose the search stops with the set $X$, so $s \in X$ and $t \notin X$. An arc $uv$ of $D$ with $u \in X$ and $v \notin X$ is in $F$, since otherwise $D_F$ has the arc $uv$ and the search reaches $v$. An arc $vu$ of $D$ with $v \notin X$ and $u \in X$ is not in $F$, for the same reason with the arc $uv$ of $D_F$. Sum the balance over $X$: only $s$ counts, and the arcs inside $X$ cancel. So the value $k$ of $F$ is the number of arcs of $D$ from $X$ to the outside. These arcs meet every directed path from $s$ to $t$, and by @lem:kcon-flow-paths $F$ contains $k$ arc-disjoint paths.
:::

Each step finds a path in time proportional to $n + m$, and there are at most $\deg^{+}(s)$ steps, since each path leaves $s$ by its own arc. So the algorithm runs in time proportional to $\deg^{+}(s)(n + m)$. @fig:kcon-augment shows a run with two steps.

::: figure fig:kcon-augment {fig=d3-kcon-augment width=1.0}
Left: the first augmenting path $s\,a\,b\,t$. Middle: its residual graph, in which the arcs of the path are reversed; the second augmenting path $s\,c\,b\,a\,d\,t$ uses the reversed arc from $b$ to $a$. Right: the result, the two arc-disjoint paths $s\,a\,d\,t$ and $s\,c\,b\,t$.
:::

::: example
In @fig:kcon-augment the arcs are $sa$, $sc$, $ab$, $ad$, $cb$, $bt$ and $dt$. The search finds $s\,a\,b\,t$ first, and no path of $D$ avoids its arcs, so a greedy method stops with one path. The second step uses the arc $ba$ of $D_F$, so $ab$ leaves $F$, and $F$ holds the two paths of the right panel. The third search reaches only $s$, so $X = \{s\}$, with the two arcs $sa$ and $sc$ leaving it.
:::

The function `MaxPaths` of `examples/D3/flow` carries out @alg:kcon-augment. It stores each arc $a$ of $D$ beside its reverse, the arc $a \oplus 1$. Each has a remaining capacity: 1 and 0 for an unused arc, 0 and 1 for a used one. The arcs of $D_F$ are those with capacity 1.

```go file=examples/D3/flow/flow.go region=augment
for flow < limit {
    via := make([]int, n) // via[v] is the arc along which the search reached v
    for v := range via {
        via[v] = -1
    }
    seen := make([]bool, n)
    seen[s] = true
    queue := []int{s}
    for len(queue) > 0 && !seen[t] { // breadth-first search in the residual graph
        u := queue[0]
        queue = queue[1:]
        for _, a := range d.out[u] {
            if v := d.head[a]; d.cap[a] > 0 && !seen[v] {
                seen[v], via[v] = true, a
                queue = append(queue, v)
            }
        }
    }
    if !seen[t] {
        break // no augmenting path: the vertices in seen give a cut of size flow
    }
    for v := t; v != s; v = d.head[via[v]^1] { // go back from t along the path
        d.cap[via[v]]--   // use the arc
        d.cap[via[v]^1]++ // and let a later path send the unit back
    }
    flow++
}
```

## Computing the connectivity

The directed theorem gives both undirected forms. For @thm:kcon-menger-edge, replace each edge $uv$ of $G$ by the two arcs $uv$ and $vu$. Edge-disjoint paths in $G$ give arc-disjoint directed paths. Conversely, take the unit flow $F$ of the algorithm. If it uses both $uv$ and $vu$, remove both; this keeps a unit flow of the same value. Then the paths of @lem:kcon-flow-paths use each edge of $G$ at most once. The arcs from $X$ to the outside correspond to the edges of the edge cut $[X, \overline{X}]$ of $G$, which separates $x$ from $y$ and has $k$ edges. This proves @thm:kcon-menger-edge.

For internally disjoint paths, split each vertex $v$ of $G$ into an entrance $v^{-}$ and an exit $v^{+}$, joined by the arc $v^{-}v^{+}$, and replace each edge $uv$ by the arcs $u^{+}v^{-}$ and $v^{+}u^{-}$. A directed path from $x^{+}$ to $y^{-}$ passes through each other vertex $v$ by the arc $v^{-}v^{+}$, so arc-disjoint paths of this graph are internally disjoint paths of $G$. The function `Local` builds this graph, with $v^{-} = 2v$ and $v^{+} = 2v + 1$, and runs `MaxPaths`.

- $\kappa(G) = n - 1$ if $G$ is complete. Otherwise a smallest separating set separates two vertices $x$ and $y$ that are not adjacent, so $\kappa(G)$ is the least local number over all such pairs. The function `Kappa` takes this least number, with at most $n^2/2$ runs of `Local`.
- A smallest edge cut $[X, \overline{X}]$ has the vertex $0$ on one side and some vertex $t$ on the other. So $\kappa'(G)$ is the least number of edge-disjoint paths from $0$ to $t$ over the $n - 1$ choices of $t$, and `EdgeKappa` computes this.

`Kappa` runs in time proportional to $n^3(n + m)$ and `EdgeKappa` in time proportional to $n\,m(n + m)$. The tests compare them with a search over all sets on 600 random graphs.

If each arc $a$ may carry up to $c(a)$ units, the same augmenting paths find a largest flow, and the arcs out of $X$ give a cut of the same capacity. This is the max-flow min-cut theorem of Ford and Fulkerson, which D12 Algorithms proves (@thm:flw-max-flow-min-cut).

::: check chk:kcon-directed
1. Orient the edges of $C_4$ so that every vertex has $\deg^{+}(v) = \deg^{-}(v) = 1$, and check @eq:kcon-directed-handshake.
2. Remove the arc $dt$ from the graph of @fig:kcon-augment. Run @alg:kcon-augment, and give the set $X$ that it returns.
3. Why does `EdgeKappa` need only the pairs $(0, t)$, while `Kappa` needs all pairs that are not adjacent?
:::
