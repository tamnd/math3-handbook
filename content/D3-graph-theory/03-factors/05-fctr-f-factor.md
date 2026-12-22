---
title: Tutte's f-factor theorem
---

A $k$-factor asks for the same degree at every vertex. Often each vertex has its own target degree. Tutte reduced this general question to perfect matchings.

## f-factors and the gadget

::: definition def:fctr-f-factor ($f$-factor)
Let $G$ be a graph and $f$ a function from $V(G)$ to the nonnegative integers. An **f-factor** of $G$ is a factor $H$ of $G$ with $\deg_H(v) = f(v)$ for every vertex $v$.
:::

::: lean def:fctr-f-factor
:::

A $k$-factor is an $f$-factor with $f(v) = k$ for all $v$. If $f(v) > \deg_G(v)$ for some $v$, there is no $f$-factor. Otherwise Tutte's gadget turns $G$ into a graph $G_f$ as follows.

- Each vertex $v$ of degree $d$ becomes $d$ *outer* vertices, one for each edge at $v$, and $d - f(v)$ *inner* vertices.
- Each inner vertex of $v$ is adjacent to all outer vertices of $v$.
- Each edge $uv$ of $G$ joins the outer vertex of $u$ for $uv$ to the outer vertex of $v$ for $uv$.

@fig:fctr-gadget shows the gadget for one vertex.

::: figure fig:fctr-gadget {fig=d3-fctr-gadget width=0.6}
Left: a vertex $v$ with four edges and $f(v) = 2$. Right: its gadget, with four outer vertices $o_1, \dots, o_4$ and $4 - 2 = 2$ hollow inner vertices. The inner vertices take $o_1$ and $o_3$ in the matching. The vertices $o_2$ and $o_4$ must be matched along their edges, so $v$ keeps the two edges $e_2$ and $e_4$.
:::

