---
title: Sparse matrices and direct methods
---

Put a grid of $100 \times 100$ points on a square and write the 5-point discrete Laplacian on it. The matrix has $n = 10{,}000$ rows, but only 49,600 of its $10^{8}$ entries are not zero. Stored as a dense array it takes 800 megabytes. Stored by its nonzero entries it takes less than one megabyte. Factor it by Cholesky with the unknowns in the natural order, and the factor has 1,000,099 nonzero entries, twenty times as many as the matrix. Number the same unknowns in another order, and the factor has 221,032. @fig:spm-opening shows the same effect on a grid of $10 \times 10$ points.

::: figure fig:spm-opening {fig=c3-spm-opening width=0.9}
The 5-point matrix of the $10 \times 10$ grid in the natural order, $n = 100$. (a) The matrix has 460 nonzero entries, a dot for each. (b) The lower triangle of its Cholesky factor $L$ has 1,009 nonzero entries: the 280 entries of the lower triangle of $A$ (black) and 729 new entries (accent), which fill the band between the outer diagonals.
:::

This chapter is about direct methods that keep the zeros of a matrix. C1 stored a sparse matrix, defined fill-in and showed that the elimination of one unknown joins its neighbours in the graph of the matrix. Here we make this into a theory and into programs. The fill path theorem says which entries of the factor are nonzero before any number is computed. The elimination tree organizes the factor: it gives the pattern of each row, the count of each column and the order of the parallel work. Then we compare four orders of the unknowns. The band order and the reverse Cuthill-McKee order keep the nonzeros near the diagonal. Minimum degree is a greedy rule. Nested dissection divides the graph by small separators, and on the grid it gives the least work that any order can give, up to a constant factor.

We restrict the theory to symmetric positive definite matrices, for which Cholesky needs no pivoting, so the order can be chosen before the factorization starts. The last section says what changes for unsymmetric matrices. The programs are in `examples/C3/sparse/`, and each figure is drawn by a program in `figs/C3/` that checks its numbers against the elimination on the graph and against a dense factorization.

## Goals

After this chapter you can:

- store a sparse matrix in coordinate, compressed sparse row and compressed sparse column form, and multiply it by a vector;
- draw the graph of a symmetric sparse matrix, and find the nonzeros of its Cholesky factor by the fill path theorem;
- build the elimination tree, read the structure of each row and column of the factor from it, and use it for symbolic factorization and for parallel work;
- order a matrix by reverse Cuthill-McKee, by minimum degree and by nested dissection, and compare the fill and the work;
- prove that nested dissection factors the $k \times k$ grid with $O(k^{2} \log k)$ nonzeros and $O(k^{3})$ flops, against $k^{3}$ and $k^{4}$ for the band order;
- say what supernodes, the multifrontal method and threshold pivoting add in a real sparse solver.

## Prerequisites

From C1 you need the [[sparse-matrix|sparse matrix]] and its storage (@sec:dls-sparse), [[fill-in|fill-in]] (@def:dls-fill-in), elimination on the graph (@prop:dls-graph-elimination), [[band-matrix|band matrices]] (@def:dls-band) and their factors (@prop:dls-band-lu), the [[cholesky-factorization|Cholesky factorization]] with its stability (@thm:dls-cholesky-stable), and the [[discrete-laplacian|discrete Laplacian]] of the model problem (@def:itm-discrete-laplacian). From A1 you need the [[adjacency-matrix|adjacency matrix]] of a graph (@def:adjacency-matrix) and the [[graph-laplacian|graph Laplacian]] (@def:graph-laplacian). Chapter 3 treats LU and Cholesky for dense matrices; here we need only the facts of C1. You need no graph theory beyond the words vertex, edge, path and tree, which we explain where we use them; @sec:spm-link-d1 gives the links to D1.
