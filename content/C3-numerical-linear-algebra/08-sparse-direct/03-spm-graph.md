---
title: The graph of a matrix
---

From now on $A$ is symmetric positive definite, of order $n$, with $A = LL^{\mathsf T}$ (@thm:cholesky). A reordering $PAP^{\mathsf T}$ is again symmetric positive definite, so we can choose the order for sparsity only. The tool for this choice is a graph.

::: definition def:spm-matrix-graph (Graph of a matrix)
Let $A$ be an $n \times n$ matrix with a symmetric sparsity pattern. The **graph of a matrix** $A$ is the graph $G(A)$ with the vertices $1, \dots, n$ and an edge $\{i, j\}$ for each pair $i \ne j$ with $a_{ij} \ne 0$.
:::

::: lean def:spm-matrix-graph
:::

The adjacency matrix of $G(A)$ (@def:adjacency-matrix) has a 1 where $A$ has a nonzero off the diagonal. A reordering gives new numbers to the vertices and keeps the graph. So an order of the unknowns is a numbering of the vertices. The graph of the 5-point matrix is the grid itself, and the matrix is its graph Laplacian (@def:graph-laplacian) plus a nonnegative diagonal. @fig:spm-graph shows a smaller example.

::: figure fig:spm-graph {fig=c3-spm-graph width=0.85}
(a) The pattern of a symmetric matrix of order 8 with 26 nonzeros: the diagonal, the entries next to it, the corners $(1, 8)$ and $(8, 1)$, and the pair $(1, 5)$, $(5, 1)$. (b) Its graph: the cycle $1, 2, \dots, 8$ with the chord $\{1, 5\}$. Each vertex has as many neighbours as its row has nonzeros off the diagonal.
:::

## Elimination graphs

Recall from C1 what a step of elimination does to the pattern (@prop:dls-graph-elimination). The graph of the new remaining matrix is the old graph without the vertex $j$, with all the neighbours of $j$ joined in pairs. The new edges are fill-in (@def:dls-fill-in).

So let $G_0 = G(A)$. For $j = 1, \dots, n$, the elimination graph $G_j$ on the vertices $j + 1, \dots, n$ comes from $G_{j-1}$ by the removal of $j$ and the joining of its neighbours. Column $j$ of $L$ has its nonzeros below the diagonal in the rows of the neighbours of $j$ in $G_{j-1}$.

An entry can also become 0 by exact cancellation, which the pattern cannot predict. So programs work with the structure of $L$: the diagonal, and the $(i, j)$ with $\{i, j\}$ an edge of $G_{j-1}$. In this chapter "$l_{ij} \ne 0$" means that $(i, j)$ is in the structure.

Example: @fig:spm-elimination shows the first three steps for the graph of @fig:spm-graph. The first step creates the fill edges $\{2, 5\}$, $\{2, 8\}$ and $\{5, 8\}$. At step 4 the neighbours 5 and 8 of vertex 4 are already joined. At step 5 the neighbours 6 and 8 are not, and $\{6, 8\}$ is the last fill. So $L$ has the 17 entries of the lower triangle of $A$ and 7 fill entries, 24 in all.

::: figure fig:spm-elimination {fig=c3-spm-elimination width=0.95}
The elimination graphs of @fig:spm-graph. (a) After the removal of vertex 1 (hollow), its neighbours 2, 5 and 8 are joined in pairs: three fill edges (dashed). (b) Vertex 2 had the neighbours 3, 5 and 8, which adds $\{3, 5\}$ and $\{3, 8\}$. (c) Vertex 3 adds $\{4, 8\}$. The seventh fill entry, $(8, 6)$, comes from the step at vertex 5.
:::

## The fill path theorem

A theorem of Rose, Tarjan and Lueker reads the structure of $L$ directly from the graph of $A$ [@rose1976].

::: lemma lem:spm-elimination-path (Edges of the elimination graphs) {lean="none: the elimination graphs G_k are defined in the text by the steps of symbolic elimination, which Mathlib does not model"}
Let $0 \le k < u, w$. Then $\{u, w\}$ is an edge of $G_k$ if and only if $G(A)$ has a path from $u$ to $w$ whose inner vertices are all at most $k$.
:::

::: proof
Induction on $k$. For $k = 0$ the path has no inner vertices, so it is an edge of $G_0$.

Let $k \ge 1$, and let $u, w > k$. Suppose that $\{u, w\}$ is an edge of $G_k$. If it is an edge of $G_{k-1}$, the hypothesis gives the path. Otherwise $u$ and $w$ were both neighbours of $k$ in $G_{k-1}$. The hypothesis gives a path from $u$ to $k$ and a path from $k$ to $w$, with inner vertices at most $k - 1$. Join them, and cut out any loop. The result is a path from $u$ to $w$ with inner vertices at most $k$.

