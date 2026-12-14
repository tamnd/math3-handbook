---
title: Summary
---

- Every real $m \times n$ matrix maps the unit sphere onto an ellipsoid, perhaps flattened. The lengths of its semi-axes are the singular values $\sigma_1 \ge \sigma_2 \ge \dots$, the square roots of the eigenvalues of $A^{\mathsf T}A$ (@prop:ellipse).
- The singular value decomposition $A = U\Sigma V^{\mathsf T}$ exists for every matrix, with orthogonal $U$ and $V$ (@thm:svd). The columns of $V$ are eigenvectors of $A^{\mathsf T}A$, and $\mathbf{u}_i = A\mathbf{v}_i/\sigma_i$. Each map is a rotation or reflection, a stretch along the axes, and another rotation or reflection.
- The rank is the number of positive singular values, and the columns of $U$ and $V$ are orthonormal bases of the four subspaces, paired by $A\mathbf{v}_i = \sigma_i\mathbf{u}_i$ (@thm:svd-rank).
- $A$ is a sum of $r$ pieces of rank one, $\sigma_1\mathbf{u}_1\mathbf{v}_1^{\mathsf T} + \dots + \sigma_r\mathbf{u}_r\mathbf{v}_r^{\mathsf T}$. Keeping the first $k$ pieces gives the best approximation of rank $k$ in the spectral and the Frobenius norm (@thm:eckart-young).
- The spectral norm is $\sigma_1$, the Frobenius norm is $\sqrt{\sigma_1^2 + \dots + \sigma_p^2}$, and $|\det A| = \sigma_1\cdots\sigma_n$ for square $A$ (@thm:norm-sigma).
- The condition number $\kappa(A) = \sigma_1/\sigma_n$ bounds how much a relative error in $\mathbf{b}$ can grow in the solution of $A\mathbf{x} = \mathbf{b}$. In `float64` you lose about $\log_{10}\kappa$ of 16 digits. Forming $A^{\mathsf T}A$ squares $\kappa$.
- The pseudoinverse $A^{+} = V\Sigma^{+}U^{\mathsf T}$ inverts the positive singular values. $A^{+}\mathbf{b}$ is the shortest least squares solution of $A\mathbf{x} = \mathbf{b}$ (@thm:pseudoinverse).
- Good programs never form $A^{\mathsf T}A$. The one-sided Jacobi method rotates the columns of $A$ until they are orthogonal and finds small singular values with full relative accuracy.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\sigma_i$ | the singular value number $i$ of a matrix, in decreasing order | @sec:circle-to-ellipse |
| $\Sigma$ | the matrix of the singular values in the SVD | @sec:decomposition |
| $\lVert A \rVert$ | the spectral norm of a matrix, its largest singular value | @sec:norms |
| $\lVert A \rVert_F$ | the Frobenius norm of a matrix, the square root of the sum of the squares of its entries | @sec:norms |
| $\kappa(A)$ | the condition number of an invertible matrix, the ratio of its largest and smallest singular values | @sec:norms |
| $A^{+}$ | the pseudoinverse of a matrix | @sec:pseudoinverse |
