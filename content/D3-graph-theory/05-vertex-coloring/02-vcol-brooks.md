---
title: Brooks's theorem
---

D1 stated Brooks's theorem (@thm:brooks): a connected graph $G$ that is neither complete nor an odd cycle has $\chi(G) \le \Delta(G)$. It proved the case of a graph with a vertex of degree less than $\Delta(G)$ (@prop:col-brooks-nonregular). The proof colored greedily in the order of decreasing distance from that vertex $r$, with $r$ last. Each vertex other than $r$ has a neighbour closer to $r$, which comes later, so at most $\Delta - 1$ of its neighbours are colored before it. The vertex $r$ has fewer than $\Delta$ neighbours. We now prove the regular case, with the proof that L. Lovász gave in 1975 [@lovasz1975].

## Two neighbours with one color

In a $\Delta$-regular graph, the last vertex $x$ of any order has $\Delta$ colored neighbours, so two of them must share a color. Lovász's idea is to color two nonadjacent neighbours $y$ and $z$ of $x$ first, both with color 1. The other vertices follow by decreasing distance from $x$ in $G - y - z$, which must be connected.

::: lemma lem:vcol-lovasz-triple (Lovász's triple) {lean="none: needs 2-connectivity and a long case split"}
Let $G$ be a 2-connected $\Delta$-regular graph with $\Delta \ge 3$ that is not complete. Then $G$ has a vertex $x$ with two neighbours $y$ and $z$ such that $y$ and $z$ are not adjacent and $G - y - z$ is connected.
:::

::: proof
Suppose first that $G$ is 3-connected. The graph is connected and not complete, so it has two vertices at distance 2, with a path $y x z$ between them. Then $y$ and $z$ are not adjacent, and $G - y - z$ is connected because $\kappa(G) \ge 3$.

Now suppose that $\kappa(G) = 2$. Then some vertex $x$ has the property that $G - x$ has a [[cut-vertex|cut vertex]]: take $x$ in a separating set of two vertices. The graph $G - x$ is connected, since $G$ is 2-connected, and it has least degree at least $\Delta - 1 \ge 2$. By @thm:kcon-block-tree it has at least two leaf blocks $B_1$ and $B_2$, and by @exr:kcon-leaf-block each leaf block is 2-connected. Let $c_i$ be the cut vertex of $G - x$ in $B_i$. If $x$ had no neighbour in $B_i - c_i$, then $c_i$ would separate $B_i - c_i$ from the rest of $G$, and $G$ would not be 2-connected. So $x$ has a neighbour $y \in B_1 - c_1$ and a neighbour $z \in B_2 - c_2$.

The vertices $y$ and $z$ are not adjacent, because an edge between them would lie in one block of $G - x$, and $y$ and $z$ lie in different blocks and are not cut vertices. The graph $B_1 - y$ is connected and contains $c_1$, since $B_1$ is 2-connected, and in the same way $B_2 - z$ is connected and contains $c_2$. So removing $y$ and $z$ from $G - x$ leaves a connected graph. Last, $x$ has degree $\Delta \ge 3$, so it has a neighbour other than $y$ and $z$, and $G - y - z$ is connected.
:::

::: theorem thm:vcol-brooks (Brooks's theorem) {lean="none: Brooks's theorem is not in Mathlib; the proof is long"}
Let $G$ be a connected graph that is neither a complete graph nor an odd cycle. Then $\chi(G) \le \Delta(G)$.
:::

::: proof
Let $\Delta = \Delta(G)$. If $\Delta \le 2$, then $G$ is a path or an even cycle, since it is connected, not complete and not an odd cycle. Then $\chi(G) \le 2 = \Delta$ unless $G$ is $K_1$ or $K_2$, which are complete. So let $\Delta \ge 3$. If $G$ is not regular, @prop:col-brooks-nonregular gives the result. So let $G$ be $\Delta$-regular.

Suppose that $G$ has a cut vertex $v$. Let $C_1, \dots, C_t$ be the components of $G - v$, with $t \ge 2$, and let $G_i = G[C_i \cup \{v\}]$. In $G_i$ the vertex $v$ has fewer than $\Delta$ neighbours, since it has neighbours in each $C_j$. Color $G_i$ greedily in the order of decreasing distance from $v$, with $v$ last. As in @prop:col-brooks-nonregular, this uses at most $\Delta$ colors. Rename the colors in each $G_i$ so that $v$ gets the color 1. The colorings agree at $v$, and no edge joins two different $C_i$, so together they color $G$ with $\Delta$ colors.

Now let $G$ be 2-connected. Take $x, y, z$ as in @lem:vcol-lovasz-triple. Order the vertices as follows. First come $y$ and $z$. Then come the vertices of $G - y - z$ in the order of decreasing distance from $x$ in $G - y - z$, which is finite because this graph is connected. The vertex $x$ comes last. Greedy gives $y$ and $z$ the color 1, since they are not adjacent. A vertex $v \notin \{x, y, z\}$ has a neighbour on a shortest path to $x$ in $G - y - z$, and this neighbour comes after $v$. So at most $\Delta - 1$ neighbours of $v$ are colored before $v$, and $v$ gets a color at most $\Delta$. The $\Delta$ neighbours of $x$ include $y$ and $z$ with the same color, so they use at most $\Delta - 1$ colors. So $x$ too gets a color at most $\Delta$.
:::

This proves @thm:brooks of D1. @fig:vcol-brooks shows the order on the Petersen graph, which is 3-connected. Any vertex $x$ and two of its neighbours serve as the triple, since the Petersen graph has no triangle.

::: figure fig:vcol-brooks {fig=d3-vcol-brooks width=0.8}
Lovász's order on the Petersen graph. (a) The vertices $y$ and $z$ come first. The others follow in the order of decreasing distance from $x$ in $G - y - z$, along the thick search tree, and $x$ is last. The numbers give the places in the order. (b) Greedy in this order gives $y$ and $z$ the color 1, and three colors suffice.
:::

## The algorithm

The proof is an algorithm. It needs a breadth first search, a test for a cut vertex and, in the 2-connected case, a search for the triple.

::: algorithm alg:vcol-brooks (A coloring with $\Delta$ colors)
1. if $G$ is complete or an odd cycle, stop; if $\Delta \le 2$, color with two colors
2. if a vertex $r$ has degree less than $\Delta$: color greedily in the order of decreasing distance from $r$, with $r$ last
3. if $G$ has a cut vertex $v$: color each $G[C_i \cup \{v\}]$ with $v$ last as in step 2, and rename the colors so that $v$ has the color 1 in all of them
4. otherwise find $x, y, z$ as in @lem:vcol-lovasz-triple, and color greedily in the order $y$, $z$, then $G - y - z$ by decreasing distance from $x$, with $x$ last
:::

In `examples/D3/coloring`, the function `farFirst` returns the vertices of a breadth first search in reverse, with the root last. In the last case, `Brooks` tries all triples, and the lemma shows that one succeeds.

```go file=examples/D3/coloring/coloring.go region=brooks
for r := 0; r < n; r++ {
    if g.Degree(r) < delta { // not regular: color r last
        return d1col.Greedy(g, farFirst(g, r, make([]bool, n)))
    }
}
for v := 0; v < n; v++ {
    if !connectedWithout(g, v) { // a cut vertex
        return byCutVertex(g, v)
    }
}
for x := 0; x < n; x++ { // 2-connected and regular
    nb := g.Neighbors(x)
    for i, y := range nb {
        for _, z := range nb[i+1:] {
            if !g.HasEdge(y, z) && connectedWithout(g, y, z) {
                gone := make([]bool, n)
                gone[y], gone[z] = true, true
                order := append([]int{y, z}, farFirst(g, x, gone)...)
                return d1col.Greedy(g, order) // y and z get color 0
            }
        }
    }
}
```

The tests run `Brooks` on random graphs, random regular graphs, hypercubes, the Petersen graph and a 4-regular graph with a cut vertex, and check each coloring. The search for the triple costs $O(n \Delta^2 (n + m))$ steps; linear time is possible (@exr:vcol-lovasz-paper).

::: pitfall pit:vcol-brooks-chi (Brooks's bound is far from $\chi$ in general)
Brooks's theorem improves the greedy bound by exactly one color. It says nothing about graphs with $\chi$ much less than $\Delta$. The star $K_{1,n}$ has $\Delta = n$ and $\chi = 2$. For a good bound, try the degeneracy of @thm:vcol-szekeres-wilf first.
:::

::: check chk:vcol-brooks
1. Why does the proof need $y$ and $z$ to be nonadjacent, and why must $G - y - z$ be connected?
2. In $K_{3,3}$, find a triple $x, y, z$ as in @lem:vcol-lovasz-triple. What does greedy give in the order of the proof?
3. Where does the proof use that $G$ is not an odd cycle? Where does it use that $G$ is not complete?
:::
