---
title: The graph of a matrix
---

From now on $A$ is symmetric and positive definite, of order $n$, with the Cholesky factorization $A = LL^{\mathsf T}$ (@thm:cholesky). A reordering of the unknowns replaces $A$ by $PAP^{\mathsf T}$ for a permutation matrix $P$. This matrix is again symmetric and positive definite, so its Cholesky factor exists, and the order can be chosen for sparsity alone. The tool for this choice is a graph.

::: definition def:spm-matrix-graph (Graph of a matrix)
Let $A$ be an $n \times n$ matrix with a symmetric sparsity pattern. The **graph of a matrix** $A$ is the graph $G(A)$ with the vertices $1, \dots, n$ and an edge $\{i, j\}$ for each pair $i \ne j$ with $a_{ij} \ne 0$.
:::

The diagonal plays no part in the graph. The neighbours of the vertex $i$ are the columns of the nonzeros of row $i$ off the diagonal, so the degree of $i$ is the number of these nonzeros. In the words of A1, the adjacency matrix of $G(A)$ (@def:adjacency-matrix) has a 1 exactly where $A$ has a nonzero off the diagonal. A reordering $PAP^{\mathsf T}$ does not change the graph; it only gives new numbers to its vertices. So an order of the unknowns is a numbering of the vertices, and we say "the vertex $j$" for the unknown in place $j$.

Example: the graph of the 5-point matrix of the $k \times k$ grid is the grid itself, with an edge between neighbouring points. The degree of a point is 4 inside, 3 on a side and 2 at a corner. So $A = D + \operatorname{diag}(4 - d_v) - W$, where $W$ is the adjacency matrix, $D$ is the diagonal of the degrees $d_v$, and $D - W$ is the graph Laplacian of the grid (@def:graph-laplacian). The 5-point matrix is the Laplacian of its graph plus a nonnegative diagonal that is positive at the points next to the edge of the square.

@fig:spm-graph shows a smaller example, which we use through this section and the next.

::: figure fig:spm-graph {fig=c3-spm-graph width=0.85}
(a) The pattern of a symmetric matrix of order 8 with 26 nonzeros: the diagonal, the entries next to it, the corners $(1, 8)$ and $(8, 1)$, and the pair $(1, 5)$, $(5, 1)$. (b) Its graph: the cycle $1, 2, \dots, 8$ with the chord $\{1, 5\}$. Each vertex has as many neighbours as its row has nonzeros off the diagonal.
:::

## Elimination graphs

Cholesky computes the factor column by column. Step $j$ takes the remaining matrix of order $n - j + 1$, divides its first column by the square root of the pivot to get column $j$ of $L$, and subtracts the outer product of this column from the rest. Recall from C1 what this does to the pattern (@prop:dls-graph-elimination): the graph of the new remaining matrix is the old graph without the vertex $j$, with all the neighbours of $j$ joined in pairs. The new edges are fill-in (@def:dls-fill-in).

So define the elimination graphs $G_0 = G(A)$ and, for $j = 1, \dots, n$, the graph $G_j$ on the vertices $j + 1, \dots, n$ that comes from $G_{j-1}$ by the removal of $j$ and the joining of its neighbours. Column $j$ of $L$ has its nonzeros below the diagonal in the rows of the neighbours of $j$ in $G_{j-1}$.

There is one gap in this description. An entry can become 0 when two numbers cancel exactly, as in $a_{ij} - a_{i1}a_{1j}/a_{11} = 0$. This happens only for special values of the entries, and a program cannot predict it from the pattern. So all sparse programs, and this chapter, work with the structure. The **structure** of $L$ is the set of positions $(i, j)$, $i \ge j$, that the elimination graphs give: the diagonal, and $(i, j)$ with $\{i, j\}$ an edge of $G_{j-1}$. A program stores all these positions, and in the rest of the chapter "$l_{ij} \ne 0$" means that $(i, j)$ is in the structure. For the 5-point matrices of the figures, the programs check that the structure is exactly the set of nonzeros of the computed factor.

::: figure fig:spm-elimination {fig=c3-spm-elimination width=0.95}
The elimination graphs of @fig:spm-graph. (a) After the removal of vertex 1 (hollow), its neighbours 2, 5 and 8 are joined in pairs: three fill edges (dashed). (b) Vertex 2 had the neighbours 3, 5 and 8, which adds $\{3, 5\}$ and $\{3, 8\}$. (c) Vertex 3 adds $\{4, 8\}$. The six fill edges of the three steps are six of the seven fill entries of $L$; the seventh, $(8, 6)$, comes from the step at vertex 5.
:::

