---
title: Nested dissection
---

Nested dissection cuts the graph into two pieces by a small set of vertices, numbers this set last, and does the same to each piece. On the grid its work is the best possible.

## Separators

::: definition def:spm-separator (Vertex separator)
Let $G$ be a graph with the vertex set $V$. A **vertex separator** of $G$ is a set $S \subseteq V$ such that $V \setminus S$ is the union of two disjoint sets $V_1$ and $V_2$ with no edge between $V_1$ and $V_2$.
:::

::: lean def:spm-separator
:::

The middle column of the $k \times k$ grid is a separator of $k$ vertices with two parts of almost $k^{2}/2$ vertices.

Number $V_1$ first, then $V_2$, then $S$. The matrix and its factor then have the block forms

$$A = \begin{pmatrix} A_{11} & 0 & A_{13} \\ 0 & A_{22} & A_{23} \\ A_{31} & A_{32} & A_{33} \end{pmatrix}, \qquad L = \begin{pmatrix} L_{11} & 0 & 0 \\ 0 & L_{22} & 0 \\ L_{31} & L_{32} & L_{33} \end{pmatrix}.$$ {#eq:spm-separator-blocks}

For $i \in V_2$ and $j \in V_1$, every path from $i$ to $j$ passes through $S$, so $l_{ij} = 0$. The blocks $L_{11}$ and $L_{22}$ are the factors of $A_{11}$ and $A_{22}$, and they can be computed at the same time. Only $L_{33}$ is dense, and it is small when $S$ is small.

::: definition def:spm-nested-dissection (Nested dissection)
**Nested dissection** orders a graph as follows. Find a separator $S$ with the parts $V_1$ and $V_2$. Order $V_1$ and then $V_2$ by nested dissection, and give the vertices of $S$ the last numbers. A graph with no edge is ordered in any way.
:::

::: lean def:spm-nested-dissection
:::

A. George introduced the method in 1973 [@george1973]. Our rule cuts a rectangle of the grid by its middle column when it is at least as wide as it is high, and by its middle row otherwise.

::: algorithm alg:spm-nested-dissection (Nested dissection of a grid)
1. procedure ND(rectangle $R$)
2. | if $R$ is empty, return
3. | if $R$ is at least as wide as it is high, $S \leftarrow$ the middle column of $R$; else $S \leftarrow$ the middle row
4. | ND(the part of $R$ before $S$), ND(the part of $R$ after $S$)
5. | number the vertices of $S$ next
6. ND(the whole $k \times k$ grid)
:::

@fig:spm-nd-grid shows the first three levels on the $15 \times 15$ grid.

::: figure fig:spm-nd-grid {fig=c3-spm-nd-grid width=0.8}
The separators of nested dissection on the $15 \times 15$ grid at the first three levels. Level 1 is the middle column of 15 points, numbered last. Level 2 is the middle rows of the two halves, of 7 points each. Level 3 is the middle columns of the four squares of side 7, again of 7 points each. These $15 + 14 + 28 = 57$ points leave 8 rectangles of 7 rows and 3 columns, with no edge between two of them; the next levels cut them further.
:::

Let $k = 2^{p} - 1$. The rule cuts a square of side $m$ into two rectangles of $m$ rows and $w = (m - 1)/2$ columns, and these into squares of side $w$. So at the level $\ell = 0, \dots, p - 1$ there are $4^{\ell}$ squares of side $2^{p-\ell} - 1$.

## The count for the grid

::: lemma lem:spm-nd-boundary (Fill of a separator) {lean="none: the rectangles of the recursion and their boundary sets are defined by the run of the algorithm on the grid, which Mathlib does not model"}
Let $R$ be a rectangle of the recursion, with its separator $S$. Let $B(R)$ be the set of grid points outside $R$ that have a neighbour in $R$. If $j \in S$ and $l_{ij} \ne 0$ with $i > j$, then $i \in S \cup B(R)$.
:::

::: proof
The vertices of $R$ get consecutive numbers, with those of $S$ last. Every point of $B(R)$ lies in the separator of a larger rectangle, so it comes after all points of $R$. Take a fill path from $j$ to $i$. If it leaves $R$, its first vertex outside $R$ is in $B(R)$ and larger than $j$, so it is $i$. Otherwise $i \in R$ and $i > j$, so $i \in S$.
:::

::: theorem thm:spm-nested-dissection-grid (Nested dissection of the grid) {lean="none: the bounds come from recurrences over the rectangles of the recursion, built on lem:spm-nd-boundary, which is also not stated"}
Let $k = 2^{p} - 1$, and let $A$ be the 5-point matrix of the $k \times k$ grid in the order of @alg:spm-nested-dissection. Then

$$\operatorname{nnz}(L) < 8 (k + 1)^{2} \log_2 (k + 1) \quad \text{and} \quad W < 75 (k + 1)^{3}.$$
:::

::: proof
Each vertex is in one separator of the recursion. By @lem:spm-nd-boundary, the column of the $t$-th vertex of a separator of $s$ vertices has $c_j \le s - t + 1 + \lvert B(R) \rvert$.

Take a square $R$ of side $m \ge 3$, and let $w = (m - 1)/2$. Its separator has $m$ points, and $\lvert B(R) \rvert \le 4m$. These columns give

$$\sum_{t=1}^{m} (m - t + 1 + 4m) = \frac{m(m + 1)}{2} + 4m^{2}.$$

Each of the two rectangles has a separator of $w$ points and a border of at most $2m + 2w$ points, which give at most $\frac{w(w + 1)}{2} + w(2m + 2w)$. With $w = (m - 1)/2$, the three separators of the square give at most

$$\frac{m(m + 1)}{2} + 4m^{2} + \frac{13m^{2} - 16m + 3}{4} = 7.75\, m^{2} - 3.5\, m + 0.75 < 7.75\, m^{2}.$$

A square of side 1 is one vertex with at most 4 border points, which gives $c_j \le 5 < 7.75$. At the level $\ell$ there are $4^{\ell}$ squares of side $m_\ell = 2^{p-\ell} - 1 < 2^{p-\ell}$. So

$$\operatorname{nnz}(L) < \sum_{\ell=0}^{p-1} 4^{\ell} \cdot 7.75 \cdot 4^{p-\ell} = 7.75\, p\, 4^{p} = 7.75 (k + 1)^{2} \log_2 (k + 1).$$

For the work, a separator of $s$ points with the border $b$ gives $\sum_{t=1}^{s} (s - t + 1 + b)^{2} \le s(s + b)^{2}$. For the column of the square this is at most $m(5m)^{2} = 25 m^{3}$. For each rectangle, $s = w < m/2$ and $s + b \le 3w + 2m < 3.5 m$, which gives less than $\frac{m}{2} (3.5 m)^{2} = 6.125 m^{3}$. So a square gives less than $37.25\, m^{3}$, and a square of side 1 gives $25$. Then

$$W < \sum_{\ell=0}^{p-1} 4^{\ell} \cdot 37.25 \cdot 8^{p-\ell} = 37.25 \cdot 8^{p} \sum_{\ell=0}^{p-1} 2^{-\ell} < 74.5 \cdot 8^{p} = 74.5 (k + 1)^{3}.$$
:::

So nested dissection gives $O(n \log n)$ nonzeros and $O(n^{3/2})$ flops, against $n^{3/2}$ and $n^{2}$ for the band order. The exact counts show that the constants of the proof are generous:

| $k$ | $\operatorname{nnz}(L)$, nested dissection | $\operatorname{nnz}(L)$, natural order | $W$, nested dissection |
| --- | --- | --- | --- |
| 3 | 26 | 29 | 82 |
| 7 | 288 | 349 | 1,926 |
| 15 | 2,272 | 3,389 | 29,358 |
| 31 | 14,792 | 29,821 | 349,790 |
| 63 | 85,416 | 250,109 | 3,577,502 |
| 127 | 455,560 | 2,048,509 | 33,262,270 |
| 255 | 2,299,784 | 16,581,629 | 291,440,158 |

For $k = 255$ the count is $4.4 (k + 1)^{2} \log_2 (k + 1)$ and the work is $17.4 (k + 1)^{3}$. The natural order has 7.2 times as many nonzeros and more than 14 times the work. @fig:spm-fill-growth draws the two counts.

::: figure fig:spm-fill-growth {fig=c3-spm-fill-growth width=0.85}
The nonzeros of $L$ for the $k \times k$ grid, $k = 3, 7, \dots, 255$, on log scales. The natural order gives exactly $k^{3} + k - 1$, a line of slope 3. Nested dissection stays below the dashed bound $8 (k + 1)^{2} \log_2 (k + 1)$, with a slope near 2. The ratio of the two counts grows from 1.1 at $k = 3$ to 7.2 at $k = 255$.
:::

For the work, no other order does better.

::: theorem thm:spm-hmr-lower (Hoffman, Martin and Rose) {lean="none: the proof is a combinatorial argument on the elimination graphs of the grid for every order, which the text only sketches"}
There is a constant $c > 0$ such that for every $k$ and every order of the $k \times k$ grid, the Cholesky factorization of the 5-point matrix costs at least $c k^{3}$ flops.
:::

We do not prove this theorem [@hoffmanmartinrose1973]. At some step of any elimination, the eliminated region has a border of the order of $k$ points. The border is a clique, so a dense block of this order must be factored (@exr:spm-hmr).

@fig:spm-orderings compares the four orders on the $30 \times 30$ grid. Minimum degree has fewer nonzeros, but no proven bound. Nested dissection gives large dense blocks and a short tree.

::: figure fig:spm-orderings {fig=c3-spm-orderings width=0.95}
The structure of $L$ for the $30 \times 30$ grid, $n = 900$, in four orders, with the number of nonzeros: natural 27,029, reverse Cuthill-McKee 19,315, minimum degree 10,351, nested dissection 13,699. The lower triangle of $A$ has 2,640 nonzeros. Each $3 \times 3$ block of $L$ that holds a nonzero is drawn as one square.
:::

## Supernodes and the multifrontal method

In the order of @fig:spm-etree (b) the columns 6 to 9 of $L$ form a full lower triangle. A **supernode** is a set of consecutive columns of $L$ whose diagonal block is full and whose rows below the block are the same. A program stores it as one dense array with one list of row indices, and uses fast dense operations on it.

The **multifrontal method** of I. S. Duff and J. K. Reid works up the tree [@duffreid1983]. For each column $j$ it forms a dense frontal matrix of order $c_j$ from column $j$ of $A$ and the update matrices of the children. One step of dense elimination gives column $j$ of $L$ and the update matrix of $j$, a Schur complement for the parent.

## Unsymmetric matrices and threshold pivoting

For a matrix that is not symmetric positive definite, LU needs pivoting. **Threshold pivoting** accepts a candidate $a_{ij}$ of the remaining matrix when

$$\lvert a_{ij} \rvert \ge \tau \max_{s} \lvert a_{sj} \rvert$$

for a parameter $0 < \tau \le 1$, often $\tau = 0.1$. Among these candidates it takes one with a small Markowitz product. Each multiplier has size at most $1/\tau$, so a step makes the entries grow by a factor of at most $1 + 1/\tau$. The structure of $L$ and $U$ now depends on the values [@davis2006, Chapter 6].

## Graphs, trees and separators in D1 {#sec:spm-link-d1 link=D1}

When $G(A)$ is [[connected-graph|connected]] (@def:connected), the elimination tree is a [[tree|tree]] in the sense of D1 (@def:tree). A fill path is a [[graph-path|path]] (@def:path) with a condition on its inner vertices. The levels of Cuthill-McKee are the levels of [[breadth-first-search|breadth-first search]] (@alg:bfs), the vertices at distance $t$ from the start (@thm:bfs-distance). Each step of elimination turns the neighbours of a vertex into a [[clique|clique]].

The grid is a [[planar-graph|planar graph]] (@def:plane-graph). R. J. Lipton and R. E. Tarjan showed that every planar graph has separators of about $\sqrt{n}$ vertices, as the grid has.

::: proposition prop:spm-planar-separator (Planar separator theorem) {lean="none: the theorem needs planar graphs and an algorithm in linear time, and Mathlib has no planar graphs"}
Every planar graph with $n$ vertices has a vertex separator $S$ with $\lvert S \rvert \le 2\sqrt{2}\sqrt{n}$ whose two parts have at most $2n/3$ vertices each. Such a separator can be found in $O(n)$ operations.
:::

We do not prove this theorem [@lipton1979]. Its proof uses a breadth-first search tree and Euler's formula (@thm:euler-formula), and @exr:spm-planar outlines it. With it, nested dissection gives $O(n \log n)$ nonzeros and $O(n^{3/2})$ flops on every planar graph. On grids of three dimensions it gives $O(n^{4/3})$ nonzeros and $O(n^{2})$ flops (@exr:spm-prove-nd-grid).

::: check chk:spm-nested-dissection
1. Why are the blocks $L_{11}$ and $L_{22}$ of @eq:spm-separator-blocks the Cholesky factors of $A_{11}$ and $A_{22}$?
2. In the $3 \times 3$ grid, which separator does @alg:spm-nested-dissection choose first, and which next?
3. A supernode has 20 columns and 30 rows below its diagonal block. How many numbers does it store?
:::
