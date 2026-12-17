---
title: Edge colorings
---

Eight teams play a tournament in which each team meets each other team once. In each round every team plays one game. How many rounds are needed? Make the teams the vertices of $K_8$ and the games its edges. A round is a set of games in which no team plays twice, that is, a matching (@def:matching). A schedule splits the 28 edges of $K_8$ into matchings, and each matching is a round. Each team plays 7 games, one per round, so at least 7 rounds are needed. We show that 7 rounds are enough.

## Colorings of the edges

::: definition def:edge-coloring (Edge coloring)
Let $G$ be a graph and $k \ge 1$. An **edge coloring** of $G$ with $k$ colors is a function from the edges of $G$ to $\{1, \dots, k\}$ such that two edges with a common end have different colors. The **chromatic index** $\chi'(G)$ is the least $k$ for which $G$ has an edge coloring with $k$ colors.
:::

Each color class of an edge coloring is a matching, and an edge coloring with $k$ colors is a partition of the edges into $k$ matchings. At a vertex of degree $d$, the $d$ edges need $d$ different colors. So
$$ \chi'(G) \ge \Delta(G) . $$ {#eq:col-index-lower}
A greedy method colors each edge with the least color not used at its two ends. An edge shares an end with at most $2\Delta(G) - 2$ other edges, so this uses at most $2\Delta(G) - 1$ colors. The truth is much closer to the lower bound, as V. G. Vizing proved in 1964.

::: theorem thm:col-vizing (Vizing's theorem)
Every graph $G$ has $\Delta(G) \le \chi'(G) \le \Delta(G) + 1$.
:::

::: lean thm:col-vizing
:::

We do not prove the theorem; see [@west2001, Section 7.1]. Both values occur. An even cycle has $\chi' = 2 = \Delta$. An odd cycle $C_n$ has $\chi' = 3 = \Delta + 1$, since each color class is a matching with at most $(n - 1)/2$ of the $n$ edges, so two classes cannot hold them all.

## A round robin

::: proposition prop:col-round-robin (Edge colorings of complete graphs)
Let $n \ge 2$. Then $\chi'(K_n) = n - 1$ when $n$ is even, and $\chi'(K_n) = n$ when $n$ is odd.
:::

::: proof
Let $n$ be even and $m = n - 1$, which is odd. Name the vertices $0, 1, \dots, m - 1$ and $\infty$. For each round $r \in \{0, \dots, m - 1\}$, let $M_r$ consist of the edges $\{i, j\}$ with $i \ne j$, $i, j < m$ and $i + j \equiv 2r \pmod{m}$, together with the edge $\{r, \infty\}$.

We show that $M_r$ is a perfect matching. Since $m$ is odd, 2 has an inverse modulo $m$. Take a vertex $i < m$. Its partner in $M_r$ must be the $j$ with $j \equiv 2r - i \pmod m$, and this $j$ is unique. It equals $i$ exactly when $2i \equiv 2r$, that is, when $i = r$. So each $i \ne r$ has exactly one partner $j \ne i$ below $m$, and $r$ has none there; $r$ is matched with $\infty$. Each edge lies in exactly one $M_r$, since $r$ is fixed by $2r \equiv i + j$, or by $r = i$ for the edge $\{i, \infty\}$. So the $m$ rounds give an edge coloring with $m = n - 1$ colors. By @eq:col-index-lower, $\chi'(K_n) \ge \Delta = n - 1$.

Let $n$ be odd. A matching in $K_n$ has at most $(n - 1)/2$ edges, so $k$ matchings hold at most $k(n - 1)/2$ edges. All $n(n - 1)/2$ edges must be covered, so $k \ge n$. For the upper bound, add a vertex to get $K_{n+1}$, color its edges with $n$ colors, and remove the new vertex again.
:::

The Go function below builds the schedule. It uses that $(m + 1)/2$ is the inverse of 2 modulo $m$, since $2 \cdot (m + 1)/2 = m + 1 \equiv 1$.

```go file=examples/D1/coloring/coloring.go region=roundrobin
m := n - 1 // the number of rounds; n is even
col := make([][]int, n)
for i := range col {
    col[i] = make([]int, n)
}
for i := 0; i < m; i++ {
    for j := i + 1; j < m; j++ {
        r := (i + j) * (m + 1) / 2 % m // the r with 2r = i + j mod m
        col[i][j], col[j][i] = r, r
    }
    col[i][m], col[m][i] = i, i // i meets m in round i, the one round without a partner
}
return col
```

For the eight teams of the opening, $m = 7$, and team 7 plays the role of $\infty$. In round 0, team 0 plays team 7, and the other games are $\{1, 6\}$, $\{2, 5\}$ and $\{3, 4\}$, the pairs with sum 7, which is 0 modulo 7.

::: example ex:col-index-examples (Chromatic indices)
1. A star with $d$ leaves has $\chi' = d$: all edges share the center, and $d$ colors suffice.
2. The complete bipartite graph $K_{3,3}$ has $\chi' = 3$. Name the parts $\{u_0, u_1, u_2\}$ and $\{w_0, w_1, w_2\}$, and give the edge $u_i w_j$ the color $i + j \bmod 3$.
:::

The second example is a case of a theorem of D. Kőnig from 1916: every bipartite graph has $\chi'(G) = \Delta(G)$. It is related to the matchings of Chapter 12, and @exr:col-konig-edge asks you to prove it for regular bipartite graphs.

::: pitfall pit:col-index-not-chromatic (The chromatic index is not the chromatic number)
The symbols $\chi(G)$ and $\chi'(G)$ look alike, but they measure different things. The star with $d$ leaves has $\chi = 2$ and $\chi' = d$. The complete graph $K_4$ has $\chi = 4$ and $\chi' = 3$. Bounds for one of the two numbers do not carry over to the other.
:::

::: check chk:col-edge
1. What is $\chi'(K_6)$? Write down the round 0 of the schedule of the proof.
2. Find $\chi'(C_7)$ and $\chi'(K_7)$.
3. A graph has a vertex of degree 5. What can you say about its chromatic index?
:::
