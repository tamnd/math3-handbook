---
title: Sparse matrices and fill-in
---

The heat equation on a square, discretized on a grid of $1{,}000 \times 1{,}000$ points, gives a linear system with $n = 10^{6}$ unknowns. Each equation links a point to its four neighbours, so the matrix has about $5 \cdot 10^{6}$ nonzero entries out of $10^{12}$. Stored as a dense array it would take 8 terabytes, and dense LU would take about $7 \cdot 10^{17}$ flops. Stored by its nonzero entries it takes less than 100 megabytes. The question of this section is how much of this advantage survives elimination.

## Storing a sparse matrix

A **sparse matrix** is a matrix with so many zero entries that it pays to store and use only the nonzero ones. There is no fixed threshold; in practice the number of nonzeros is $O(n)$, a few per row. The most common format is compressed sparse rows (CSR). It uses three arrays. `Val` holds the nonzero values row by row, and `Col` holds the column of each value. `RowPtr[i]` is the place in `Val` where row $i$ starts, and `RowPtr[n]` is the number of nonzeros. The Go type `CSR` stores a matrix in this form, and the product with a vector visits each nonzero entry once:

```go file=examples/C1/linsys/linsys.go region=csr
y := make([]float64, m.N)
for i := 0; i < m.N; i++ {
    s := 0.0
    for k := m.RowPtr[i]; k < m.RowPtr[i+1]; k++ {
        s += m.Val[k] * x[m.Col[k]]
    }
    y[i] = s
}
return y
```

Example: the matrix $\begin{pmatrix} 4 & 0 & -1 \\ 0 & 3 & 0 \\ -1 & 2 & 5 \end{pmatrix}$ has `Val` $= (4, -1, 3, -1, 2, 5)$, `Col` $= (0, 2, 1, 0, 1, 2)$ and `RowPtr` $= (0, 2, 3, 6)$, counting from 0 as Go does. The product costs $2 \cdot 6$ flops instead of $2 \cdot 9$.

The product $Ax$ costs $2 \operatorname{nnz}(A)$ flops, where $\operatorname{nnz}(A)$ is the number of nonzero entries. This is all that the iterative methods of Chapter 8 need from $A$. Direct methods need more, because elimination creates new nonzeros.

## Fill-in

::: definition def:dls-fill-in (Fill-in)
Let $A = LU$ be computed by elimination. An entry $(i, j)$ with $a_{ij} = 0$ and $l_{ij} \ne 0$ or $u_{ij} \ne 0$ is a **fill-in** entry. The fill-in of the factorization is the set of these entries.
:::

::: lean def:dls-fill-in
:::

The fill-in depends strongly on the order of the unknowns. @fig:dls-arrow shows the extreme case.

::: figure fig:dls-arrow {fig=c1-dls-arrow width=0.8}
The arrow matrix of order 8, with nonzeros on the diagonal and in one full row and column, in two orders. In (a) the dense row and column come first: the first step of elimination makes every entry of the remaining block nonzero, and $L + U$ has 42 fill entries (accent), all the zeros of the matrix. In (b) the same unknowns are numbered in the opposite order: the dense row and column come last, and there is no fill at all.
:::

Example: in @fig:dls-arrow (a), step 1 subtracts multiples of the full first row from every other row, so all the zeros are lost at once. In (b) each of the first seven steps has a single nonzero below the pivot, in the last row. The step subtracts a multiple of a row with two nonzeros, which changes only the last entry of the last row.

Non-example: a band matrix without pivoting has fill only inside its band (@prop:dls-band-lu), and a tridiagonal matrix has no fill at all.

## The graph of elimination

For a matrix with a symmetric pattern of nonzeros, such as a positive definite matrix, the fill is best seen on a graph. The graph $G(A)$ has the vertices $1, \dots, n$ and an edge $\{i, j\}$ whenever $i \ne j$ and $a_{ij} \ne 0$.

::: proposition prop:dls-graph-elimination (Elimination on the graph) {lean="none: the statement uses the assumption that no numbers cancel exactly, which is not a property of the matrix alone"}
Let $A$ have a symmetric pattern, and eliminate the unknown $k$ first. Unless numbers cancel exactly, the graph of the remaining block is obtained from $G(A)$ by deleting the vertex $k$ and joining every two neighbours of $k$ by an edge. The new edges are the fill-in of the step.
:::

::: proof
The new entries are $a'_{ij} = a_{ij} - a_{ik} a_{kj} / a_{kk}$ for $i, j \ne k$. If $a_{ij} \ne 0$, the entry stays nonzero unless the two terms cancel exactly. If $a_{ij} = 0$, it becomes nonzero exactly when $a_{ik} \ne 0$ and $a_{kj} \ne 0$, that is, when $i$ and $j$ are both neighbours of $k$.
:::

@fig:dls-graph-elimination shows one step. Each step turns the neighbours of the eliminated vertex into a clique, a set of vertices joined pairwise. So a vertex with few neighbours makes little fill. The [minimum degree]{.idx} order eliminates at each step a vertex with the fewest neighbours in the current graph. It is a greedy rule, it does not give the least fill in general, and finding the order with the least fill is a hard combinatorial problem. But it works well in practice, and refined versions of it are the default in sparse direct solvers [@golubvanloan2013, Section 11.1].

::: figure fig:dls-graph-elimination {fig=c1-dls-graph-elimination width=0.8}
(a) The graph of a symmetric matrix of order 6, a hexagon with the extra edge $\{1, 4\}$. (b) After the elimination of vertex 1 (hollow), its neighbours 2, 4 and 6 are joined to each other. The three accent edges $\{2, 4\}$, $\{2, 6\}$ and $\{4, 6\}$ are the fill-in of the step.
:::

Example: in @fig:dls-arrow (a) the first vertex has 7 neighbours, the others have 1. Minimum degree eliminates the others first, which is the order (b).

@fig:dls-laplacian-fill compares the natural order of a grid with the minimum degree order. In the natural order, numbered row by row, the matrix is a band matrix with $p = q = m$ for an $m \times m$ grid, and the band fills completely: the factor has about $n m = n^{3/2}$ entries. The minimum degree order gives about 40 percent fewer entries already for $m = 12$, and the gain grows with $m$.

::: figure fig:dls-laplacian-fill {fig=c1-dls-laplacian-fill width=0.9}
The nonzero pattern of the Cholesky factor $L$ of the five-point Laplacian on a $12 \times 12$ grid, $n = 144$, which has 408 nonzeros in its lower triangle. Black dots are entries of $A$, accent dots are fill-in. (a) In the natural order the band of width 12 fills completely: 1,739 entries. (b) In the minimum degree order: 1,026 entries, most of them in the last rows.
:::

::: pitfall pit:dls-sparse-inverse
The inverse of a sparse matrix is in general dense: for the five-point Laplacian, whose graph is connected, every entry of $A^{-1}$ is nonzero. Computing $A^{-1}$ of a sparse matrix destroys all the savings. Keep the sparse factors and solve.
:::

::: check chk:dls-sparse
1. Write the CSR arrays of the $3 \times 3$ identity matrix.
2. Eliminate vertex 2 first in the graph of @fig:dls-graph-elimination (a). Which fill edges appear?
3. Why does the minimum degree order eliminate the leaves of a tree first, and how much fill does it make on a tree?
:::
