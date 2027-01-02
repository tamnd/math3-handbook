---
title: Summary
---

- The positive semidefinite matrices form a closed convex cone in $H_n$, and $A \preceq B$ means that $B - A$ lies in it. The order is partial. If $A \preceq B$, then $X^*AX \preceq X^*BX$ for every $X$. Squaring can break the order, as the pair of the opening shows.
- Let $M$ be the Hermitian block matrix with the blocks $A$, $B$, $B^*$ and $C$. If $A \succ 0$, then $M \succeq 0$ if and only if the Schur complement $C - B^*A^{-1}B$ is positive semidefinite. In general $M \succeq 0$ if and only if $A, C \succeq 0$ and $B = A^{1/2}KC^{1/2}$ with $\lVert K \rVert \le 1$.
- The inverse reverses the order on positive definite matrices. The powers $t^r$ with $0 \le r \le 1$ keep it (Loewner and Heinz), and no power $r > 1$ keeps it for all $2 \times 2$ matrices.
- The Schur product $A \circ B$ of two positive semidefinite matrices is positive semidefinite. Let a power series have coefficients at least $0$ and the radius of convergence $\rho$. Applied entry by entry, it keeps a matrix $A \succeq 0$ with $\max_i a_{ii} < \rho$ positive semidefinite. Also $\lVert A \circ B \rVert \le (\max_i a_{ii})\lVert B \rVert$ for $A \succeq 0$ and every $B$.
- For a positive semidefinite block matrix, $\det M \le \det A \det C$ (Fischer), and $\det M$ is at most the product of the diagonal entries (Hadamard). Also $\det(A \circ B) \ge \det A \cdot b_{11} \cdots b_{nn}$ (Oppenheim), and $\det(A + B)^{1/n} \ge (\det A)^{1/n} + (\det B)^{1/n}$ (Minkowski).
- Gram matrices, the matrix of minima and the Cauchy matrices $[1/(x_i + x_j)]$ with distinct $x_i > 0$ are positive semidefinite or positive definite. The Hilbert matrix is a Cauchy matrix.
- Schoenberg: $[e^{-td_{ij}}] \succeq 0$ for all $t > 0$ if and only if $D$ is conditionally negative definite. A real symmetric matrix with zero diagonal holds the squared distances of points in a Euclidean space if and only if it is conditionally negative definite.
- The geometric mean $A \mathbin{\#} B$ is the largest Hermitian $X$ with $\begin{pmatrix} A & X \\ X & B \end{pmatrix} \succeq 0$. It is symmetric, monotone, concave and invariant under congruence, and $2(A : B) \preceq A \mathbin{\#} B \preceq \tfrac12(A + B)$.
- A unital positive map satisfies Kadison's inequality $\Psi(A)^2 \preceq \Psi(A^2)$ for Hermitian $A$, and $\Psi(A)^{-1} \preceq \Psi(A^{-1})$ for $A \succ 0$. A linear map $\Psi : M_n \to M_m$ is completely positive if and only if its Choi matrix $[\Psi(E_{ij})]$ is positive semidefinite, if and only if $\Psi(X) = \sum_l V_l^*XV_l$. The transpose is positive and not $2$-positive.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $A \succeq 0$, $A \succ 0$ | $A$ is positive semidefinite, or positive definite | @sec:psdm-opening |
| $A[S]$ | the principal submatrix of $A$ with the rows and the columns in $S$ | @sec:psdm-opening |
| $A^r$ | the power $\sum_i \lambda_i^ru_iu_i^*$ for $A \succeq 0$ and $r \ge 0$, with $A^0 = I$, and for $A \succ 0$ and every real $r$ | @sec:psdm-opening |
| $E(M)$ | the image $\{M^{1/2}u : \lvert u \rvert \le 1\}$ of the unit ball, for $M \succeq 0$ | @sec:psdm-order |
| $A \circ B$ | the Schur product $[a_{ij}b_{ij}]$ | @sec:psdm-schur-product |
| $A^{\circ k}$ | the Schur product of $k$ factors $A$, with $A^{\circ 0} = J$ | @sec:psdm-schur-product |
| $J$ | the matrix with all entries $1$ | @sec:psdm-schur-product |
| $D_v$ | the diagonal matrix with the diagonal $v$ | @sec:psdm-schur-product |
| $A \mathbin{\#} B$ | the geometric mean $A^{1/2}(A^{-1/2}BA^{-1/2})^{1/2}A^{1/2}$ of two positive definite matrices | @sec:psdm-means |
| $A : B$ | the parallel sum $(A^{-1} + B^{-1})^{-1}$ | @sec:psdm-means |
| $E_{ij}$ | the matrix with the entry $1$ in the place $(i, j)$ and zeros elsewhere | @sec:psdm-maps |
| $C_\Psi$ | the Choi matrix $[\Psi(E_{ij})]$ of a linear map $\Psi$ | @sec:psdm-maps |
