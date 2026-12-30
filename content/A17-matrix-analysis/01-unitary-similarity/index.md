---
title: Unitary similarity and normal matrices
---

The two matrices of @fig:usim-opening have the same eigenvalues, 1 and 2, and each one is diagonalizable. So a change of basis takes one to the other. But they bend the unit circle into two different ellipses, and no rotation or reflection of the plane makes the ellipses equal. A change of basis that keeps lengths and angles sees more than the eigenvalues.

::: figure fig:usim-opening {fig=a17-usim-opening width=0.95}
The unit circle (grey) and its images (coloured) under $D = \operatorname{diag}(1, 2)$ and $A = \begin{pmatrix} 1 & 1 \\ 0 & 2 \end{pmatrix}$. The dashed lines are the eigenlines. The semi-axes of the ellipses are the singular values: $2$ and $1$ on the left, about $2.29$ and $0.87$ on the right. The sums of their squares are $5$ and $6$.
:::

This chapter studies matrices up to a unitary change of basis. It starts with an inequality of Schur that measures how far a matrix is from normal, collects the tests for normality, and asks which numbers decide unitary similarity. The second half studies the numerical range, the set of the numbers $\langle x, Ax \rangle$ for unit vectors $x$. It ends with a contraction as a corner of a unitary matrix and with the inequality of von Neumann.

## Goals

After this chapter you can:

- decide whether two matrices are unitarily similar, with Schur's inequality and the traces of words in $A$ and $A^*$;
- test a matrix for normality in eight equivalent ways;
- draw the numerical range of a matrix from its supporting lines, and find it exactly for a $2 \times 2$ matrix;
- prove the Toeplitz-Hausdorff theorem, and use it to write each matrix of trace $0$ as a commutator;
- bound the numerical radius by the norm, and prove the power inequality;
- build a unitary matrix with a given contraction as its corner, and prove von Neumann's inequality.

## Prerequisites

From A1 you need the [[singular-value|singular values]], the [[spectral-norm|operator norm]] and the [[frobenius-norm|Frobenius norm]]. From A2 you need the [[schur-form|Schur form]] (@thm:spec-schur), [[normal-operator|normal]] matrices and the complex spectral theorem (@thm:spec-complex), and the [[operator-square-root|positive square root]] (@thm:spec-square-root). Unitary matrices (@def:cip-unitary), the Gram-Schmidt process (@alg:cip-gram-schmidt) and a common eigenvector of commuting matrices (@prop:inv-common-eigenvector) also come from A2. You also need the singular value decomposition of a complex matrix (@cor:spec-svd), the formula $\lVert A \rVert = \sigma_1$ (@prop:man-norm-formulas), the largest eigenvalue of a Hermitian matrix as a maximum (@thm:man-courant-fischer), and the [[spectral-radius|spectral radius]] (@def:man-spectral-radius).
