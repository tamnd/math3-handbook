---
title: Kőnig's line coloring theorem
---

D1 colored the edges of $K_{3,3}$ with three colors (@ex:col-index-examples), and Chapter 3 split the edges of every $k$-regular bipartite graph into $k$ perfect matchings (@thm:fctr-regular-bipartite). D. Kőnig proved in 1916 that every bipartite graph needs only $\Delta$ colors [@konig1916]. We give two proofs. The first colors one edge at a time and is an algorithm. The second reduces to the regular case.

## Partial colorings and free colors

A [partial edge coloring]{.idx} with $k$ colors gives some of the edges a color in $\{1, \dots, k\}$, so that two colored edges with a common end get different colors. A color is *free* at a vertex $v$ if no colored edge at $v$ has it. If $v$ has degree at most $k$ and some edge at $v$ has no color, then at least one color is free at $v$.

Let $\alpha$ and $\beta$ be two colors. The edges with these colors form a subgraph in which each vertex has degree at most 2, so each component is a path or a cycle with alternating colors. These components are the Kempe chains of D1 (@def:col-kempe-chain), now for edges. If $\beta$ is free at $v$ and $\alpha$ is not, the component that contains $v$ is a path with $v$ as one end, the *$\alpha\beta$-path from $v$*. Swapping $\alpha$ and $\beta$ on such a path gives a partial edge coloring again. Each inner vertex of the path keeps one edge of each color, and the two ends lose one color and gain the other. After the swap, $\alpha$ is free at $v$.

## The theorem

::: theorem thm:ecol-konig (Kőnig's line coloring theorem) {lean="none: Mathlib has no chromatic index; the swap along alternating paths is long"}
Every bipartite graph $G$ has $\chi'(G) = \Delta(G)$.
:::

::: proof
The lower bound $\chi'(G) \ge \Delta(G)$ is @eq:col-index-lower. For the upper bound, let $\Delta = \Delta(G)$. We color the edges one at a time with the colors $1, \dots, \Delta$ and keep the partial coloring proper. Let $uv$ be an edge without a color. The vertex $u$ has at most $\Delta - 1$ colored edges, so some color $\alpha$ is free at $u$. In the same way some color $\beta$ is free at $v$. If $\alpha$ is free at $v$ too, give $uv$ the color $\alpha$.

Otherwise let $P$ be the $\alpha\beta$-path from $v$. Its edges have the colors $\alpha, \beta, \alpha, \dots$ in this order from $v$. Write $P = x_0 x_1 \dots x_r$ with $x_0 = v$. The vertex $x_i$ is on the side of $v$ for even $i$ and on the side of $u$ for odd $i$. If $u = x_i$, then $i$ is odd and the edge $x_{i-1} x_i$ has the color $\alpha$, since $i - 1$ is even. But $\alpha$ is free at $u$. So $u$ is not on $P$. Swap $\alpha$ and $\beta$ on $P$. Now $\alpha$ is free at $v$, and it is still free at $u$. Give $uv$ the color $\alpha$.
:::

@fig:ecol-konig shows one step. The proof works for bipartite multigraphs too, since it uses only the colors at each vertex.

::: figure fig:ecol-konig {fig=d3-ecol-konig width=0.85}
One step of the proof. Color 1 is free at $u$ and color 2 at $v$. The path from $v$ in the colors 1 and 2 cannot reach $u$, and the swap frees color 1 at $v$.
:::

::: algorithm alg:ecol-bipartite (Kőnig's edge coloring)
1. for each edge $uv$ in turn: let $\alpha$ be a free color at $u$ and $\beta$ a free color at $v$, among $1, \dots, \Delta$
2. if $\alpha$ is not free at $v$, swap $\alpha$ and $\beta$ on the $\alpha\beta$-path from $v$
3. give $uv$ the color $\alpha$
:::

In `examples/D3/edgecolor` the coloring is a matrix `c` with `c[u][v]` the color of the edge $uv$, and 0 for no color. The function `swapPath` follows the path from `v`.

```go file=examples/D3/edgecolor/edgecolor.go region=bipartite
u, v := e[0], e[1]
a := freeColor(g, c, u, k) // free at u, since uv has no color yet
b := freeColor(g, c, v, k) // free at v
if !free(g, c, v, a) {
    swapPath(g, c, v, a, b) // the ab-path from v cannot reach u
}
c[u][v], c[v][u] = a, a
```

A path has at most $n$ vertices. With a table that gives, for each vertex and each color, the edge of that color, a step takes time $O(n)$, and the whole algorithm takes time $O(mn)$. The tests color random bipartite graphs with up to 120 vertices and check the result with `Proper`.

## A second proof by a regular supergraph

::: proof
We prove $\chi'(G) \le \Delta$ for a bipartite graph $G$ with sides $X$ and $Y$ in a second way. Add isolated vertices to the smaller side, so that $|X| = |Y|$. Each edge has one end in $X$ and one in $Y$, so
$$ \sum_{x \in X} d(x) = m = \sum_{y \in Y} d(y) . $$
Suppose that some vertex of $X$ has degree less than $\Delta$. Then the sum over $X$ is less than $\Delta |X|$, so the sum over $Y$ is less than $\Delta |Y|$ too, and some vertex of $Y$ has degree less than $\Delta$. Join these two vertices by a new edge, which may be parallel to an old one. Repeat until every vertex has degree $\Delta$. The result is a $\Delta$-regular bipartite multigraph $H$ that contains $G$. By @thm:fctr-regular-bipartite, which holds for multigraphs, the edges of $H$ split into $\Delta$ perfect matchings. Their restrictions to $G$ are $\Delta$ matchings that cover the edges of $G$.
:::

The second proof uses Hall's theorem, through @thm:fctr-regular-bipartite. The first proof gives an algorithm and needs no theorem on matchings. Each proof gives a fact about matchings as a by-product.

::: corollary cor:ecol-regular-bipartite (A matching through the vertices of largest degree) {lean="none: rests on Kőnig's line coloring theorem"}
Every bipartite graph $G$ with at least one edge has a matching that covers all vertices of degree $\Delta(G)$. Its edges split into $\Delta(G)$ such matchings.
:::

::: proof
Color the edges with $\Delta = \Delta(G)$ colors by @thm:ecol-konig. A vertex of degree $\Delta$ meets $\Delta$ edges with different colors, so it meets every color class. So each of the $\Delta$ color classes is a matching that covers all vertices of degree $\Delta$.
:::

For a $k$-regular bipartite graph the corollary gives @thm:fctr-regular-bipartite back: each color class is a perfect matching.

::: check chk:ecol-konig
1. In the proof of @thm:ecol-konig, why is a color free at $u$, although $u$ may have degree $\Delta$?
2. Why does the proof fail for the triangle $K_3$? Where is bipartiteness used?
3. Color the edges of the cube $Q_3$ with three colors.
:::
