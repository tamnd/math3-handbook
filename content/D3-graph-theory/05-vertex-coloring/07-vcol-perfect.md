---
title: Perfect graphs and chordal graphs
---

Sections 5.3 and 5.4 showed that $\chi(G)$ can be far above $\omega(G)$. This section studies the graphs for which the clique bound is exact in every induced subgraph.

::: definition def:vcol-perfect (Perfect graph)
A graph $G$ is **perfect** if $\chi(H) = \omega(H)$ for every induced subgraph $H$ of $G$.
:::

::: lean def:vcol-perfect
:::

The disjoint union of $K_4$ and $C_5$ has $\chi = \omega = 4$, but it is not perfect: its induced subgraph $C_5$ has $\chi = 3$ and $\omega = 2$. No perfect graph contains an odd cycle $C_{2r+1}$ with $r \ge 2$ as an induced subgraph.

Bipartite graphs are perfect, since an induced subgraph $H$ is bipartite, with $\chi(H) = \omega(H) \le 2$. Their complements are perfect too.

::: corollary cor:vcol-bipartite-complement (Complements of bipartite graphs) {lean="none: Mathlib has no perfect graphs; the proof needs Kőnig's theorem on edge covers"}
If $H$ is bipartite, then $\overline{H}$ is perfect.
:::

::: proof
An induced subgraph of $\overline{H}$ is the complement of an induced subgraph of $H$, which is again bipartite. So it is enough to show $\chi(\overline{H}) = \omega(\overline{H})$ for every bipartite $H$ with $n$ vertices.

A clique of $\overline{H}$ is an independent set of $H$, so $\omega(\overline{H}) = \alpha(H)$. A color class of $\overline{H}$ is a clique of $H$. Since $H$ has no triangle, each class is one vertex or the two ends of an edge of $H$. A coloring with $j$ classes of size 2 uses $n - j$ colors, and the $j$ edges form a matching of $H$. Conversely, a matching with $j$ edges gives such a coloring. So $\chi(\overline{H}) = n - \nu(H)$. By Kőnig's theorem (@thm:konig), $\nu(H) = \beta(H)$, and by Gallai's identities (@thm:gmat-gallai-identities), $n - \beta(H) = \alpha(H)$. Together, $\chi(\overline{H}) = \alpha(H) = \omega(\overline{H})$.
:::

So Kőnig's theorem is a statement about a perfect graph.

## Chordal graphs

A [chord]{.idx} of a cycle $C$ in $G$ is an edge of $G$ that joins two vertices of $C$ that are not consecutive on $C$.

::: definition def:vcol-chordal (Chordal graph)
A graph is **chordal** if every cycle of length at least 4 in it has a chord. A vertex $v$ is **simplicial** if its neighbours form a clique. A **perfect elimination order** of $G$ is an order $v_1, \dots, v_n$ of its vertices in which each $v_i$ is simplicial in the induced subgraph $G[\{v_i, \dots, v_n\}]$.
:::

::: lean def:vcol-chordal
:::

So in a perfect elimination order, the later neighbours of each vertex form a clique. Every induced subgraph of a chordal graph is chordal. Trees and complete graphs are chordal, and so are the interval graphs of Section 5.1 (@exr:vcol-interval-chordal). The cycle $C_n$ with $n \ge 4$ is not chordal.

Let $a$ and $b$ be nonadjacent vertices of a connected graph. A set $S$ of vertices, without $a$ and $b$, is an [$a$-$b$ separator]{.idx} if $a$ and $b$ lie in different components of $G - S$. It is a minimal $a$-$b$ separator if no proper subset of $S$ is one.

::: lemma lem:vcol-separator-clique (Minimal separators are cliques) {lean="none: Mathlib has no chordal graphs and no minimal separators; the proof is long"}
In a chordal graph, every minimal $a$-$b$ separator is a clique.
:::