Conversely, take a path from $u$ to $w$ with inner vertices at most $k$. If $k$ is not on it, $\{u, w\}$ is an edge of $G_{k-1}$ by the hypothesis, and the removal of $k$ keeps it. If $k$ is on it, $k$ cuts it into two paths with inner vertices at most $k - 1$. So $\{u, k\}$ and $\{k, w\}$ are edges of $G_{k-1}$, and step $k$ joins $u$ and $w$.
:::

::: theorem thm:spm-fill-path (Fill path theorem) {lean="none: the statement assumes that no cancellation occurs, a structural assumption that the text leaves informal, and Mathlib has no symbolic Cholesky factorization"}
Let $i > j$. Then $l_{ij} \ne 0$ if and only if $G(A)$ has a path from $i$ to $j$ whose inner vertices are all smaller than $j$.
:::

::: proof
By definition, $l_{ij} \ne 0$ means that $\{i, j\}$ is an edge of $G_{j-1}$. Apply @lem:spm-elimination-path with $k = j - 1$.
:::

We call such a path a fill path. An edge of $G(A)$ is a fill path, so every nonzero of $A$ stays a nonzero of $L$. @fig:spm-fill-path shows an example.

::: figure fig:spm-fill-path {fig=c3-spm-fill-path width=0.85}
(a) In the graph of @fig:spm-graph, the path $8, 1, 2, 3, 4$ (accent) has the inner vertices 1, 2 and 3, all smaller than 4. So $l_{84} \ne 0$, although $a_{84} = 0$. (b) The structure of $L$, with the entries of $A$ in black and the 7 fill entries in the accent colour; the entry $(8, 4)$ has a frame. No path joins 7 and 5 through vertices below 5, and $l_{75} = 0$.
:::

## The cost of a sparse factorization

Let $c_j$ be the number of nonzeros in column $j$ of $L$, the diagonal included. Step $j$ takes one square root, $c_j - 1$ divisions, and an update of $(c_j - 1)c_j/2$ entries with two flops each. The total is

$$1 + (c_j - 1) + (c_j - 1)c_j = c_j^{2}$$

flops, and the factorization costs $W = \sum_j c_j^{2}$ flops, about $n^{3}/3$ for a dense matrix.

::: proposition prop:spm-band-grid (The band order of the grid) {lean="none: the count rests on the fill path theorem, thm:spm-fill-path, which is also not stated, and on a count of paths in the grid"}
Let $A$ be the 5-point matrix of the $k \times k$ grid in the natural order, $k \ge 2$, so $n = k^{2}$. For $i > j$, $l_{ij} \ne 0$ if and only if $i - j \le k$ and the pair is not two points of the first row of the grid at distance at least 2. So

$$\operatorname{nnz}(L) = k^{3} + k - 1,$$ {#eq:spm-band-count}

and the work $W$ satisfies $(k^{2} - 1)^{2} < W \le k^{2}(k + 1)^{2}$.
:::

::: proof
Let $j$ be the point $(r, c)$. If $i - j > k$, then $l_{ij} = 0$ by @prop:dls-band-lu. Let $1 \le d = i - j \le k$. If $i$ is in row $r + 1$, the path from $j$ left along row $r$ and down to $i$ is a fill path. If $i$ is in row $r \ge 2$, the path from $j$ up, along row $r - 1$ and down to $i$ is one. If $i$ is in row 1, its neighbours $i - 1$, $i + 1$ and $i + k$ are not smaller than $j$, so only $d = 1$ gives a fill path.

The band holds $\sum_{d=1}^{k} (n - d) = k^{3} - k(k + 1)/2$ pairs, and the first row has $(k - 1)(k - 2)/2$ excluded pairs. With the $k^{2}$ diagonal entries this gives $k^{3} + k - 1$. Each $c_j \le k + 1$, and the $(k - 1)^{2}$ columns of the rows $2, \dots, k - 1$ and the last point of row 1 have $c_j = k + 1$.
:::

So the band fills almost completely: about $n^{3/2}$ numbers and $n^{2}$ flops. For $k = 100$ the factor has 1,000,099 nonzeros, and the work is 100,666,897 flops.

::: check chk:spm-graph
1. Draw the graph of the tridiagonal matrix of order 5. Which fill paths does it have?
2. In @fig:spm-graph, find a fill path that shows $l_{83} \ne 0$.
3. Is $l_{64} \ne 0$ in @fig:spm-fill-path? Find a fill path or show that there is none.
:::
