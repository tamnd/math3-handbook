---
title: Summary
---

- Schur: every complex square matrix is $A = QTQ^*$ with $Q$ unitary and $T$ upper triangular, and $\lVert A \rVert_F^2 = \sum |\lambda_j|^2 + \sum_{j < k} |t_{jk}|^2$.
- An operator is normal when $T^*T = TT^*$. This holds exactly when $\lVert Tv \rVert = \lVert T^*v \rVert$ for every $v$, and exactly when the parts $A$ and $B$ of $T = A + iB$ commute.
- The complex spectral theorem: an operator has an orthonormal basis of eigenvectors exactly when it is normal. Then $T = \lambda_1P_1 + \dots + \lambda_mP_m$ with orthogonal projections $P_j$.
- The numerical range of a normal operator is the convex polygon with the eigenvalues as corners.
- A real normal operator has an orthonormal basis in which its matrix has real numbers and blocks $\begin{pmatrix} a & -b \\ b & a \end{pmatrix}$ on the diagonal.
- A commuting family of normal operators has one orthonormal basis of eigenvectors. A normal matrix can be diagonalized through the Hermitian matrix $A + cB$ and the Jacobi method.
- An operator is positive when it is self-adjoint and $\langle v, Tv \rangle \ge 0$. This holds exactly when its eigenvalues are at least 0, and exactly when $T = R^*R$. A positive operator has exactly one positive square root $\sqrt T$.
- Polar decomposition: $T = U\sqrt{T^*T}$ with $U$ unitary. The positive factor is unique, and $U$ is unique when $T$ is invertible.
- The SVD of an operator: $Tv = \sum_k \sigma_k\langle e_k, v \rangle f_k$ with orthonormal bases $e_k$ and $f_k$ and the singular values $\sigma_k$.
- Newton's method $X \leftarrow \frac12(X + X^{-*})$ converges to the unitary polar factor, and near the end the number of correct digits about doubles at each step.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\sqrt{T}$ | the positive square root of a positive operator | @sec:spec-positive |
| $\lVert A \rVert_F$ | the Frobenius norm of a matrix | @sec:spec-schur |
