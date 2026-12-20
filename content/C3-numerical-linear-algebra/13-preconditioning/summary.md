---
title: Summary
---

- A preconditioner $M$ makes $M^{-1} A$ closer to the identity at the cost of one solve with $M$ per step. On the $63 \times 63$ model problem, IC(0), MIC and SSOR cut the 118 CG steps to 51, 36 and 34.
- PCG minimizes the energy norm of the error over $\mathcal{K}_k(M^{-1} A, M^{-1} b)$, its residuals are orthogonal in the $M^{-1}$ inner product, and its coefficients give the Lanczos matrix of $\hat{A}$ (@prop:pcd-pcg).
- Left, right and split preconditioned GMRES search the same space and minimize $\lVert M^{-1} r \rVert$, $\lVert r \rVert$ and $\lVert M_1^{-1} r \rVert$ (@prop:pcd-left-right-norms). Flexible GMRES lets $M$ change in every step (@def:pcd-flexible-gmres).
- Spectral equivalence with constants $c_1$ and $c_2$ gives $\kappa(M^{-1} A) \le c_2 / c_1$ (@thm:pcd-equivalence). Jacobi scaling is within a factor $q$ of the best diagonal scaling (@thm:pcd-van-der-sluis).
- Incomplete factorizations drop the fill outside a pattern. They exist for M-matrices and give a regular splitting (@thm:pcd-meijerink), but can break down for other positive definite matrices. ILU($p$) grows the pattern by levels of fill and ILUT by size.
- IC(0) keeps $\kappa$ of order $h^{-2}$. MIC and SSOR with a good $\omega$ reach $h^{-1}$ (@thm:pcd-mic, @prop:pcd-ssor-symmetric).
- Polynomial preconditioners need only products with $A$ (@prop:pcd-neumann). A sparse approximate inverse is one small least squares problem for each column (@prop:pcd-spai-columns).
- The block preconditioner $\operatorname{diag}(A, S)$ leaves a saddle point matrix three eigenvalues, so MINRES ends in three steps (@thm:pcd-saddle-three).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $M$ | the preconditioner | @sec:pcd-opening |
| $\hat{A}$ | the preconditioned matrix $C^{-1} A C^{-\mathsf T}$ for $M = C C^{\mathsf T}$ | @sec:pcd-forms |
| $M_1, M_2$ | the left and right factors of a split preconditioner | @sec:pcd-forms |
| $Z_k$ | the preconditioned vectors $z_1, \dots, z_k$ of flexible GMRES | @sec:pcd-forms |
| $c_1, c_2$ | the constants of spectral equivalence | @sec:pcd-equivalence |
| $\mathcal{S}$ | the pattern of an incomplete factorization | @sec:pcd-incomplete |
| $R$ | the remainder $L U - A$ of an incomplete factorization | @sec:pcd-incomplete |
| $\operatorname{lev}_{ij}$ | the level of fill of position $(i, j)$ | @sec:pcd-incomplete |
| $\check{L}$ | the factor of the SSOR preconditioner | @sec:pcd-splitting |
| $K$ | the saddle point matrix | @sec:pcd-saddle |
| $S$ | the Schur complement $B A^{-1} B^{\mathsf T}$ | @sec:pcd-saddle |
| $P$ | the block diagonal preconditioner $\operatorname{diag}(A, S)$ | @sec:pcd-saddle |