Example: in @fig:spm-elimination the first step creates the fill edges $\{2, 5\}$, $\{2, 8\}$ and $\{5, 8\}$, so column 1 of $L$ has nonzeros in the rows 2, 5 and 8. At step 4 the vertex 4 has the neighbours 5 and 8, which are already joined. At step 5 the vertex 5 has the neighbours 6 and 8, which are not, and the edge $\{6, 8\}$ is the last fill. So $L$ has the 17 entries of the lower triangle of $A$ and 7 fill entries, 24 in all.

## The fill path theorem

The elimination graphs describe $L$ step by step. A theorem of Rose, Tarjan and Lueker reads the structure of $L$ directly from the graph of $A$ [@rose1976].

::: lemma lem:spm-elimination-path (Edges of the elimination graphs)
Let $0 \le k < u, w$. Then $\{u, w\}$ is an edge of $G_k$ if and only if $G(A)$ has a path from $u$ to $w$ whose inner vertices are all at most $k$.
:::

::: proof
Induction on $k$. For $k = 0$ the path has no inner vertices, so it is an edge of $G(A) = G_0$.

Let $k \ge 1$, and let $u, w > k$. Suppose first that $\{u, w\}$ is an edge of $G_k$. Either it was already an edge of $G_{k-1}$, and then the hypothesis gives a path with inner vertices at most $k - 1$. Or it is a fill edge of step $k$, and then $u$ and $w$ were both neighbours of $k$ in $G_{k-1}$. The hypothesis gives a path from $u$ to $k$ and a path from $k$ to $w$, each with inner vertices at most $k - 1$. Put them together. A vertex can occur on both parts; cut out the piece between its two occurrences. The result is a path from $u$ to $w$ whose inner vertices are $k$ and vertices below $k$.

Conversely, take a path from $u$ to $w$ with inner vertices at most $k$. If $k$ is not on it, its inner vertices are at most $k - 1$, so $\{u, w\}$ is an edge of $G_{k-1}$ by the hypothesis. The removal of $k$ removes no edge between two other vertices, so $\{u, w\}$ is an edge of $G_k$. If $k$ is on the path, it is an inner vertex, and it cuts the path into a path from $u$ to $k$ and a path from $k$ to $w$. Their inner vertices are at most $k - 1$, so $\{u, k\}$ and $\{k, w\}$ are edges of $G_{k-1}$. Step $k$ joins $u$ and $w$.
:::

::: theorem thm:spm-fill-path (Fill path theorem)
Let $i > j$. Then $l_{ij} \ne 0$ if and only if $G(A)$ has a path from $i$ to $j$ whose inner vertices are all smaller than $j$.
:::

::: proof
By definition, $l_{ij} \ne 0$ means that $\{i, j\}$ is an edge of $G_{j-1}$. By @lem:spm-elimination-path with $k = j - 1$, this holds exactly when there is a path from $i$ to $j$ with inner vertices at most $j - 1$.
:::

We call such a path a fill path. An edge $\{i, j\}$ of $G(A)$ is a fill path with no inner vertex, so every nonzero of $A$ below the diagonal stays a nonzero of $L$. A fill entry needs a longer path that goes around through vertices that come earlier.

::: figure fig:spm-fill-path {fig=c3-spm-fill-path width=0.85}
(a) In the graph of @fig:spm-graph, the path $8, 1, 2, 3, 4$ (accent) has the inner vertices 1, 2 and 3, all smaller than 4. So $l_{84} \ne 0$, although $a_{84} = 0$. (b) The structure of $L$, with the entries of $A$ in black and the 7 fill entries in the accent colour; the entry $(8, 4)$ has a frame. No path joins 7 and 5 through vertices below 5, and $l_{75} = 0$.
:::

Example: in @fig:spm-fill-path every path from 7 to 5 passes through 6 or through 8, and both are larger than 5. So $l_{75} = 0$. The path $8, 1, 5$ shows $l_{85} \ne 0$, and the path $8, 1, 2$ shows $l_{82} \ne 0$.

The theorem turns the question "which entries fill?" into a question about paths, and the rest of the chapter uses it in this form. It also shows that the order of the vertices below $j$ does not matter for column $j$; only the set of vertices that come before $j$ matters.

## The cost of a sparse factorization

