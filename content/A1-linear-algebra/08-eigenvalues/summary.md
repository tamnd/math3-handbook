---
title: Summary
---

- An eigenvector of a square matrix $A$ is a nonzero vector $\mathbf{v}$ with $A\mathbf{v} = \lambda\mathbf{v}$. The number $\lambda$ is its eigenvalue. On the line of an eigenvector, $A$ acts as a multiplication by $\lambda$.
- The number $\lambda$ is an eigenvalue exactly when $\lambda I - A$ is singular, that is, when $p_A(\lambda) = \det(\lambda I - A) = 0$. The characteristic polynomial $p_A$ has degree $n$ and leading coefficient 1, its next coefficient is $-\operatorname{tr} A$ and its constant term is $(-1)^n \det A$.
- For a $2 \times 2$ matrix, $p_A(\lambda) = \lambda^2 - (\operatorname{tr} A)\lambda + \det A$. The eigenvalues of a triangular matrix are its diagonal entries.
- The eigenspace $E_\lambda = N(A - \lambda I)$ is a subspace. Eigenvectors for distinct eigenvalues are independent, and bases of distinct eigenspaces combine into an independent list.
- A matrix is diagonalizable, $A = PDP^{-1}$, exactly when it has a basis of eigenvectors. The columns of $P$ are the eigenvectors and the diagonal of $D$ holds their eigenvalues. A matrix with $n$ distinct eigenvalues is diagonalizable.
- The geometric multiplicity $\dim E_\lambda$ is at most the algebraic multiplicity of $\lambda$ as a root of $p_A$. When $p_A$ factors into real linear factors, $A$ is diagonalizable exactly when the two multiplicities agree for each eigenvalue.
- Similar matrices $A$ and $P^{-1}AP$ have the same characteristic polynomial, so the same eigenvalues, trace and determinant.
- Over $\mathbb{C}$ each $n \times n$ matrix has $n$ eigenvalues, counted with multiplicity. They add up to $\operatorname{tr} A$ and multiply to $\det A$. The non-real eigenvalues of a real matrix come in conjugate pairs, and a real $2 \times 2$ matrix with the eigenvalues $a \pm bi$ is a rotation-scaling matrix in a suitable basis.
- Powers of a diagonalizable matrix are $A^k = PD^kP^{-1}$, so $\mathbf{u}_{k+1} = A\mathbf{u}_k$ has the solution $\sum c_i\lambda_i^k\mathbf{v}_i$. This gives the formula of Binet for the Fibonacci numbers.
- The power method multiplies by $A$ again and again and finds the eigenvalue of largest size, with the error shrinking like $|\lambda_2/\lambda_1|^k$. Inverse iteration with a shift $\sigma$ finds the eigenvalue nearest to $\sigma$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $p_A(\lambda)$ | the characteristic polynomial $\det(\lambda I - A)$ | @sec:characteristic-polynomial |
| $\operatorname{tr} A$ | the trace of $A$, the sum of its diagonal entries | @sec:characteristic-polynomial |
| $E_\lambda$ | the eigenspace $N(A - \lambda I)$ for the eigenvalue $\lambda$ | @sec:eigenspaces |
| $\operatorname{diag}(d_1, \dots, d_n)$ | the diagonal matrix with the diagonal entries $d_1, \dots, d_n$ | @sec:diagonalization |
| $R(\mathbf{x})$ | the Rayleigh quotient $\mathbf{x} \cdot A\mathbf{x} / \mathbf{x} \cdot \mathbf{x}$ | @sec:power-method |