::: proof
Let $S$ be a minimal $a$-$b$ separator of a chordal graph $G$. Let $A$ and $B$ be the components of $G - S$ that contain $a$ and $b$. Each $s \in S$ has a neighbour in $A$. Otherwise $S \setminus \{s\}$ would still separate $a$ from $b$, since every path from $a$ to $b$ through $s$ must enter $s$ from a vertex of $A$, or meet $S \setminus \{s\}$ before. In the same way, each $s \in S$ has a neighbour in $B$.

Suppose that $x, y \in S$ are not adjacent. Let $P$ be a shortest path from $x$ to $y$ with all inner vertices in $A$, and let $Q$ be such a path with its inner vertices in $B$. Each has at least two edges. Together they form a cycle of length at least 4. It has no chord: $P$ and $Q$ are shortest, no edge joins $A$ to $B$, and $xy$ is not an edge. This contradicts the choice of $G$.
:::

::: lemma lem:vcol-dirac-simplicial (Dirac's lemma) {lean="none: Mathlib has no chordal graphs and no simplicial vertices; the proof is long"}
Every chordal graph has a simplicial vertex. If it is not complete, it has two nonadjacent simplicial vertices.
:::

::: proof
Use induction on the number $n$ of vertices. In a complete graph, every vertex is simplicial. Let $G$ be chordal and not complete. If $G$ is not connected, apply the induction to two components. So let $G$ be connected, with nonadjacent vertices $a$ and $b$. Let $S$ be a minimal $a$-$b$ separator, and let $A$ and $B$ be the components of $G - S$ that contain $a$ and $b$.

The chordal graph $G_A = G[A \cup S]$ has fewer vertices than $G$. If it is complete, every vertex of $A$ is simplicial in it. If not, it has two nonadjacent simplicial vertices by induction. By @lem:vcol-separator-clique, $S$ is a clique, so at least one of them lies in $A$. All neighbours of a vertex of $A$ lie in $A \cup S$. So a vertex of $A$ that is simplicial in $G_A$ is simplicial in $G$. In the same way, $B$ contains a simplicial vertex of $G$. No edge joins $A$ to $B$, so the two vertices are not adjacent.
:::

G. A. Dirac proved the lemma in 1961 [@dirac1961].

::: theorem thm:vcol-chordal-peo (Chordal graphs and elimination orders) {lean="none: Mathlib has no chordal graphs and no perfect elimination orders; the proof is long"}
A graph is chordal if and only if it has a perfect elimination order.
:::

::: proof
Let $G$ be chordal. By @lem:vcol-dirac-simplicial, $G$ has a simplicial vertex $v_1$. The graph $G - v_1$ is chordal, and by induction it has a perfect elimination order $v_2, \dots, v_n$. Then $v_1, \dots, v_n$ is one for $G$.

Conversely, let $v_1, \dots, v_n$ be a perfect elimination order, and let $C$ be a cycle of length at least 4. Let $v_i$ be the vertex of $C$ that comes first in the order. Its two neighbours on $C$ come later, so they are adjacent. They are not consecutive on $C$, since $C$ has length at least 4. So their edge is a chord of $C$.
:::

::: theorem thm:vcol-chordal-perfect (Chordal graphs are perfect) {lean="none: Mathlib has no perfect graphs and no greedy coloring in a given order"}
Let $v_1, \dots, v_n$ be a perfect elimination order of $G$. Greedy coloring in the order $v_n, v_{n-1}, \dots, v_1$ uses $\omega(G)$ colors. In particular, every chordal graph is perfect.
:::

::: proof
When greedy colors $v_i$, the colored neighbours of $v_i$ are its later neighbours in the elimination order. They form a clique together with $v_i$, so there are at most $\omega(G) - 1$ of them. So a color from $1, \dots, \omega(G)$ is free for $v_i$. Hence $\chi(G) \le \omega(G)$, and equality holds. Every induced subgraph of a chordal graph is chordal, so the same holds for it.
:::

## Lexicographic breadth first search

To find a perfect elimination order fast, D. J. Rose, R. E. Tarjan and G. S. Lueker used a breadth first search with a rule that breaks the ties [@rose1976].

::: algorithm alg:vcol-lexbfs (Lexicographic breadth first search)
**Input:** a graph $G$ with $n$ vertices.

**Output:** an order $\sigma_1, \dots, \sigma_n$ of the vertices.

1. Give every vertex the empty label.
2. For $i = n, n - 1, \dots, 1$: choose a vertex $v$ not yet chosen whose label is largest in the lexicographic order. Let $\sigma_{n+1-i} = v$. Append the number $i$ to the label of each neighbour of $v$ that is not yet chosen.
:::

A label is a decreasing list of numbers. A vertex whose neighbours were chosen earlier has the larger label, so the search visits the vertices as a breadth first search does.

```go file=examples/D3/coloring/coloring.go region=lexbfs
n := g.N()
label := make([][]int, n)
done := make([]bool, n)
order := make([]int, 0, n)
for i := n; i > 0; i-- {
    best := -1 // a vertex left with the largest label
    for v := 0; v < n; v++ {
        if !done[v] && (best < 0 || slices.Compare(label[v], label[best]) > 0) {
            best = v
        }
    }
    done[best] = true
    order = append(order, best)
    for _, w := range g.Neighbors(best) {
        if !done[w] {
            label[w] = append(label[w], i)
        }
    }
}
return order
```

::: theorem thm:vcol-lexbfs (Rose, Tarjan and Lueker) {lean="none: a statement about the output of the LexBFS algorithm, and Mathlib has no model of it"}
A graph $G$ is chordal if and only if the reverse of the order from @alg:vcol-lexbfs is a perfect elimination order.
:::

The direction "if" is @thm:vcol-chordal-peo, and we omit the other. With a better data structure, the search and the test of the order take time $O(n + m)$. The program takes time $O(n^2)$. The function `Chordal` runs the search and tests the order, and `ChordalColor` colors greedily in the search order, as in @fig:vcol-chordal.

::: figure fig:vcol-chordal {fig=d3-vcol-chordal width=1.0}
A chordal graph with eight vertices. (a) The numbers give a perfect elimination order, the reverse of the order from @alg:vcol-lexbfs. The later neighbours of each vertex form a clique. (b) Greedy coloring in the search order uses four colors, as many as the clique in the middle has vertices.
:::

## The perfect graph theorems

We state two theorems without proof. C. Berge conjectured both in 1961 [@berge1961].

::: theorem thm:vcol-perfect-graph (The perfect graph theorem) {lean="none: the perfect graph theorem is not in Mathlib; the proof is long"}
A graph is perfect if and only if its complement is perfect.
:::

L. Lovász proved this in 1972 [@lovasz1972b]. An induced odd cycle $C_{2r+1}$ with $r \ge 2$ is called an [odd hole]{.idx}, and the complement of one is an [odd antihole]{.idx}. A perfect graph contains neither, by the remark after @def:vcol-perfect and by the perfect graph theorem.

::: theorem thm:vcol-strong-perfect (The strong perfect graph theorem) {lean="none: the strong perfect graph theorem is not in Mathlib; its proof has about 150 pages"}
A graph is perfect if and only if it contains no odd hole and no odd antihole.
:::

M. Chudnovsky, N. Robertson, P. Seymour and R. Thomas proved this in 2006, in a paper of 179 pages [@chudnovsky2006].

::: check chk:vcol-perfect
1. Is the wheel $W_5$ perfect? Is $W_6$, with a rim of six vertices, perfect?
2. Which vertices of a tree are simplicial? Describe a perfect elimination order of a tree.
3. Show that a graph in which every vertex is simplicial is a disjoint union of complete graphs.
:::
