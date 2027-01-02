---
title: Summary
---

- A change of norm $\varepsilon$ can move the eigenvalues of a matrix that is not normal by $\varepsilon^{1/n}$. The $n \times n$ matrix $N$ with ones above the diagonal and the change $\varepsilon e_ne_1^{\mathsf T}$ give this move. For Hermitian matrices the move is at most $\varepsilon$.
- The matching distance $d(\alpha, \beta)$ is the smallest largest distance over all pairings of two lists of $n$ complex numbers. It is a distance on lists without order. The roots of a monic polynomial depend continuously on its coefficients in this distance, so the eigenvalues of a matrix depend continuously on its entries.
- Bauer and Fike: if $A = XDX^{-1}$ with $D$ diagonal, then each eigenvalue of $A + E$ lies within $\kappa(X)\lVert E \rVert$ of an eigenvalue of $A$. For normal $A$ the bound is $\lVert E \rVert$.
- Hoffman and Wielandt: for normal $A$ and $B$ there is a pairing of the eigenvalues with $\sum_i |\alpha_i - \beta_{\pi(i)}|^2 \le \lVert A - B \rVert_F^2$. The proof uses a doubly stochastic matrix and Birkhoff's theorem.
- Elsner: for any $A, B \in M_n$, each eigenvalue of $B$ lies within $(\lVert A \rVert + \lVert B \rVert)^{1 - 1/n}\lVert A - B \rVert^{1/n}$ of an eigenvalue of $A$. Along the segment from $A$ to $B$ this gives $d(\Lambda(A), \Lambda(B)) \le (2n - 1)(2M)^{1 - 1/n}\lVert A - B \rVert^{1/n}$ with $M = \max(\lVert A \rVert, \lVert B \rVert)$.
- If $\lVert A^{-1} \rVert \le 1/(r + \delta)$ and $\lVert B \rVert \le r$, then $AX - XB = Y$ has exactly one solution, and $\delta\lVert X \rVert_\Phi \le \lVert Y \rVert_\Phi$ in each unitarily invariant norm. This holds for Hermitian $A$ and $B$ when the eigenvalues of $B$ lie in $[a, b]$ and those of $A$ lie outside $(a - \delta, b + \delta)$. For normal $A$ and $B$ whose eigenvalues are $\delta$ apart, the same bound holds in the Frobenius norm.
- The principal angles between two subspaces of the same dimension come from the singular values of $Q_1^*P_1$. For orthogonal projections $P$ and $Q$ of the same rank, the singular values of $Q'P$ are the sines of these angles, and $\lVert P - Q \rVert$ is the sine of the largest angle.
- Davis and Kahan: if $P$ belongs to the eigenvalues of $A$ in $[a, b]$ and $Q'$ to the eigenvalues of $A + H$ outside $(a - \delta, b + \delta)$, then $\delta\lVert Q'P \rVert_\Phi \le \lVert H \rVert_\Phi$. For one simple eigenvalue at the distance $\delta$ from the others, the eigenvector turns by an angle $\theta$ with $\sin\theta \le 2\lVert H \rVert/\delta$.
- A simple eigenvalue $\lambda$ of $A$ and a suitably scaled eigenvector are $C^1$ functions of the matrix, and $D\lambda(A)E = y^*Ex/y^*x$ for right and left eigenvectors $x$ and $y$. On a Hermitian curve, $\lambda_k' = u_k^*A'u_k$, and the eigenvector $x$ with $u_k^*x = 1$ has the derivative $\sum_{j \ne k} (u_j^*A'u_k/(\lambda_k - \lambda_j))u_j$.
- Rellich: on a real analytic curve of Hermitian matrices, the eigenvalues and an orthonormal basis of eigenvectors can be chosen real analytic. With two real parameters this fails, as the matrices with the rows $(s, t)$ and $(t, -s)$ show.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\Lambda(A)$ | the list of the $n$ eigenvalues of $A \in M_n$, each repeated by its algebraic multiplicity, in any order | @sec:pert-opening |
| $\kappa(X)$ | the condition number $\lVert X \rVert \, \lVert X^{-1} \rVert$ of an invertible matrix $X$, the ratio of its largest and smallest singular values | @sec:pert-opening |
| $d(\alpha, \beta)$ | the matching distance of two lists $\alpha$ and $\beta$ of $n$ complex numbers, the least over the pairings of the largest distance of a pair | @sec:pert-continuity |
| $P'$ | the complementary projection $I - P$ of an orthogonal projection $P$ | @sec:pert-davis-kahan |
| $\lVert \sin\Theta \rVert_\Phi$ | the norm $\lVert Q'P \rVert_\Phi$ for orthogonal projections $P$ and $Q$ of the same rank, a symmetric gauge function of the sines of the principal angles | @sec:pert-davis-kahan |
