---
title: Orderings that reduce the band
---

The band order of the grid fills almost the whole band (@prop:spm-band-grid). A band is a crude container: a row with a nonzero far from the diagonal sets the width for all rows. A finer container lets each row start where its own first nonzero is.

::: definition def:spm-envelope (Envelope)
Let $A$ be symmetric with a nonzero diagonal. For each row $i$, let $f_i = \min \{ j : a_{ij} \ne 0 \}$ be the column of its first nonzero, so $f_i \le i$. The **envelope of a matrix** $A$ is the set

$$\operatorname{Env}(A) = \{ (i, j) : f_i \le j < i \}.$$

Its size is $\lvert \operatorname{Env}(A) \rvert = \sum_i (i - f_i)$, and the half-bandwidth is $\beta = \max_i (i - f_i)$.
:::

The envelope is also called the profile of the matrix. It holds the entries of each row from the first nonzero up to the diagonal, zeros included. Since $i - f_i \le \beta$ for every row, $\lvert \operatorname{Env}(A) \rvert \le n \beta$, and the envelope can be much smaller than the band. An envelope solver stores each row of $L$ from $f_i$ to $i$, as one piece of an array with a pointer for each row. This needs no index for each entry, and the inner loops run over contiguous pieces.

::: theorem thm:spm-envelope-fill (Fill stays in the envelope)
Let $A$ be symmetric positive definite with $A = LL^{\mathsf T}$. If $l_{ij} \ne 0$ with $j < i$, then $(i, j) \in \operatorname{Env}(A)$. Moreover $l_{i f_i} \ne 0$, so row $i$ of $L$ has its first nonzero in the same column $f_i$ as row $i$ of $A$.
:::

::: proof
Let $l_{ij} \ne 0$ with $j < i$. By @thm:spm-fill-path, $G(A)$ has a path $i, v_1, \dots, v_t = j$ with $v_s < j$ for $s < t$. Then $v_1 \le j$, and $a_{i v_1} \ne 0$ since $\{i, v_1\}$ is an edge. So $f_i \le v_1 \le j$, and $(i, j)$ is in the envelope. For the second part, $a_{i f_i} \ne 0$, and every nonzero of $A$ is a nonzero of $L$.
:::

So the envelope is a safe container for $L$: an envelope solver needs no symbolic phase beyond the numbers $f_i$. The price is that it also stores the zeros of the envelope that do not fill. An order is good for an envelope solver when its envelope is small.

## Cuthill-McKee and its reverse

A small envelope needs each vertex to be close in number to its neighbours. Breadth-first search gives such a numbering. Choose a start vertex $s$ and give it the first number. Then number its neighbours, then the unnumbered neighbours of these, and so on. The vertices fall into levels: level 0 is $\{s\}$, and level $t + 1$ holds the unnumbered neighbours of level $t$. An edge joins two vertices of the same level or of two neighbouring levels, since a neighbour of a vertex of level $t$ is numbered at the latest in level $t + 1$. So when the levels are numbered one after the other, a vertex and its neighbours are never more than two levels apart. If no level has more than $w$ vertices, the half-bandwidth is less than $2w$.

E. Cuthill and J. McKee proposed this order in 1969 [@cuthill1969]. Within each level they took the neighbours of each vertex in the order of increasing degree, and they started at a vertex of low degree, which tends to lie at the edge of the graph and gives many thin levels. A. George observed that the reverse of the order, which numbers the last vertex first, often gives a much smaller envelope and never a larger one [@georgeliu1981, Chapter 4]. The **reverse Cuthill-McKee ordering** is this reverse order. The bandwidth is the same, because reversing the numbers maps $\lvert i - j \rvert$ to itself.

::: algorithm alg:spm-rcm (Reverse Cuthill-McKee ordering)
1. while some vertex is not numbered
2. | $s \leftarrow$ an unnumbered vertex of least degree; number it next
3. | for each numbered vertex $v$ of this component, in the order of the numbers
4. | | number the unnumbered neighbours of $v$ next, in the order of increasing degree
5. reverse the order of all the numbers
:::

```go file=examples/C3/sparse/sparse.go region=rcm
@@rcm@@
```

The program breaks the ties between equal degrees by the lowest number, so the order is fully determined. Each vertex enters the order once, and each edge is looked at twice, so the cost is $O(n + \operatorname{nnz}(A))$ plus the sorting of the neighbours. Better start vertices come from a search for a pseudo-peripheral vertex, a vertex far from the others, which repeats the breadth-first search from the last vertex found [@georgeliu1981, Chapter 4].

::: figure fig:spm-rcm {fig=c3-spm-rcm width=0.95}
The 5-point matrix of the $10 \times 10$ grid with its unknowns in a random order, and the same matrix after the reverse Cuthill-McKee ordering, each with the structure of its Cholesky factor. In the random order the half-bandwidth is 94 and $L$ has 1,275 nonzeros. After the ordering the half-bandwidth is 10, the envelope has 705 entries, and $L$ has $805 = 705 + 100$ nonzeros: the factor fills its envelope exactly.
:::

Example: @fig:spm-rcm starts from the grid in a random order. The pattern of $A$ is spread over the whole square, and so is the fill. Reverse Cuthill-McKee starts at a corner, which has degree 2. The levels of the breadth-first search are the diagonals $r + c = \text{const}$ of the grid, with $1, 2, \dots, 10, 9, \dots, 1$ points, and the matrix becomes a band with a narrow start and a narrow end. The factor has fewer nonzeros than the natural order gives, 805 against 1,009.

On the $30 \times 30$ grid the natural order and reverse Cuthill-McKee both have the half-bandwidth 30. But the envelope of reverse Cuthill-McKee has 18,415 entries against 26,129, and $L$ has 19,315 nonzeros against 27,029. In both orders $L$ fills its envelope exactly. On the $100 \times 100$ grid the ratio is the same, 681,550 against 1,000,099. Reverse Cuthill-McKee improves the constant in front of $k^{3}$, but not the power of $k$. A breadth-first search of the grid has levels of about $k$ points, and the envelope of an order built from levels has about $k$ entries in each of the $k^{2}$ rows.

::: pitfall pit:spm-band-measure
The bandwidth is a poor measure of the fill. In @fig:spm-rcm the half-bandwidth of reverse Cuthill-McKee is 10, the same as that of the natural order, but its factor has 805 nonzeros against 1,009. The envelope is the right measure for envelope solvers, and the count of $L$ for general sparse solvers. A program that compares orders should count $\operatorname{nnz}(L)$ with @alg:spm-symbolic, which is cheap.
:::

::: check chk:spm-rcm
1. What are $f_i$ and the envelope of a tridiagonal matrix of order $n$?
2. Find the size of the envelope of the arrow matrix of order $n$ with the dense row and column first, and with the dense row and column last.
3. Why can reversing an order not change its bandwidth?
:::
