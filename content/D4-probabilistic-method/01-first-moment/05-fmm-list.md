---
title: Random splits of colors
---

In a [[list-coloring|list coloring]] each vertex $v$ has its own list $L(v)$ of allowed colors, and adjacent vertices get different colors. The [[choice-number|choice number]] $\operatorname{ch}(G)$ is the least $k$ such that $G$ has such a coloring for every assignment of lists of size $k$. A bipartite graph has chromatic number 2, but D3 showed that its choice number can be large (@thm:lcol-bipartite-not-choosable). This section finds the choice number of the complete bipartite graph $K_{n,n}$ up to a factor $1 + o(1)$, with a random split for the upper bound and property B for the lower bound.

## The upper bound

In $K_{n,n}$ every left vertex is adjacent to every right vertex. So a coloring is proper exactly when no color is used on both sides. This suggests deciding first which colors may go left and which may go right.

::: theorem thm:fmm-list-knn (Erdős, Rubin and Taylor)
Let $k \ge 1$ and $n < 2^{k-1}$. Then $K_{n,n}$ is [[k-choosable-graph|k-choosable]]. Hence $\operatorname{ch}(K_{n,n}) \le \log_2 n + 2$ for every $n \ge 1$.
:::

::: proof
Let $L$ assign a list of at least $k$ colors to each vertex. Shrinking the lists only makes a coloring harder to find, so we may assume that every list has exactly $k$ colors. Send each color of the union of the lists to the left or to the right by a fair coin, independently. Call a left vertex bad if no color of its list went left, and a right vertex bad if no color of its list went right. Each vertex is bad with probability $2^{-k}$. Let $X$ be the number of bad vertices. By @eq:fmm-mean-count,
$$
\mathbb{E} X = 2n \, 2^{-k} < 1.
$$
By @eq:fmm-first-moment some split has no bad vertex. Give each left vertex a color of its list that went left, and each right vertex a color of its list that went right. Two adjacent vertices lie on different sides, so their colors differ. This is a proper $L$-coloring.

For the second claim, let $k = \lfloor \log_2 n \rfloor + 2$. Then $2^{k-1} = 2 \cdot 2^{\lfloor \log_2 n \rfloor} > n$, so $\operatorname{ch}(K_{n,n}) \le k \le \log_2 n + 2$.
:::

The proof gives a fast randomized algorithm: draw splits until one works. Each draw works with probability at least $1 - 2n 2^{-k}$. The function `Split` of the package `examples/D4/propertyb` does this.

@fig:fmm-list shows a case at the edge of the theorem. For $K_{4,4}$ with lists of 3 colors, the mean number of bad vertices is $8/8 = 1$, so the proof gives nothing. Still, 19 of the 64 splits of the six colors have no bad vertex.

::: figure fig:fmm-list {fig=d4-fmm-list width=0.95}
A random split of the colors for $K_{4,4}$, with lists of 3 colors from $\{0, \dots, 5\}$. (a) The left lists $\{0,1,2\}$, $\{0,3,4\}$, $\{1,3,5\}$, $\{2,4,5\}$, the right lists $\{0,1,3\}$, $\{0,2,5\}$, $\{1,4,5\}$, $\{2,3,4\}$, and the split that sends $0, 1, 2$ left. Each vertex finds a color on its side, which gives the colors $0, 0, 1, 2$ on the left and $3, 5, 4, 3$ on the right. (b) The 64 splits by their number of bad vertices: 19, 30, 13, 0 and 2 splits with 0 to 4 bad vertices. The mean, dashed, is exactly 1.
:::

## The lower bound

The lists of the upper bound come from a hypergraph, and a hypergraph without property B gives lists that defeat every split.

::: proposition prop:fmm-list-lower (Lists from a hypergraph)
Let $H$ be a $k$-uniform hypergraph with $m$ edges and without property B. Then $K_{m,m}$ is not $k$-choosable. Hence $\operatorname{ch}(K_{n,n}) > k$ for every $n \ge m(k)$.
:::

::: proof
Let $E_1, \dots, E_m$ be the edges of $H$, and use the points of $H$ as colors. Give the $i$th left vertex $u_i$ and the $i$th right vertex $w_i$ the list $E_i$. Suppose that $c$ is a proper coloring with $c(u_i), c(w_i) \in E_i$ for all $i$, and let $R$ be the set of colors used on the left side.

Each edge $E_i$ contains the color $c(u_i) \in R$. Each right vertex $w_j$ is adjacent to every left vertex, so $c(w_j) \notin R$, and $E_j$ contains a point outside $R$. So the coloring of the points of $H$ that makes $R$ red and the rest blue has no monochromatic edge, against the choice of $H$. Hence no proper coloring from these lists exists.

For $n \ge m(k)$, the graph $K_{n,n}$ contains $K_{m(k),m(k)}$. Give the vertices of this subgraph the lists above and the other vertices any $k$ colors. A proper coloring of $K_{n,n}$ from these lists would color the subgraph. So $K_{n,n}$ is not $k$-choosable.
:::

The complete $k$-uniform hypergraph on $2k - 1$ points gives D3's example, $K_{m,m}$ with $m = \binom{2k-1}{k}$ (@thm:lcol-bipartite-not-choosable). The Fano plane of @prop:fmm-m3 does better for $k = 3$: $K_{7,7}$ is not 3-choosable, where D3 needed $K_{10,10}$.

## The choice number of $K_{n,n}$

Now combine the two bounds. By @thm:fmm-property-b-upper, $m(k) < k^2 2^k$. Given a large $n$, let $k$ be the largest integer with $k^2 2^k \le n$. Then $n \ge m(k)$, and @prop:fmm-list-lower gives $\operatorname{ch}(K_{n,n}) > k$. Since $(k+1)^2 2^{k+1} > n$, we have $k + 1 + 2\log_2(k + 1) > \log_2 n$, so $k \ge \log_2 n - 3 \log_2 \log_2 n$ for large $n$. With @thm:fmm-list-knn,
$$
\log_2 n - 3 \log_2 \log_2 n < \operatorname{ch}(K_{n,n}) \le \log_2 n + 2,
$$
and so $\operatorname{ch}(K_{n,n}) = (1 + o(1)) \log_2 n$. Both bounds come from the first moment method, one with a random split of colors, the other with a random hypergraph. This answers the question that D3 left open after @thm:lcol-bipartite-not-choosable. Erdős, Rubin and Taylor found the answer in their paper on choosability [@erdos1979].

::: check chk:fmm-list
1. What bound on $\operatorname{ch}(K_{3,3})$ does @thm:fmm-list-knn give?
2. In the proof of @thm:fmm-list-knn, why may we shrink every list to exactly $k$ colors?
3. Which splits of the colors in @fig:fmm-list have 4 bad vertices?
:::
