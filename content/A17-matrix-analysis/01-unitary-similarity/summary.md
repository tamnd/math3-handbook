---
title: Summary
---

- Two matrices are unitarily similar when $B = U^*AU$ with $U$ unitary. This keeps the eigenvalues and also $\operatorname{tr} A^*A = \lVert A \rVert_F^2$, so $\operatorname{diag}(1, 2)$ and $\begin{pmatrix} 1 & 1 \\ 0 & 2 \end{pmatrix}$ are similar but not unitarily similar.
- Schur's inequality: $\sum_i |\lambda_i|^2 \le \lVert A \rVert_F^2$, with equality exactly for normal $A$. The gap is the square of the departure from normality $\operatorname{dep}(A)$. Two commuting matrices have a common Schur form.
- Eight tests for normality: $A^*A = AA^*$; $\lVert Ax \rVert = \lVert A^*x \rVert$; $A^* = p(A)$; $A^* = UA$; $A + A^*$ and $A - A^*$ commute; the singular values are the $|\lambda_i|$; invariant subspaces of $A$ are invariant under $A^*$; equality in Schur's inequality.
- Specht's theorem: the traces of all words in $A$ and $A^*$ decide unitary similarity. For $2 \times 2$ matrices $\operatorname{tr} A$, $\operatorname{tr} A^2$ and $\operatorname{tr} A^*A$ are enough, but a $3 \times 3$ matrix need not be unitarily similar to its transpose.
- The numerical range $W(A)$ is compact, contains the eigenvalues, and is the convex hull of the eigenvalues for normal $A$. Its supporting line at the angle $\theta$ comes from the largest eigenvalue of $H_\theta$.
- For a $2 \times 2$ matrix, $W(A)$ is an elliptical disc with the eigenvalues as foci and the minor axis $\operatorname{dep}(A)$. With compressions to planes, this proves the Toeplitz-Hausdorff theorem: $W(A)$ is convex.
- Each matrix of trace $0$ is unitarily similar to a matrix with zero diagonal, and so it is a commutator $XY - YX$ (Shoda).
- The numerical radius $w(A)$ is a norm with $\tfrac12 \lVert A \rVert \le w(A) \le \lVert A \rVert$, and it satisfies the power inequality $w(A^k) \le w(A)^k$.
- Each contraction is the corner of a unitary matrix of twice the size (Halmos), and $A, \dots, A^N$ are the corners of the powers of one unitary matrix (Egerváry). This gives von Neumann's inequality $\lVert p(A) \rVert \le \max_{|z| \le 1} |p(z)|$.
- Each contraction is the average of two unitary matrices. Crouzeix and Palencia proved $\lVert p(A) \rVert \le (1 + \sqrt 2) \max_{W(A)} |p|$; the constant $2$ is the claim of several works of 2026 that are not refereed.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{dep}(A)$ | the departure from normality of $A$ | @sec:usim-schur-inequality |
| $W(A)$ | the numerical range of $A$ | @sec:usim-numerical-range |
| $H_\theta$ | the Hermitian part $\tfrac12(e^{-i\theta}A + e^{i\theta}A^*)$ of $e^{-i\theta}A$ | @sec:usim-numerical-range |
| $w(A)$ | the numerical radius of $A$ | @sec:usim-numerical-radius |
| $D_A$ | the defect $(I - A^*A)^{1/2}$ of a contraction $A$ | @sec:usim-dilations |
