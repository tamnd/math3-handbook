---
title: Summary
---

- Schur: the diagonal of a Hermitian matrix is majorized by its eigenvalues, since $d = D\lambda$ with the doubly stochastic matrix $D = (|u_{ij}|^2)$. For any square matrix the numbers $|a_{ii}|$ are weakly majorized by the singular values.
- Horn: each $d \prec \lambda$ is the diagonal of a real symmetric matrix with the eigenvalues $\lambda$, built with at most $n - 1$ plane rotations. So the diagonals form the convex hull of the permutations of $\lambda$, and a projection of rank $k$ can have exactly the diagonals in $[0, 1]^n$ with the sum $k$.
- A pinching keeps the diagonal blocks. It is the average of $k$ unitary conjugates, and $\lambda(\mathcal{C}(A)) \prec \lambda(A)$. In general, $\lambda(A) \prec \lambda(B)$ exactly when $A$ is an average of matrices $UBU^*$.
- For convex $f$ on an interval, $\sum_i f(a_{ii}) \le \operatorname{tr} f(A)$ and $A \mapsto \operatorname{tr} f(A)$ is convex. The entropy $-\operatorname{tr} A\log A$ is concave.
- Lidskii: $\lambda(A) - \lambda(B) \prec \lambda(A - B)$. Hence $\lambda^\downarrow(A) + \lambda^\uparrow(B) \prec \lambda(A + B) \prec \lambda^\downarrow(A) + \lambda^\downarrow(B)$.
- The three forms of Lidskii's theorem and the trace give all spectra of $A + B$ for $n = 2$ and, as Chapter 10 proves, for $n = 3$, but not for $n = 4$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $R_{jk}(\theta)$ | the rotation by $\theta$ in the plane of $e_j$ and $e_k$ | @sec:shor-horn |
| $\mathcal{C}(A)$ | the pinching of $A$: its diagonal blocks, and $0$ elsewhere | @sec:shor-pinching |
| $f(A)$ | $U\operatorname{diag}(f(\lambda_1), \dots, f(\lambda_n))U^*$ for $A = U\operatorname{diag}(\lambda)U^*$ | @sec:shor-trace-functions |
| $H_n(I)$ | the Hermitian $n \times n$ matrices with all eigenvalues in $I$ | @sec:shor-trace-functions |
| $S(A)$ | the entropy $-\operatorname{tr} A\log A$ of a positive semidefinite matrix | @sec:shor-trace-functions |
