---
title: Nested dissection
---

Minimum degree decides locally, one vertex at a time. Nested dissection decides globally: it cuts the graph into two pieces by a small set of vertices, numbers this set last, and does the same to each piece. On the grid this gives an order whose fill and work we can bound, and the bound for the work is the best possible.

## Separators

::: definition def:spm-separator (Vertex separator)
Let $G$ be a graph with the vertex set $V$. A **vertex separator** of $G$ is a set $S \subseteq V$ such that $V \setminus S$ is the union of two disjoint sets $V_1$ and $V_2$ with no edge between $V_1$ and $V_2$.
:::

A separator is useful when it is small and the two parts have about the same size. Every column of the $k \times k$ grid is a separator of $k$ vertices, and the middle column leaves two parts of almost $k^{2}/2$ vertices each.

Number $V_1$ first, then $V_2$, then $S$. The matrix and its factor then have the block forms

$$A = \begin{pmatrix} A_{11} & 0 & A_{13} \\ 0 & A_{22} & A_{23} \\ A_{31} & A_{32} & A_{33} \end{pmatrix}, \qquad L = \begin{pmatrix} L_{11} & 0 & 0 \\ 0 & L_{22} & 0 \\ L_{31} & L_{32} & L_{33} \end{pmatrix}.$$ {#eq:spm-separator-blocks}

The zero block of $A$ holds because there are no edges between $V_1$ and $V_2$. The zero block of $L$ follows from the fill path theorem: for $i \in V_2$ and $j \in V_1$, every path from $i$ to $j$ passes through $S$, whose vertices come after $j$, so $l_{ij} = 0$. The blocks $L_{11}$ and $L_{22}$ are the factors of $A_{11}$ and $A_{22}$, and they can be computed at the same time. Only the last block $L_{33}$ is dense in general, and it is small when $S$ is small.

::: definition def:spm-nested-dissection (Nested dissection)
**Nested dissection** orders the vertices of a graph as follows. Find a separator $S$ with the parts $V_1$ and $V_2$. Order the graph on $V_1$ by nested dissection, then the graph on $V_2$ by nested dissection, and give the vertices of $S$ the last numbers. A graph with one vertex, or with no edge, is ordered in any way.
:::

A. George introduced the method for the grid of the finite element method in 1973 [@george1973]. For the grid the separators are rows and columns. Our rule takes a rectangle of the grid and cuts it by its middle column when it is at least as wide as it is high, and by its middle row otherwise.

::: algorithm alg:spm-nested-dissection (Nested dissection of a grid)
1. procedure ND(rectangle $R$)
2. | if $R$ is empty, return
3. | if $R$ is at least as wide as it is high, $S \leftarrow$ the middle column of $R$; else $S \leftarrow$ the middle row
4. | ND(the part of $R$ before $S$), ND(the part of $R$ after $S$)
5. | number the vertices of $S$ next
6. ND(the whole $k \times k$ grid)
:::

```go file=examples/C3/sparse/sparse.go region=nested-dissection
@@nested-dissection@@
```

::: figure fig:spm-nd-grid {fig=c3-spm-nd-grid width=0.8}
The separators of nested dissection on the $15 \times 15$ grid at the first three levels. Level 1 (series 1) is the middle column of 15 points, numbered last. Level 2 is the middle rows of the two halves, of 7 points each. Level 3 is the middle columns of the four squares of side 7, again of 7 points each. These $15 + 14 + 28 = 57$ points leave 8 rectangles of 7 rows and 3 columns, with no edge between two of them; the next levels cut them further.
:::

Let $k = 2^{p} - 1$. Then the rule cuts each square of side $m = 2^{q} - 1$ by its middle column into two rectangles of $m$ rows and $w = (m - 1)/2$ columns. It cuts each of these by its middle row into two squares of side $w = 2^{q-1} - 1$. So the squares of the recursion have the sides $2^{p} - 1, 2^{p-1} - 1, \dots, 1$, and there are $4^{\ell}$ squares of side $2^{p-\ell} - 1$ at the level $\ell = 0, \dots, p - 1$. @fig:spm-nd-grid shows $k = 15$.

## The count for the grid

The proof rests on one fact about the columns of a separator: their fill cannot leave the region of the recursion and its border.

::: lemma lem:spm-nd-boundary (Fill of a separator)
Let $R$ be a rectangle of the recursion, with its separator $S$. Let $B(R)$ be the set of grid points outside $R$ that have a neighbour in $R$. If $j \in S$ and $l_{ij} \ne 0$ with $i > j$, then $i \in S \cup B(R)$.
:::

::: proof
The vertices of $R$ get consecutive numbers, the vertices of the two parts of $R$ before those of $S$. Every point of $B(R)$ lies in the separator of a rectangle that contains $R$, since the recursion cut $R$ off from the rest of the grid by these separators. So the points of $B(R)$ come after all points of $R$.

Let $l_{ij} \ne 0$, and take a fill path from $j$ to $i$. Follow it from $j$. If it leaves $R$, the first vertex outside $R$ is in $B(R)$, so it is larger than $j$, and it cannot be an inner vertex. So it is $i$. Otherwise the whole path is in $R$, and $i \in R$ with $i > j$, so $i \in S$.
:::

::: theorem thm:spm-nested-dissection-grid (Nested dissection of the grid)
Let $k = 2^{p} - 1$, and let $A$ be the 5-point matrix of the $k \times k$ grid in the order of @alg:spm-nested-dissection. Then

$$\operatorname{nnz}(L) < 8 (k + 1)^{2} \log_2 (k + 1) \quad \text{and} \quad W < 75 (k + 1)^{3}.$$
:::

::: proof
Each vertex is in exactly one separator of the recursion, so we can count the columns of $L$ separator by separator. By @lem:spm-nd-boundary, a column $j$ of a separator $S$ has its nonzeros among the vertices of $S$ that come after $j$, with $j$ itself, and the points of $B(R)$. So the column of the $t$-th vertex of a separator of $s$ vertices has $c_j \le s - t + 1 + \lvert B(R) \rvert$.

Take a square $R$ of side $m \ge 3$, and let $w = (m - 1)/2$. Its separator is a column of $m$ points, and $\lvert B(R) \rvert \le 4m$, at most $m$ points on each side. These columns give

$$\sum_{t=1}^{m} (m - t + 1 + 4m) = \frac{m(m + 1)}{2} + 4m^{2}.$$

Each of the two rectangles of $m$ rows and $w$ columns has a separator of $w$ points and a border of at most $2m + 2w$ points. Its columns give at most $\frac{w(w + 1)}{2} + w(2m + 2w)$. With $w = (m - 1)/2$, the two rectangles together give $w(w + 1) + 4mw + 4w^{2} = \frac{13m^{2} - 16m + 3}{4}$. So the columns of the three separators that belong to the square sum to at most

$$\frac{m(m + 1)}{2} + 4m^{2} + \frac{13m^{2} - 16m + 3}{4} = 7.75\, m^{2} - 3.5\, m + 0.75 < 7.75\, m^{2}.$$

A square of side 1 is one vertex with at most 4 border points, which gives $c_j \le 5 < 7.75$. At the level $\ell$ there are $4^{\ell}$ squares of side $m_\ell = 2^{p-\ell} - 1 < 2^{p-\ell}$. So

$$\operatorname{nnz}(L) < \sum_{\ell=0}^{p-1} 4^{\ell} \cdot 7.75 \cdot 4^{p-\ell} = 7.75\, p\, 4^{p} = 7.75 (k + 1)^{2} \log_2 (k + 1).$$

For the work, a separator of $s$ points with the border $b$ gives $\sum_{t=1}^{s} (s - t + 1 + b)^{2} \le s(s + b)^{2}$. For the column of the square this is at most $m(5m)^{2} = 25 m^{3}$. For each rectangle, $s = w < m/2$ and $s + b \le 3w + 2m < 3.5 m$, which gives less than $\frac{m}{2} (3.5 m)^{2} = 6.125 m^{3}$. So a square gives less than $37.25\, m^{3}$, and a square of side 1 gives $25$. Then

$$W < \sum_{\ell=0}^{p-1} 4^{\ell} \cdot 37.25 \cdot 8^{p-\ell} = 37.25 \cdot 8^{p} \sum_{\ell=0}^{p-1} 2^{-\ell} < 74.5 \cdot 8^{p} = 74.5 (k + 1)^{3}.$$
:::

With $n = k^{2}$, nested dissection gives $O(n \log n)$ nonzeros and $O(n^{3/2})$ flops, against $n^{3/2}$ nonzeros and $n^{2}$ flops for the band order (@prop:spm-band-grid). The constants of the proof are generous. The program finds these exact counts:

| $k$ | $\operatorname{nnz}(L)$, nested dissection | $\operatorname{nnz}(L)$, natural order | $W$, nested dissection |
| --- | --- | --- | --- |
| 3 | 26 | 29 | 82 |
| 7 | 288 | 349 | 1,926 |
| 15 | 2,272 | 3,389 | 29,358 |
| 31 | 14,792 | 29,821 | 349,790 |
| 63 | 85,416 | 250,109 | 3,577,502 |
| 127 | 455,560 | 2,048,509 | 33,262,270 |
| 255 | 2,299,784 | 16,581,629 | 291,440,158 |

For $k = 255$ the count is $4.4 (k + 1)^{2} \log_2 (k + 1)$ and the work is $17.4 (k + 1)^{3}$. The natural order has 7.2 times as many nonzeros, and its work is more than $(k^{2} - 1)^{2} \approx 4.2 \cdot 10^{9}$ flops, more than 14 times as much.

::: figure fig:spm-fill-growth {fig=c3-spm-fill-growth width=0.85}
The nonzeros of $L$ for the $k \times k$ grid, $k = 3, 7, \dots, 255$, on log scales. The natural order gives exactly $k^{3} + k - 1$, a line of slope 3. Nested dissection stays below the dashed bound $8 (k + 1)^{2} \log_2 (k + 1)$, with a slope near 2. The ratio of the two counts grows from 1.1 at $k = 3$ to 7.2 at $k = 255$.
:::

Can another order do better? For the work, the answer is no.

::: theorem thm:spm-hmr-lower (Hoffman, Martin and Rose)
There is a constant $c > 0$ such that for every $k$ and every order of the $k \times k$ grid, the Cholesky factorization of the 5-point matrix costs at least $c k^{3}$ flops.
:::

We do not prove this theorem [@hoffmanmartinrose1973]. The idea is that at some step of any elimination, the eliminated vertices form a region whose border has at least of the order of $k$ points. The border is a clique of the elimination graph, so a dense block of this order must be factored, at a cost of the order of $k^{3}$ (@exr:spm-hmr). So nested dissection is optimal for the work, up to a constant factor.

@fig:spm-orderings compares the four orders of the chapter on the $30 \times 30$ grid. Nested dissection is not the best one here: minimum degree has fewer nonzeros, as it has on the $100 \times 100$ grid. But minimum degree has no proven bound, and the separators of nested dissection give the program its structure: large dense blocks and a short, wide elimination tree.

::: figure fig:spm-orderings {fig=c3-spm-orderings width=0.95}
The structure of $L$ for the $30 \times 30$ grid, $n = 900$, in four orders, with the number of nonzeros: natural 27,029, reverse Cuthill-McKee 19,315, minimum degree 10,351, nested dissection 13,699. The lower triangle of $A$ has 2,640 nonzeros. Each $3 \times 3$ block of $L$ that holds a nonzero is drawn as one square.
:::

## Supernodes and the multifrontal method

The last columns of a nested dissection order form dense blocks. In the nested dissection order of @fig:spm-etree (b) the columns 6, 7, 8 and 9 have the structures $\{6, 7, 8, 9\}$, $\{7, 8, 9\}$, $\{8, 9\}$ and $\{9\}$: a full lower triangle. In general, a **supernode** is a set of consecutive columns $j, j + 1, \dots, j + s - 1$ of $L$ whose diagonal block is a full lower triangle and whose rows below the block are the same for all of them. Then the columns form a chain of the elimination tree, and their counts decrease by 1 from each column to the next. A supernode of $s$ columns with $r$ rows below the block is a dense matrix of $s + r$ rows and $s$ columns. A program stores it as one dense array, with one list of row indices for all its columns. It computes it with dense matrix operations, which run many times faster than operations on single entries with indirect indices. The separators of nested dissection give large supernodes, and minimum degree gives many too.

The **multifrontal method** of I. S. Duff and J. K. Reid organizes the factorization by the tree [@duffreid1983]. For each column $j$ it forms a dense frontal matrix of order $c_j$, on the rows of the structure of column $j$. The frontal matrix starts with the entries of column $j$ of $A$. Then it adds the update matrices of the children of $j$. The update matrix of a child $c$ is the part of the frontal matrix of $c$ that remains after the elimination of $c$, a Schur complement, and its rows are a subset of the rows of $j$ by @prop:spm-symbolic. One step of dense elimination on the frontal matrix gives column $j$ of $L$ and the update matrix of $j$, which waits for the parent. The work is all dense, and with supernodes each front eliminates several columns at once. The update matrices wait on a stack when the tree is visited in postorder, with the children of each vertex before the vertex. The method also handles symmetric indefinite matrices, with pivots chosen inside each front.

## Unsymmetric matrices and threshold pivoting

For a matrix that is not symmetric positive definite, LU needs pivoting for stability, and the pivots depend on the values. Partial pivoting takes the largest entry of the column, which may sit in a dense row and cause much fill. **Threshold pivoting** relaxes the choice. A candidate $a_{ij}$ of the remaining matrix is accepted when

$$\lvert a_{ij} \rvert \ge \tau \max_{s} \lvert a_{sj} \rvert$$

for a parameter $0 < \tau \le 1$, the maximum over the rows $s$ of the remaining matrix. Among the accepted candidates the program takes one with a small Markowitz product. Then each multiplier has size at most $1/\tau$, and each step can make the entries grow by a factor of at most $1 + 1/\tau$. For $\tau = 1$ this is partial pivoting, with the factor 2 of C1. Programs use values such as $\tau = 0.1$, which keep the growth moderate in practice and leave much freedom for sparsity. The structure of $L$ and $U$ now depends on the pivots, so the symbolic phase can only bound it. These programs combine the ideas of this chapter with dynamic data structures [@davis2006, Chapter 6].

## Graphs, trees and separators in D1 {#sec:spm-link-d1 link=D1}

This section links the chapter to the graph theory of D1. The elimination tree is a [[tree|tree]] in the sense of D1 (@def:tree) when $G(A)$ is [[connected-graph|connected]] (@def:connected): it has $n$ vertices and $n - 1$ edges, and it has no cycle. A fill path is a [[graph-path|path]] (@def:path) with a condition on its inner vertices. The levels of the Cuthill-McKee order are the levels of [[breadth-first-search|breadth-first search]] (@alg:bfs), the vertices at distance $t$ from the start vertex (@thm:bfs-distance). Each step of elimination turns the neighbours of a vertex into a [[clique|clique]].

The grid is a [[planar-graph|planar graph]]: it can be drawn in the plane without crossing edges (@def:plane-graph). The separators of the grid have about $\sqrt{n}$ vertices, and a theorem of R. J. Lipton and R. E. Tarjan says that every planar graph has separators of this size.

::: proposition prop:spm-planar-separator (Planar separator theorem)
Every planar graph with $n$ vertices has a vertex separator $S$ with $\lvert S \rvert \le 2\sqrt{2}\sqrt{n}$ whose two parts have at most $2n/3$ vertices each. Such a separator can be found in $O(n)$ operations.
:::

We do not prove this theorem [@lipton1979]; @exr:spm-planar outlines the proof. Its proof uses a breadth-first search tree and Euler's formula (@thm:euler-formula). With it, nested dissection works on every planar graph, the graphs of the finite element method on a plane region among them, and gives $O(n \log n)$ nonzeros and $O(n^{3/2})$ flops, the bounds of the grid with other constants. For the grids of three dimensions the separators are planes of about $n^{2/3}$ points, and nested dissection gives $O(n^{4/3})$ nonzeros and $O(n^{2})$ flops (@exr:spm-prove-nd-grid).

::: check chk:spm-nested-dissection
1. Why are the blocks $L_{11}$ and $L_{22}$ of @eq:spm-separator-blocks the Cholesky factors of $A_{11}$ and $A_{22}$?
2. In the $3 \times 3$ grid, which separator does @alg:spm-nested-dissection choose first, and which next?
3. A supernode has 20 columns and 30 rows below its diagonal block. How many numbers does it store?
:::