::: theorem thm:fctr-gadget (Tutte's gadget) {lean="none: Mathlib has no f-factors; the gadget graph and its matchings are a long proof"}
Let $f(v) \le \deg_G(v)$ for every vertex $v$. Then $G$ has an $f$-factor if and only if $G_f$ has a perfect matching.
:::

::: proof
Let $H$ be an $f$-factor. For each edge of $H$, match its two outer vertices to each other. At each vertex $v$ this leaves $\deg_G(v) - f(v)$ outer vertices of $v$ free, as many as the inner vertices of $v$. Each inner vertex is adjacent to all of them, so we can match them in pairs. The result is a perfect matching of $G_f$.

Conversely, let $N$ be a perfect matching of $G_f$. The neighbours of an inner vertex of $v$ are outer vertices of $v$, so the inner vertices of $v$ take $\deg_G(v) - f(v)$ outer vertices of $v$. The other $f(v)$ outer vertices of $v$ are matched to their partners across their edges of $G$. Let $H$ be the set of the edges of $G$ whose two outer vertices are matched to each other. Then each vertex $v$ lies on exactly $f(v)$ edges of $H$, so $H$ is an $f$-factor.
:::

The gadget has $\sum_v (2 \deg_G(v) - f(v)) = 4m - \sum_v f(v)$ vertices. So the blossom algorithm decides in polynomial time whether $G$ has an $f$-factor, and finds one.

::: algorithm alg:fctr-f-factor (An $f$-factor by the gadget)
1. if $f(v) > \deg_G(v)$ for some $v$, return that there is no $f$-factor
2. build the gadget $G_f$
3. find a maximum matching $N$ of $G_f$ with @alg:gmat-blossom
4. if $N$ is not perfect, return that there is no $f$-factor
5. return the edges $uv$ of $G$ whose two outer vertices are matched to each other in $N$
:::

The function `FFactor` of `examples/D3/factors` builds the gadget as follows. The array `end` holds the two outer vertices of each edge.

```go file=examples/D3/factors/factors.go region=gadget
edges := g.Edges()
outer := make([][]int, g.N()) // outer[v] lists the outer vertices of v
end := make([][2]int, len(edges))
size := 0
for i, e := range edges {
    for s, v := range e {
        end[i][s] = size
        outer[v] = append(outer[v], size)
        size++
    }
}
var inner [][]int
for v := range outer {
    k := len(outer[v]) - f[v] // the number of inner vertices of v
    if k < 0 {
        return nil // f(v) is larger than the degree of v
    }
    for ; k > 0; k-- {
        inner = append(inner, append([]int{size}, outer[v]...))
        size++
    }
}
h := graphs.New(size)
for _, e := range end {
    _ = h.AddEdge(e[0], e[1])
}
for _, in := range inner {
    for _, x := range in[1:] {
        _ = h.AddEdge(in[0], x)
    }
}
```

Then `blossom.Max` matches the gadget, and the edges with matched outer ends form the factor. The test compares `FFactor` with a search over all sets of edges on 1500 random graphs with at most 8 vertices, with random values of $f$. It also finds a 1-factor of the Petersen graph.

## The f-factor theorem

Tutte's theorem applied to $G_f$ gives a condition on $G$ itself. For a set $X$ of vertices write $f(X) = \sum_{v \in X} f(v)$. For disjoint sets $S$ and $T$, call a component $C$ of $G - S - T$ *odd* when $f(C)$ plus the number of edges between $C$ and $T$ is odd, and let $q(S, T)$ be the number of odd components.

::: theorem thm:fctr-f-factor (Tutte's $f$-factor theorem) {lean="none: Tutte's f-factor theorem is not in Mathlib; the proof is long"}
A graph $G$ has an $f$-factor if and only if
$$ f(S) - f(T) + \sum_{v \in T} \deg_{G - S}(v) - q(S, T) \ge 0 $$
for all disjoint sets $S$ and $T$ of vertices.
:::

For $f(v) = 1$ for all $v$ and $T = \emptyset$, the condition says $\lvert S \rvert \ge \operatorname{odd}(G - S)$. This is Tutte's theorem. We do not prove the general case. Tutte's short proof applies Tutte's theorem to $G_f$ with a careful choice of the set [@tutte1954]; see also [@lovasz1986] and [@akiyama2011].

## Degree sequences

A simple graph with degrees $d_1, \dots, d_n$ is an $f$-factor of $K_n$ with $f(v_i) = d_i$. For $K_n$ the condition of @thm:fctr-f-factor takes a simple form. Erdős and Gallai found it first, by other means.

::: theorem thm:fctr-erdos-gallai (Erdős and Gallai) {lean="none: the Erdős-Gallai theorem is not in Mathlib; the proof is long"}
Let $d_1 \ge d_2 \ge \dots \ge d_n \ge 0$ be integers. They are the degrees of a simple graph if and only if $d_1 + \dots + d_n$ is even and for each $k = 1, \dots, n$
$$ \sum_{i \le k} d_i \le k(k - 1) + \sum_{i > k} \min(d_i, k) . $$
:::

The necessity is a count. The $k$ vertices of largest degree have at most $k(k - 1)$ edge ends on edges among themselves. Each other vertex $v_i$ sends at most $\min(d_i, k)$ edges to them. The sufficiency follows from @thm:fctr-f-factor for $K_n$, with $S$ the vertices of large degree and $T$ the vertices of small degree.

The sequence $3, 3, 3, 1$ has an even sum, but for $k = 2$ the condition reads $6 \le 2 + 2 + 1$, which is false. So no simple graph has these degrees. Indeed, the three vertices of degree 3 would each be adjacent to all three other vertices, and the last vertex would have degree 3.

::: check chk:fctr-f-factor
1. How many vertices does $G_f$ have when $G$ is the Petersen graph and $f(v) = 1$ for all $v$?
2. What is $G_f$ when $f(v) = \deg_G(v)$ for all $v$? Which $f$-factor does it give?
3. Is $4, 4, 4, 1, 1$ the degree sequence of a simple graph?
:::
