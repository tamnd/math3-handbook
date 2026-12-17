---
title: Summary
---

- The compressed sparse row format (@def:spm-csr) stores $\operatorname{nnz}(A)$ values, $\operatorname{nnz}(A)$ indices and $n + 1$ pointers. The product $Ax$ costs $2 \operatorname{nnz}(A)$ flops (@prop:spm-csr-matvec).
- Eliminating a vertex of $G(A)$ (@def:spm-matrix-graph) joins its neighbours. By the fill path theorem (@thm:spm-fill-path), $l_{ij} \ne 0$ exactly when a path from $i$ to $j$ has all its inner vertices below $j$. A column with $c_j$ nonzeros costs $c_j^{2}$ flops.
- The rows of $L$ are subtrees of the elimination tree (@def:spm-elimination-tree, @thm:spm-etree-rows). The symbolic factorization costs $O(\operatorname{nnz}(A) + \operatorname{nnz}(L))$ (@prop:spm-symbolic), and the tree is a schedule for parallel work.
- In the natural order of the grid, $\operatorname{nnz}(L) = k^{3} + k - 1$ (@prop:spm-band-grid). The factor stays in the envelope (@thm:spm-envelope-fill), and reverse Cuthill-McKee makes the envelope small.
- Minimum degree has no proven bound, but it gives the fewest nonzeros on our grids (@prop:spm-arrow).
- Nested dissection (@def:spm-nested-dissection) gives $O(k^{2} \log k)$ nonzeros and $O(k^{3})$ flops on the grid (@thm:spm-nested-dissection-grid), and no order does better than $c k^{3}$ flops (@thm:spm-hmr-lower). Planar separators extend this to all planar graphs (@prop:spm-planar-separator).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{nnz}(A)$ | the number of nonzero entries of a matrix | @sec:spm-storage |
| $G(A)$ | the graph of a matrix with a symmetric pattern | @sec:spm-graph |
| $\operatorname{parent}(j)$ | the parent of column $j$ in the elimination tree | @sec:spm-etree |
| $\operatorname{Env}(A)$ | the envelope of a symmetric matrix | @sec:spm-rcm |
