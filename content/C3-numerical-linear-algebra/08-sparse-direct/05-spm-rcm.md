---
title: Orderings that reduce the band
---

The band order of the grid fills almost the whole band (@prop:spm-band-grid). A band is a crude container, since one row with a far nonzero sets the width for all rows. A finer container lets each row start at its own first nonzero.

::: definition def:spm-envelope (Envelope)
Let $A$ be symmetric with a nonzero diagonal. For each row $i$, let $f_i = \min \{ j : a_{ij} \ne 0 \}$, so $f_i \le i$. The **envelope of a matrix** $A$ is the set

$$\operatorname{Env}(A) = \{ (i, j) : f_i \le j < i \}.$$

Its size is $\lvert \operatorname{Env}(A) \rvert = \sum_i (i - f_i)$, and the half-bandwidth is $\beta = \max_i (i - f_i)$.
:::

::: lean def:spm-envelope
:::

The envelope is also called the profile. Since $i - f_i \le \beta$, $\lvert \operatorname{Env}(A) \rvert \le n \beta$, and the envelope can be much smaller than the band. An envelope solver stores each row of $L$ from $f_i$ to $i$ as one contiguous piece, with no index for each entry.

::: theorem thm:spm-envelope-fill (Fill stays in the envelope)
Let $A$ be symmetric positive definite with $A = LL^{\mathsf T}$. If $l_{ij} \ne 0$ with $j < i$, then $(i, j) \in \operatorname{Env}(A)$. Moreover $l_{i f_i} \ne 0$, so row $i$ of $L$ starts in the same column $f_i$ as row $i$ of $A$.
:::

::: proof
Let $l_{ij} \ne 0$ with $j < i$. By @thm:spm-fill-path, $G(A)$ has a path $i, v_1, \dots, v_t = j$ with $v_s < j$ for $s < t$. Then $a_{i v_1} \ne 0$ and $v_1 \le j$, so $f_i \le j$. For the second part, $a_{i f_i} \ne 0$, and every nonzero of $A$ is a nonzero of $L$.
:::

::: lean thm:spm-envelope-fill
:::

So an envelope solver needs no symbolic phase beyond the numbers $f_i$. But it also stores the zeros of the envelope that do not fill.

## Cuthill-McKee and its reverse

A small envelope needs each vertex to be close in number to its neighbours. Breadth-first search gives such a numbering. Number a start vertex $s$ first, then its neighbours, then their unnumbered neighbours, and so on. The vertices fall into levels, and an edge joins two vertices of the same level or of two neighbouring levels. So if no level has more than $w$ vertices, the half-bandwidth is less than $2w$.

E. Cuthill and J. McKee proposed this order in 1969 [@cuthill1969]. They started at a vertex of low degree, at the edge of the graph. In each level they took the neighbours of each vertex in the order of increasing degree. A. George observed that the reverse order often gives a much smaller envelope [@georgeliu1981, Chapter 4]. The **reverse Cuthill-McKee ordering** is this reverse order. It has the same bandwidth, because the reversal keeps each $\lvert i - j \rvert$.

::: algorithm alg:spm-rcm (Reverse Cuthill-McKee ordering)
1. while some vertex is not numbered
2. | $s \leftarrow$ an unnumbered vertex of least degree; number it next
3. | for each numbered vertex $v$ of this component, in the order of the numbers
4. | | number the unnumbered neighbours of $v$ next, in the order of increasing degree
5. reverse the order of all the numbers
:::

The program `RCM` of the package breaks ties by the lowest number. It costs $O(n + \operatorname{nnz}(A))$ plus the sorting of the neighbours. Better start vertices come from a search for a pseudo-peripheral vertex, which repeats the search from the last vertex found [@georgeliu1981, Chapter 4].

Example: @fig:spm-rcm starts from the $10 \times 10$ grid in a random order, where the fill spreads over the whole square. Reverse Cuthill-McKee starts at a corner, of degree 2. The levels are the diagonals of the grid, with $1, 2, \dots, 10, 9, \dots, 1$ points.

::: figure fig:spm-rcm {fig=c3-spm-rcm width=0.95}
The 5-point matrix of the $10 \times 10$ grid with its unknowns in a random order, and the same matrix after the reverse Cuthill-McKee ordering, each with the structure of its Cholesky factor. In the random order the half-bandwidth is 94 and $L$ has 1,275 nonzeros. After the ordering the half-bandwidth is 10, the envelope has 705 entries, and $L$ has $805 = 705 + 100$ nonzeros: the factor fills its envelope exactly.
:::

On the $30 \times 30$ grid the natural order and reverse Cuthill-McKee both have the half-bandwidth 30. But the envelope has 18,415 entries against 26,129, and $L$ has 19,315 nonzeros against 27,029. On the $100 \times 100$ grid the counts are 681,550 against 1,000,099. So reverse Cuthill-McKee improves the constant in front of $k^{3}$, but not the power of $k$. The levels of the grid have about $k$ points, so each of the $k^{2}$ rows has about $k$ entries in the envelope.

::: pitfall pit:spm-band-measure
The bandwidth is a poor measure of the fill. In @fig:spm-rcm the half-bandwidth of reverse Cuthill-McKee is 10, the same as that of the natural order, but its factor has 805 nonzeros against 1,009. To compare orders, count $\operatorname{nnz}(L)$ with @alg:spm-symbolic, which is cheap.
:::

::: check chk:spm-rcm
1. What are $f_i$ and the envelope of a tridiagonal matrix of order $n$?
2. Find the size of the envelope of the arrow matrix of order $n$ with the dense row and column first, and with the dense row and column last.
3. Why can reversing an order not change its bandwidth?
:::
