---
title: Sparse matrices and direct methods
---

The 5-point discrete Laplacian on a grid of $100 \times 100$ points has $n = 10{,}000$ rows, but only 49,600 of its $10^{8}$ entries are not zero. As a dense array it takes 800 megabytes, and stored by its nonzeros less than one megabyte. Its Cholesky factor in the natural order has 1,000,099 nonzeros; in another order of the same unknowns it has 221,032. @fig:spm-opening shows the effect on a $10 \times 10$ grid.

::: figure fig:spm-opening {fig=c3-spm-opening width=0.9}
The 5-point matrix of the $10 \times 10$ grid in the natural order, $n = 100$. (a) The matrix has 460 nonzero entries, a dot for each. (b) The lower triangle of its Cholesky factor $L$ has 1,009 nonzero entries. These are the 280 entries of the lower triangle of $A$ (black) and 729 new entries (accent), which fill the band.
:::

C1 defined fill-in and showed that eliminating one unknown joins its neighbours in the graph of the matrix. Here we make this into a theory and into programs. The fill path theorem gives the nonzeros of the factor before any number is computed. The elimination tree gives the pattern of each row, the count of each column and the order of parallel work. Then we compare four orders: the band order, reverse Cuthill-McKee, minimum degree and nested dissection. On the grid, nested dissection gives the least work that any order can give, up to a constant factor.

The theory is for symmetric positive definite matrices, where Cholesky needs no pivoting and the order can be chosen first. The programs are in `examples/C3/sparse/`.

## Goals

After this chapter you can:

- store a sparse matrix in coordinate, compressed sparse row and compressed sparse column form, and multiply it by a vector;
- find the nonzeros of a Cholesky factor from the graph of the matrix;
- build the elimination tree and use it for symbolic factorization and parallel work;
- order a matrix by reverse Cuthill-McKee, minimum degree and nested dissection, and compare the fill and the work;
- prove that nested dissection factors the $k \times k$ grid with $O(k^{2} \log k)$ nonzeros and $O(k^{3})$ flops;
- say what supernodes, the multifrontal method and threshold pivoting add in a sparse solver.

## Prerequisites

From C1: the [[sparse-matrix|sparse matrix]] (@sec:dls-sparse), [[fill-in|fill-in]] (@def:dls-fill-in), elimination on the graph (@prop:dls-graph-elimination), [[band-matrix|band matrices]] (@def:dls-band, @prop:dls-band-lu), the [[cholesky-factorization|Cholesky factorization]] and the [[discrete-laplacian|discrete Laplacian]] (@def:itm-discrete-laplacian). From A1: the [[adjacency-matrix|adjacency matrix]] (@def:adjacency-matrix) and the [[graph-laplacian|graph Laplacian]] (@def:graph-laplacian). We explain the words vertex, edge, path and tree where we use them, and the last section links them to D1.
