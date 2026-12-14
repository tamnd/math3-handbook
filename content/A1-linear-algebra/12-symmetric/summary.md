---
title: Summary
---

- A real symmetric matrix has real eigenvalues, and its eigenvectors for different eigenvalues are orthogonal (@thm:symmetric-real-eigenvalues). Both facts come from moving $A$ from one side of a dot product to the other.
- The spectral theorem: every real symmetric matrix is $A = Q\Lambda Q^{\mathsf T}$ with an orthogonal $Q$ of eigenvectors and a real diagonal $\Lambda$ of eigenvalues, also when eigenvalues repeat (@thm:spectral-real). Conversely, every such product is symmetric.
- The same statement as a sum: $A = \lambda_1\mathbf{q}_1\mathbf{q}_1^{\mathsf T} + \dots + \lambda_n\mathbf{q}_n\mathbf{q}_n^{\mathsf T}$, a combination of projections onto perpendicular lines. Functions of $A$ act on the eigenvalues: $A^k$, $A^{-1}$ and $\sqrt A$ have the same $Q$.
- A quadratic form $\mathbf{x}^{\mathsf T}A\mathbf{x}$ becomes $\lambda_1y_1^2 + \dots + \lambda_ny_n^2$ in the coordinates $\mathbf{y} = Q^{\mathsf T}\mathbf{x}$ of the principal axes. In the plane, the signs of the two eigenvalues decide whether $\mathbf{x}^{\mathsf T}A\mathbf{x} = 1$ is an ellipse, a hyperbola or a pair of lines.
- A symmetric matrix is positive definite when its energy $\mathbf{x}^{\mathsf T}A\mathbf{x}$ is positive for every $\mathbf{x} \neq \mathbf{0}$. Five tests are equivalent: positive energy, positive eigenvalues, $A = R^{\mathsf T}R$ with independent columns of $R$, positive leading principal minors, and positive pivots (@thm:positive-definite-tests). For semidefinite matrices the leading minors are not enough.
- A positive definite matrix has exactly one Cholesky factorization $A = LL^{\mathsf T}$ (@thm:cholesky). The algorithm costs about $\tfrac13 n^3$ operations, half of $LU$, needs no row exchanges, and is the cheapest test of definiteness.
- The Rayleigh quotient $R(\mathbf{x})$ lies between the smallest and the largest eigenvalue and reaches them at the eigenvectors (@thm:rayleigh). An error $\varepsilon$ in the vector gives an error of order $\varepsilon^2$ in the estimate.
- The Jacobi method makes the matrix diagonal with plane rotations. Each rotation lowers the sum of squares off the diagonal by $2a_{pq}^2$, and after a few sweeps the convergence is quadratic.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\bar{\mathbf{x}}$ | the complex conjugate of a vector, entry by entry | @sec:real-eigenvalues |
| $\Lambda$ | the diagonal matrix of the eigenvalues | @sec:spectral-theorem |
| $Q$ | an orthogonal matrix whose columns are eigenvectors | @sec:spectral-theorem |
| $\mathbf{x}^{\mathsf T}A\mathbf{x}$ | the quadratic form of $A$, its energy at $\mathbf{x}$ | @sec:principal-axes |
| $LL^{\mathsf T}$ | the Cholesky factorization of a positive definite matrix | @sec:cholesky |
| $R(\mathbf{x})$ | the Rayleigh quotient of a symmetric matrix at $\mathbf{x}$ | @sec:rayleigh |
| $\operatorname{off}(A)$ | the square root of the sum of the squares of the entries off the diagonal | @sec:rayleigh |
