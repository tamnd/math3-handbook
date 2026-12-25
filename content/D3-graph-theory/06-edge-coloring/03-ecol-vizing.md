---
title: Vizing's theorem
---

V. G. Vizing proved in 1964 that every simple graph has $\chi'(G) \le \Delta(G) + 1$ [@vizing1964]. D1 stated the theorem (@thm:col-vizing). We prove it with the argument of J. Misra and D. Gries from 1992 [@misra1992], which is also an algorithm. As in @sec:ecol-konig, we color the edges one at a time, now with the $\Delta + 1$ colors $1, \dots, \Delta + 1$. Each vertex has at most $\Delta$ edges, so each vertex has a free color at every moment. The difficulty is that a free color at $u$ and a free color at $v$ need not agree, and the path argument of Kőnig fails without the two sides.

## Fans

::: definition def:ecol-fan (Vizing fan)
Let $c$ be a partial edge coloring of $G$, and let $uv_0$ be an edge without a color. A **Vizing fan** at $u$ is a sequence $v_0, v_1, \dots, v_k$ of different neighbours of $u$ such that for $1 \le i \le k$ the edge $uv_i$ has a color, and this color is free at $v_{i-1}$. The fan is *maximal* if no neighbour of $u$ can be added at the end.
:::

::: lean def:ecol-fan
:::

@fig:ecol-fan shows a fan with $k = 2$. A maximal fan is easy to find. Start with $v_0$. While some edge $uw$ with $w$ not yet in the fan has a color that is free at the last vertex, add $w$.

::: figure fig:ecol-fan {fig=d3-ecol-fan width=0.5}
A fan $v_0, v_1, v_2$ at $u$, with four colors and $\Delta = 3$. The edge $uv_0$ is dashed: it has no color yet. The braces give the free colors. Color 1 of $uv_1$ is free at $v_0$, and color 2 of $uv_2$ is free at $v_1$. The fan is maximal, since the only color free at $v_2$ is 1, and $uv_1$ is already in the fan.
:::

The fan lets us move the missing color along. Each fan edge takes the color of the next one.

::: lemma lem:ecol-fan-rotation (Rotation of a fan) {lean="none: Mathlib has no partial edge colorings and no fans; the proof is long"}
Let $v_0, \dots, v_k$ be a fan at $u$, and let $d$ be a color that is free at $u$ and at $v_k$. Give $uv_{i-1}$ the old color of $uv_i$ for $1 \le i \le k$, and give $uv_k$ the color $d$. The result is a partial edge coloring in which $uv_0$ has a color, and no other edge gains or loses a color.
:::

@fig:ecol-rotation shows a rotation. @exr:ecol-rotation asks you to prove the lemma: check the colors at $u$, at $v_0, \dots, v_{k-1}$ and at $v_k$.

::: figure fig:ecol-rotation {fig=d3-ecol-rotation width=0.85}
A rotation. Before, color 4 is free at $u$ and at $v_2$. After, $uv_0$ has the old color 1 of $uv_1$, $uv_1$ has the old color 2 of $uv_2$, and $uv_2$ has color 4.
:::

## The theorem

If some color is free at $u$ and at the last vertex of a maximal fan, the lemma colors $uv_0$. Otherwise a path swap first makes such a color free.

::: theorem thm:ecol-misra-gries (The Misra-Gries step) {lean="none: rests on the rotation of fans and the swap along alternating paths; the proof is long"}
Let $G$ be a graph with largest degree $\Delta$, let $c$ be a partial edge coloring of $G$ with $\Delta + 1$ colors, and let $uv_0$ be an edge without a color. Then a partial edge coloring with $\Delta + 1$ colors exists in which the edges with a color are those of $c$ and the edge $uv_0$.
:::

::: proof
Let $F = v_0, \dots, v_k$ be a maximal fan at $u$. Let $c_0$ be a color free at $u$ and $d$ a color free at $v_k$. If $d$ is free at $u$, rotate $F$ by @lem:ecol-fan-rotation.

So let $d$ be not free at $u$, and let $uw$ be the edge with color $d$. If $w$ were not in $F$, it could be added at the end, since $d$ is free at $v_k$. So $w = v_{j+1}$ for some $j$ with $0 \le j < k$, and $d$ is free at $v_j$ by the definition of a fan. Let $P$ be the $c_0 d$-path from $u$. It starts with the edge $uv_{j+1}$. Swap $c_0$ and $d$ on $P$. Now $d$ is free at $u$.

The swap changes only edges of $P$, and only the colors $c_0$ and $d$. No fan edge has the color $c_0$, which is free at $u$. So the only fan edge that changes is $uv_{j+1}$, which now has the color $c_0$. Whether a color other than $c_0$ and $d$ is free at a vertex does not change. A vertex at which $d$ was free has at most one edge of $P$, so it is an end of $P$ or not on $P$. The two ends of $P$ are $u$ and one other vertex. There are two cases.