Let $c_j$ be the number of nonzeros in column $j$ of $L$, the diagonal included. So $\operatorname{nnz}(L) = \sum_j c_j$ counts the lower triangle of $L$. Step $j$ of Cholesky takes one square root, divides the $c_j - 1$ entries below the diagonal by it, and subtracts the outer product of these entries from the remaining matrix. By symmetry it updates only the lower triangle with the diagonal of this outer product, $(c_j - 1)c_j/2$ entries, with one multiplication and one subtraction each. The total is

$$1 + (c_j - 1) + (c_j - 1)c_j = c_j^{2}$$

flops, and the factorization costs $W = \sum_j c_j^{2}$ flops. For a dense matrix $c_j = n - j + 1$ and $W = \sum_{m=1}^{n} m^{2} \approx n^{3}/3$, as in C1. The column counts decide both the storage and the work of a sparse factorization.

Now we can count the natural order of the grid exactly.

::: proposition prop:spm-band-grid (The band order of the grid)
Let $A$ be the 5-point matrix of the $k \times k$ grid in the natural order, $k \ge 2$, so $n = k^{2}$. For $i > j$, $l_{ij} \ne 0$ if and only if $i - j \le k$ and the pair is not two points of the first row of the grid at distance at least 2. So

$$\operatorname{nnz}(L) = k^{3} + k - 1,$$ {#eq:spm-band-count}

and the work $W$ satisfies $(k^{2} - 1)^{2} < W \le k^{2}(k + 1)^{2}$.
:::

::: proof
Let the vertex $j$ be the point $(r, c)$. The vertices with smaller numbers are the rows above $r$ and the points left of $c$ in row $r$.

If $i - j > k$, then $l_{ij} = 0$, since $L$ keeps the half-bandwidth $k$ of $A$ (@prop:dls-band-lu).

Let $1 \le d = i - j \le k$, and let $r \ge 2$. If $c + d \le k$, then $i$ is the point $(r, c + d)$ of the same row. The path from $j$ up to $(r - 1, c)$, along the row above to $(r - 1, c + d)$, and down to $i$ has its inner vertices in row $r - 1$, all smaller than $j$. If $c + d > k$, then $i$ is the point $(r + 1, c + d - k)$ of the next row, below the point $(r, c + d - k)$, which is left of $j$ or equal to it. The path from $j$ left along row $r$ to $(r, c + d - k)$ and down to $i$ has its inner vertices left of $j$. In both cases the fill path theorem gives $l_{ij} \ne 0$.

Let $r = 1$. If $c + d > k$, the same path along row 1 and down works. If $c + d \le k$, then $i$ is in row 1 too, right of $j$. A fill path with an inner vertex starts with a step from $i$ to a neighbour smaller than $j$. But the neighbours of $i$ are $i - 1 = j + d - 1 \ge j$, $i + 1$ and $i + k$. So a fill path is a single edge, and this edge exists only for $d = 1$. So $l_{ij} = 0$ for $d \ge 2$.

Count. The band $1 \le i - j \le k$ holds $\sum_{d=1}^{k} (n - d) = k^{3} - k(k + 1)/2$ pairs. The first row has $\binom{k}{2} - (k - 1) = (k - 1)(k - 2)/2$ pairs at distance at least 2. With the $k^{2}$ diagonal entries,

$$\operatorname{nnz}(L) = k^{2} + k^{3} - \frac{k(k + 1)}{2} - \frac{(k - 1)(k - 2)}{2} = k^{3} + k - 1.$$

For the work, each column has $c_j \le k + 1$, so $W \le k^{2}(k + 1)^{2}$. The columns of the rows $2, \dots, k - 1$ of the grid have exactly $c_j = k + 1$, and so has the last point of row 1. These are $(k - 2)k + 1 = (k - 1)^{2}$ columns, which give $(k - 1)^{2}(k + 1)^{2} = (k^{2} - 1)^{2}$, and the other columns add more.
:::

So the band of the grid fills almost completely, and the band order stores about $k^{3} = n^{3/2}$ numbers and costs about $k^{4} = n^{2}$ flops. For $k = 10$ the count is 1,009, the factor of @fig:spm-opening. For $k = 100$ it is 1,000,099, and the work is 100,666,897 flops, close to the upper bound $k^{2}(k + 1)^{2} = 102{,}010{,}000$.

::: check chk:spm-graph
1. Draw the graph of the tridiagonal matrix of order 5. Which fill paths does it have?
2. In @fig:spm-graph, find a fill path that shows $l_{83} \ne 0$.
3. Is $l_{64} \ne 0$ in @fig:spm-fill-path? Find a fill path or show that there is none.
:::
