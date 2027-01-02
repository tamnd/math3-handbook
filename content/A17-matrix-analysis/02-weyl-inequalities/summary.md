---
title: Summary
---

- The sum of the $k$ largest eigenvalues is the maximum of $\operatorname{tr}(U^*AU)$ over $U^*U = I_k$ (@thm:wmin-ky-fan), so it is convex on $H_n$ (@cor:wmin-fan-sum).
- Weyl's inequalities bound $\lambda_{i + j - 1}(A + B)$ above and $\lambda_{i + j - n}(A + B)$ below by $\lambda_i(A) + \lambda_j(B)$, and equality needs a common eigenvector (@thm:wmin-weyl).
- If $A \preceq B$, then $\lambda_k(A) \le \lambda_k(B)$ for each $k$ (@prop:wmin-monotone).
- The eigenvalues of a compression to dimension $m$ satisfy $\lambda_i(A) \ge \lambda_i(V^*AV) \ge \lambda_{i + n - m}(A)$ (@thm:wmin-interlacing), and each pair of interlacing lists comes from a matrix and its corner (@thm:wmin-inverse-interlacing).
- The eigenvalues of $A$ and $A + vv^*$ interlace, and each such pair of lists occurs (@thm:wmin-rank-one).
- Wielandt's minimax principle writes any sum of eigenvalues as a max-min over chains of subspaces (@thm:wmin-wielandt).
- $\lambda_k(S^*AS) = \theta_k\lambda_k(A)$ with $\sigma_n(S)^2 \le \theta_k \le \sigma_1(S)^2$ (@thm:wmin-ostrowski).
- The singular values of $A$ are eigenvalues of $J(A)$ (@lem:wmin-jordan-wielandt). They satisfy Weyl's inequalities for sums and products, and they interlace under deletion (@thm:wmin-singular).
- Each set of $2^{n - 1} + 1$ vertices of the $n$-cube has a vertex with at least $\sqrt{n}$ neighbors in the set (@thm:wmin-cube).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $H_n$ | the real vector space of the Hermitian $n \times n$ matrices | @sec:wmin-opening |
| $\lambda_i(A)$ | the $i$-th largest eigenvalue of a Hermitian matrix $A$ | @sec:wmin-opening |
| $A \preceq B$ | $B - A$ is positive semidefinite, for Hermitian matrices $A$ and $B$ | @sec:wmin-weyl |
| $\sigma_i(A)$ | the $i$-th largest singular value of a matrix $A$, and $0$ beyond the smaller size | @sec:wmin-congruence |
| $J(A)$ | the Hermitian matrix $\begin{pmatrix} 0 & A \\ A^* & 0 \end{pmatrix}$ of a matrix $A$ | @sec:wmin-congruence |