1. The other end of $P$ is not $v_j$. Then $d$ is still free at $v_j$, and $v_0, \dots, v_j$ is still a fan, since its edges kept their colors. Rotate it by @lem:ecol-fan-rotation, with the color $d$.
2. The other end of $P$ is $v_j$. Then $v_k$ is not an end of $P$, since $k \ne j$, so $d$ is still free at $v_k$. The path reaches $v_j$ by an edge of color $c_0$, since $d$ was free at $v_j$. After the swap this edge has color $d$, so $c_0$ is free at $v_j$. So the new color $c_0$ of $uv_{j+1}$ is free at $v_j$, and $v_0, \dots, v_k$ is still a fan. Rotate it with the color $d$.
:::

@fig:ecol-path-swap shows case 1 with $j = 0$: the path from $u$ ends at $z$, the fan shrinks to $v_0$, and the rotation colors $uv_0$ with $d$.

::: figure fig:ecol-path-swap {fig=d3-ecol-path-swap width=0.85}
The path swap for the fan of @fig:ecol-fan. Color $c_0 = 3$ is free at $u$ and $d = 1$ at $v_2$, but $d$ is not free at $u$. The swap on the path $u v_1 y z$ frees $d$ at $u$. Now $d$ is free at $v_0$, and $uv_0$ gets color 1.
:::

::: theorem thm:ecol-vizing (Vizing's theorem) {lean="none: this library has only the lower bound, not the upper bound of the theorem"}
Every simple graph $G$ has $\Delta(G) \le \chi'(G) \le \Delta(G) + 1$.
:::

::: proof
The lower bound is @eq:col-index-lower. For the upper bound, start with no colored edges and apply @thm:ecol-misra-gries once for each edge.
:::

The proof needs a simple graph: the fan uses different neighbours of $u$, one edge to each. @sec:ecol-multigraphs shows that multigraphs can need more colors.

## The algorithm

::: algorithm alg:ecol-misra-gries (The Misra-Gries algorithm)
1. for each edge $uv$ in turn: build a maximal fan $v_0 = v, v_1, \dots, v_k$ at $u$
2. let $c_0$ be a free color at $u$ and $d$ a free color at $v_k$; if $d$ is not free at $u$, swap $c_0$ and $d$ on the $c_0 d$-path from $u$
3. let $v_w$ be the first fan vertex at which $d$ is free and such that $v_0, \dots, v_w$ is still a fan
4. rotate $v_0, \dots, v_w$ and give $uv_w$ the color $d$
:::

The proof shows that step 3 always finds a vertex. In `examples/D3/edgecolor` the program calls $c_0$ and $d$ by the names `a` and `b`.

```go file=examples/D3/edgecolor/edgecolor.go region=misragries
u := e[0]
fan := []int{e[1]} // a maximal fan at u that starts with the uncolored edge uv
for grown := true; grown; {
    grown = false
    last := fan[len(fan)-1]
    for _, w := range g.Neighbors(u) {
        if x := c[u][w]; x != 0 && free(g, c, last, x) && !contains(fan, w) {
            fan, grown = append(fan, w), true
            break
        }
    }
}
a := freeColor(g, c, u, k)               // free at u
b := freeColor(g, c, fan[len(fan)-1], k) // free at the last vertex of the fan
if !free(g, c, u, b) {
    swapPath(g, c, u, b, a) // now b is free at u
}
w := -1 // the first fan vertex with b free that ends a fan
for i := range fan {
    if i > 0 && !free(g, c, fan[i-1], c[u][fan[i]]) {
        break // the edge colors of the fan were changed by the swap
    }
    if free(g, c, fan[i], b) {
        w = i
        break
    }
}
if w < 0 {
    panic("no fan vertex with the color free") // the proof of Vizing's theorem excludes this
}
for i := 0; i < w; i++ { // rotate: each fan edge takes the color of the next
    x := c[u][fan[i+1]]
    c[u][fan[i]], c[fan[i]][u] = x, x
}
c[u][fan[w]], c[fan[w]][u] = b, b
```

A fan has at most $\Delta$ vertices, and a path at most $n$. Misra and Gries showed that a step takes time $O(n)$ with suitable tables, so the algorithm takes time $O(mn)$. The tests run `MisraGries` on 60 random graphs with up to 200 vertices, and on the Petersen graph, $K_9$, $K_{10}$ and the cube $Q_5$. Each time `Proper` checks that the result is an edge coloring with $\Delta + 1$ colors.

The algorithm does not decide whether $\Delta$ colors suffice. On a bipartite graph it may use $\Delta + 1$ colors, where @alg:ecol-bipartite uses $\Delta$. @sec:ecol-classes shows that the decision is hard.

::: check chk:ecol-vizing
1. In @fig:ecol-fan, why can $v_2$ not be the first vertex after $v_0$ in a fan?
2. In the proof of @thm:ecol-misra-gries, why does the $c_0 d$-path from $u$ start with an edge of color $d$?
3. Run @alg:ecol-misra-gries by hand on the path $P_3$ with its two edges, and on $K_3$.
:::
