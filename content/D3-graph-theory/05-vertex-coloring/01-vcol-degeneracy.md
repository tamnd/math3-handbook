---
title: Bounds and degeneracy
---

We recall the bounds of D1. For every graph $G$ on $n$ vertices,
$$ \omega(G) \le \chi(G) \qquad \text{and} \qquad \frac{n}{\alpha(G)} \le \chi(G) \le \Delta(G) + 1 . $$ {#eq:vcol-bounds}
The lower bounds come from @prop:col-lower-bounds, and the upper bound comes from greedy coloring in any order (@thm:greedy-bound). The upper bound uses the largest degree, so one vertex of high degree makes it weak. A star $K_{1,n}$ has $\Delta = n$ and $\chi = 2$. A better bound looks at the order in which greedy colors the vertices.

## Degeneracy

Greedy gives each vertex the least color that its earlier neighbours do not use. So a vertex with at most $d$ earlier neighbours gets a color at most $d + 1$. We want an order in which every vertex has few earlier neighbours.

::: definition def:vcol-degenerate (Degenerate graph and coloring number)
Let $d \ge 0$. A graph $G$ is $d$-degenerate, a **degenerate graph** with the bound $d$, if every subgraph of $G$ with at least one vertex has a vertex of degree at most $d$. The [degeneracy]{.idx} of $G$ is the least $d$ for which $G$ is $d$-degenerate. The **coloring number** $\operatorname{col}(G)$ is the least $k$ for which the vertices of $G$ have an order in which each vertex has fewer than $k$ neighbours before it.
:::

::: lean def:vcol-degenerate
:::

A forest is 1-degenerate, since every forest with an edge has a leaf. A $d$-regular graph is not $(d-1)$-degenerate, since the whole graph has least degree $d$. It is enough to test the [[induced-subgraph|induced subgraphs]] in the definition: a subgraph $H$ has the degrees of $G[V(H)]$ or less. So the degeneracy is the largest value of $\delta(H)$ over the induced subgraphs $H$ of $G$.

The order that the coloring number asks for is built from the back. Take a vertex of least degree and put it last. Remove it, take a vertex of least degree in what is left, and put it right before the last one. Go on until no vertex is left.

::: algorithm alg:vcol-smallest-last (Smallest last order)
1. let $H = G$, and let $i = n$
2. while $H$ has a vertex: choose a vertex $v$ of least degree in $H$, put $v_i = v$, remove $v$ from $H$, and decrease $i$ by 1
3. return the order $v_1, \dots, v_n$, and the largest degree that a chosen vertex had at the moment of its choice
:::

The program `Degeneracy` in `examples/D3/coloring` follows these steps. It keeps the degrees in what is left, and it updates the degrees of the neighbours after each removal.

```go file=examples/D3/coloring/coloring.go region=degeneracy
n := g.N()
deg := g.Degrees()
gone := make([]bool, n)
order = make([]int, n)
for i := n - 1; i >= 0; i-- {
    v := -1 // a vertex of least degree among those left
    for u := 0; u < n; u++ {
        if !gone[u] && (v < 0 || deg[u] < deg[v]) {
            v = u
        }
    }
    d = max(d, deg[v])
    gone[v] = true
    order[i] = v
    for _, w := range g.Neighbors(v) {
        if !gone[w] {
            deg[w]--
        }
    }
}
return order, d
```

The search for $v$ takes $n$ steps, so the program takes time $O(n^2 + m)$. Buckets of vertices by degree give time $O(n + m)$.

::: theorem thm:vcol-szekeres-wilf (Szekeres and Wilf) {lean="none: the smallest-last order is an algorithm, and its link to induced subgraphs is a long proof"}
Let $G$ have at least one vertex, and let $d$ be the largest degree that a vertex has at the moment when @alg:vcol-smallest-last chooses it. Then $d = \max_H \delta(H)$, over the induced subgraphs $H$ of $G$. Each vertex has at most $d$ neighbours before it in the order, and
$$ \chi(G) \le \operatorname{col}(G) = 1 + \max_{H} \delta(H) . $$ {#eq:vcol-szekeres-wilf}
:::

::: proof
Let $d_v$ be the degree of $v$ at the moment the algorithm chooses $v$, and let $d$ be the largest $d_v$. At that moment, the vertices left are $v$ and the vertices before $v$ in the order. So $d_v$ is the number of neighbours of $v$ before $v$. Each vertex has at most $d$ earlier neighbours, so $\operatorname{col}(G) \le d + 1$.

The set of vertices left at the moment when $v$ is chosen induces a subgraph $H$ with $\delta(H) = d_v$, because $v$ has least degree in $H$. So $d \le \max_H \delta(H)$.

Now take any order and any induced subgraph $H$. Let $u$ be the last vertex of $H$ in the order. All $\deg_H(u) \ge \delta(H)$ neighbours of $u$ in $H$ come before $u$. So every order has a vertex with at least $\max_H \delta(H)$ earlier neighbours, and $\operatorname{col}(G) \ge 1 + \max_H \delta(H) \ge d + 1$. The three numbers are equal. Last, greedy in an order with fewer than $k$ earlier neighbours at each vertex uses at most $k$ colors, so $\chi(G) \le \operatorname{col}(G)$.
:::

@fig:vcol-degeneracy shows the order for a small graph. The graph has a subgraph with least degree 2, a triangle, and no subgraph with least degree 3. So it is 2-degenerate, and greedy in the order uses three colors.

::: figure fig:vcol-degeneracy {fig=d3-vcol-degeneracy width=1.0}
The smallest last order of a 2-degenerate graph on seven vertices. (a) The index of each vertex gives its place in the order, and the numbers in the disks are the greedy colors. (b) The vertices in the order, with each edge as an arc. No vertex has more than two arcs to its left.
:::

The bound is never worse than the greedy bound, since $\delta(H) \le \Delta(G)$. For a star it gives 2, the exact value. Planar graphs are 5-degenerate, because every planar graph has a vertex of degree at most 5, and so $\chi \le 6$ for them. This is @prop:col-six-colors of D1.

::: example ex:vcol-degeneracy-values (Some degeneracies)
1. A tree with at least two vertices has degeneracy 1, so $\operatorname{col} = 2 = \chi$.
2. The cube $Q_3$ is 3-regular, so its degeneracy is 3 and $\operatorname{col}(Q_3) = 4$, while $\chi(Q_3) = 2$.
3. The complete bipartite graph $K_{m,n}$ with $m \le n$ has degeneracy $m$. A subgraph with $a$ vertices on the small side and $b$ on the large side has least degree at most $\min(a, b) \le m$.
:::

So $\operatorname{col}(G)$ can be far from $\chi(G)$, but it is easy to compute.

## Interval graphs

For some graphs a good order gives the exact chromatic number. The first example comes from scheduling.

::: definition def:vcol-interval (Interval graph)
An **interval graph** is a graph whose vertices are closed intervals $[a_v, b_v]$ of the real line, two of them adjacent when they intersect.
:::

::: lean def:vcol-interval
:::

Two lectures that overlap in time need different rooms, so the least number of rooms is the chromatic number of the interval graph.

::: proposition prop:vcol-interval (Interval graphs need $\omega$ colors) {lean="none: Mathlib has no interval graphs and no greedy coloring in a given order"}
Order the intervals of an interval graph $G$ by their left ends. Greedy in this order uses $\omega(G)$ colors, so $\chi(G) = \omega(G)$.
:::

::: proof
Let $I = [a, b]$ be an interval, and let $J = [a', b']$ be an earlier neighbour. Then $a' \le a$, and $J$ meets $I$, so $b' \ge a$. So $J$ contains the point $a$. All earlier neighbours of $I$ contain $a$, and so does $I$. Intervals that share a point are pairwise adjacent, so $I$ and its earlier neighbours form a clique. They are at most $\omega(G)$ vertices, so $I$ has at most $\omega(G) - 1$ earlier neighbours and gets a color at most $\omega(G)$. With @eq:vcol-bounds, $\chi(G) = \omega(G)$.
:::

The induced subgraphs of an interval graph are interval graphs, so they too need exactly $\omega$ colors. Section 5.7 names this property.

::: check chk:vcol-degeneracy
1. What are the degeneracy and the coloring number of $K_n$, of the wheel $W_n$ and of the Petersen graph?
2. A graph has $n$ vertices and is $d$-degenerate. Why does it have at most $dn$ edges?
3. Five lectures run at the times $[1, 4]$, $[2, 6]$, $[3, 5]$, $[5, 8]$ and $[7, 9]$. How many rooms do they need?
:::
