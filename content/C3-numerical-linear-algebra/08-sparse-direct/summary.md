---
title: Summary
---

- A sparse matrix is stored by its nonzeros. The compressed sparse row format (@def:spm-csr) takes $\operatorname{nnz}(A)$ values, $\operatorname{nnz}(A)$ indices and $n + 1$ pointers, and the product $Ax$ costs $2 \operatorname{nnz}(A)$ flops (@prop:spm-csr-matvec). The 5-point matrix of the $100 \times 100$ grid needs 873,608 bytes instead of $8 \cdot 10^{8}$.
- The graph $G(A)$ (@def:spm-matrix-graph) turns elimination into a game on a graph: eliminating a vertex joins its neighbours. The fill path theorem (@thm:spm-fill-path) says $l_{ij} \ne 0$ exactly when a path from $i$ to $j$ has all its inner vertices below $j$. Column $j$ of $L$ with $c_j$ nonzeros costs $c_j^{2}$ flops.
- The elimination tree (@def:spm-elimination-tree) links each column to the first nonzero below its diagonal. The rows of $L$ are subtrees (@thm:spm-etree-rows), and the columns are unions over the children (@prop:spm-symbolic). So the structure of $L$ costs $O(\operatorname{nnz}(A) + \operatorname{nnz}(L))$ before any arithmetic, and the tree is a schedule for parallel work.
- In the natural order the grid has the band $k$ and $\operatorname{nnz}(L) = k^{3} + k - 1$ (@prop:spm-band-grid). The factor stays in the envelope (@def:spm-envelope, @thm:spm-envelope-fill), and reverse Cuthill-McKee makes the envelope small by breadth-first search.
- Minimum degree eliminates a vertex of least degree at each step. It has no proven bound, but it gives the fewest nonzeros on the grids of this chapter, and an arrow matrix gets no fill (@prop:spm-arrow).
- Nested dissection (@def:spm-nested-dissection) numbers a separator (@def:spm-separator) last and recurses. On the $k \times k$ grid it gives $\operatorname{nnz}(L) < 8(k + 1)^{2} \log_2 (k + 1)$ and $W < 75 (k + 1)^{3}$ (@thm:spm-nested-dissection-grid), and no order has less than $c k^{3}$ work (@thm:spm-hmr-lower). Planar separators carry this to every planar graph (@prop:spm-planar-separator).
- Fast programs store supernodes as dense blocks, organize the work by the tree in the multifrontal method, and use threshold pivoting for unsymmetric matrices.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{nnz}(A)$ | the number of nonzero entries of a matrix | @sec:spm-storage |
| $G(A)$ | the graph of a matrix with a symmetric pattern | @sec:spm-graph |
| $\operatorname{parent}(j)$ | the parent of column $j$ in the elimination tree | @sec:spm-etree |
| $\operatorname{Env}(A)$ | the envelope of a symmetric matrix | @sec:spm-rcm |
