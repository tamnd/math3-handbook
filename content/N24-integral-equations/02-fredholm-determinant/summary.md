---
title: Summary
---

- An integral equation with a degenerate kernel of $N$ terms is a linear system with $N$ unknowns, and its characteristic values are the zeros of $\det(I - \lambda A)$ (@prop:fdet-degenerate).
- A kernel with a weak singularity gives a compact operator on $C(X)$ and on $L^2(X)$ (@thm:fdet-weak-compact). A solution in $L^2(X)$ with continuous data is continuous (@lem:fdet-regularity).
- $u - Ku = g$ has a solution if and only if $\int_X g v = 0$ for each solution $v$ of $v = K^{\mathsf T} v$. The spaces of the solutions of $u = Ku$ and of $v = K^{\mathsf T} v$ have the same finite dimension (@thm:fdet-alternative). The transposed kernel has no conjugate (@pit:fdet-transpose-adjoint).
- A complex matrix with $|a_{ij}| \le M$ has $|\det A| \le M^n n^{n/2}$ (@thm:fdet-hadamard-inequality). So the series $D(\lambda)$ converges for all $\lambda$, and $D(\lambda)$ is the limit of the determinants of the matrices $I - \lambda K_n$ (@thm:fdet-limit).
- $D$ has order at most 2, and at most $\frac{2}{1 + 2\alpha}$ if $k$ satisfies a Hölder condition with the exponent $\alpha$ in one variable (@prop:fdet-order).
- If $D(\lambda) \ne 0$, then $\frac{D(x, y; \lambda)}{D(\lambda)}$ is the kernel that gives the solution (@thm:fdet-resolvent). If $D(\lambda) = 0$, then $\lambda$ is a characteristic value (@thm:fdet-zeros).
- If $I - C = (I - A)(I - B)$, then $D_c(1) = D_a(1) D_b(1)$ (@thm:fdet-product). The order of the zero $\lambda_0$ is the dimension of the space of all $u$ with $(I - \lambda_0 K)^p u = 0$ for some $p$ (@thm:fdet-multiplicity).
- $\sum_j \mu_j^n = \int_a^b k_n(x, x) \, dx$ for $n \ge 3$ and each continuous kernel, and for $n \ge 1$ if the Hölder exponent is more than $\frac12$ (@thm:fdet-trace-formula). A continuous kernel can have $\sum_j |\mu_j| = \infty$ (@pit:fdet-trace-class).
- $\det_2(I - A)$ is defined for all Hilbert-Schmidt operators. It is continuous in $A$, and it is 0 exactly when $I - A$ is not invertible (@thm:fdet-regularized). For a continuous kernel, $\det_2(I - \lambda K) = D(\lambda) \exp \big( \lambda \int_a^b k(x, x) \, dx \big)$.
- For $T = AB$ with Hilbert-Schmidt operators $A$ and $B$, the trace $\operatorname{tr} T$ does not depend on the basis (@prop:fdet-trace). The number $\det(I + T)$ has the product rule, $\det(I + AB) = \det(I + BA)$, and a formula for its logarithmic derivative (@thm:fdet-trace-class-determinant).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $K^{\mathsf T}$ | the operator with the transposed kernel $k^{\mathsf T}(x, y) = k(y, x)$ | @sec:fdet-alternative |
| $k\binom{x_1, \dots, x_n}{y_1, \dots, y_n}$ | the determinant of the matrix with the entries $k(x_i, y_j)$ | @sec:fdet-series |
| $D(\lambda)$, $D_k(\lambda)$ | the Fredholm determinant of the kernel $k$ | @sec:fdet-series |
| $D(x, y; \lambda)$ | the first minor of the kernel $k$ | @sec:fdet-minor |
| $k_n$ | in @sec:fdet-traces, the kernel of the operator $K^n$ | @sec:fdet-traces |
| $\mu_j$ | the nonzero eigenvalues of $K$, each repeated by its multiplicity | @sec:fdet-traces |
| $\det_2(I - A)$ | the regularized determinant of a Hilbert-Schmidt operator $A$ | @sec:fdet-regularized |
| $\operatorname{tr} T$ | the trace of a product $T$ of two Hilbert-Schmidt operators | @sec:fdet-trace-class |
| $\det(I + T)$ | the determinant $\det_2(I + T) \, e^{\operatorname{tr} T}$ of such a product $T$ | @sec:fdet-trace-class |
