---
title: Regular splittings
---

A splitting $A = M - N$ gives the iteration $M x_{k+1} = N x_k + b$ with the matrix $G = M^{-1} N$. Varga found a class of splittings for which the sign of $A^{-1}$ decides convergence.

::: definition def:cit-regular-splitting (Regular splitting)
A splitting $A = M - N$ is a **regular splitting** if $M$ is invertible, $M^{-1} \ge 0$ and $N \ge 0$.
:::

::: lean def:cit-regular-splitting
:::

If $A = D - L - U$ with $D > 0$ diagonal and $L, U \ge 0$, then Jacobi ($M = D$, $N = L + U$) and Gauss-Seidel ($M = D - L$, $N = U$) are regular. For Gauss-Seidel, $D^{-1} L$ is strictly lower triangular, so $(D^{-1} L)^{n} = 0$ and
$$ (D - L)^{-1} = \Bigl( \sum_{k=0}^{n-1} (D^{-1} L)^{k} \Bigr) D^{-1} \ge 0 . $$

## Convergence of a regular splitting

::: theorem thm:cit-regular-splitting (Varga) {lean="none: the proof uses a nonnegative eigenvector for the spectral radius of a nonnegative matrix, lem:cit-nonnegative, and Mathlib has no Perron-Frobenius theorem"}
Let $A = M - N$ be a regular splitting and $G = M^{-1} N$. Then $\rho(G) < 1$ if and only if $A$ is invertible and $A^{-1} \ge 0$. In this case
$$ \rho(G) = \frac{\tau}{1 + \tau} , \qquad \tau = \rho(A^{-1} N) . $$ {#eq:cit-varga}
:::

::: proof
Suppose that $\rho(G) < 1$. Then $(I - G)^{-1} = \sum_{k \ge 0} G^{k} \ge 0$, since $G \ge 0$. From $A = M(I - G)$ we get that $A$ is invertible and $A^{-1} = (I - G)^{-1} M^{-1} \ge 0$.

Conversely, suppose that $A^{-1} \ge 0$, so $A^{-1} N \ge 0$. By @lem:cit-nonnegative, $\lambda = \rho(G)$ is an eigenvalue of $G$ with an eigenvector $w \ge 0$, $w \ne 0$. From $N w = \lambda M w = \lambda (A + N) w$ we get $(1 - \lambda) N w = \lambda A w$. If $\lambda = 1$, then $A w = 0$, which is impossible. So
$$ A^{-1} N w = \frac{\lambda}{1 - \lambda} \, w . $$
The left side is $\ge 0$ and $w$ has a positive entry, so $\lambda / (1 - \lambda) \ge 0$. With $\lambda \ge 0$ this gives $\lambda < 1$, and $\lambda / (1 - \lambda) \le \tau$, so $\lambda \le \tau / (1 + \tau)$.

For the other inequality, @lem:cit-nonnegative gives $v \ge 0$, $v \ne 0$, with $A^{-1} N v = \tau v$. From $M = A + N = A(I + A^{-1} N)$ we get $G = (I + A^{-1} N)^{-1} A^{-1} N$, so $G v = \frac{\tau}{1 + \tau} v$. Thus $\rho(G) \ge \tau / (1 + \tau)$.
:::

The function $t \mapsto t / (1 + t)$ is increasing on $[0, \infty)$. So a smaller $\tau$ gives a faster iteration, and that gives a way to compare two splittings.

::: proposition prop:cit-comparison (Comparison of splittings) {lean="none: it follows from the theorem of Varga, thm:cit-regular-splitting, and the monotonicity of the spectral radius in lem:cit-nonnegative, which are also not stated"}
Let $A = M_1 - N_1 = M_2 - N_2$ be two regular splittings with $A^{-1} \ge 0$. If $N_1 \le N_2$, then $\rho(M_1^{-1} N_1) \le \rho(M_2^{-1} N_2) < 1$.
:::

::: proof
From $A^{-1} \ge 0$ we get $0 \le A^{-1} N_1 \le A^{-1} N_2$, so $\tau_1 \le \tau_2$ by @lem:cit-nonnegative. Apply @eq:cit-varga to both splittings.
:::

Example: for the 5-point matrix, Jacobi has $N = B$ and $A = 4I - B$. The eigenvalues of $A^{-1} B$ are $\beta / (4 - \beta)$ for the eigenvalues $\beta$ of $B$, so $\tau = \cos \pi h / (1 - \cos \pi h)$. Then $\tau / (1 + \tau) = \cos \pi h$, which agrees with @eq:cit-jacobi-eig.

## The Stein-Rosenberg theorem

::: theorem thm:cit-stein-rosenberg (Stein-Rosenberg) {lean="none: the proof uses the Perron-Frobenius facts of lem:cit-nonnegative, and Mathlib has no Perron-Frobenius theorem"}
Let $A = D - L - U$ with $D$ diagonal and positive, and $L, U \ge 0$ strictly lower and strictly upper triangular. Then $\rho(G_J) < 1$ if and only if $\rho(G_{GS}) < 1$. In this case $\rho(G_{GS}) \le \rho(G_J)$.
:::

::: proof
Jacobi and Gauss-Seidel are regular splittings of $A$. If one of them converges, then $A^{-1} \ge 0$ by @thm:cit-regular-splitting. Then the same theorem shows that the other converges too. The two splittings have $N_{GS} = U \le L + U = N_J$, so @prop:cit-comparison gives $\rho(G_{GS}) \le \rho(G_J)$.
:::

The matrix $A$ of the theorem is a Z-matrix. When the two methods converge, $A^{-1} \ge 0$, so $A$ is an M-matrix by @thm:cit-m-matrix. So for a Z-matrix with a positive diagonal, Jacobi converges exactly when $A$ is an M-matrix. The original theorem of Stein and Rosenberg also covers the case $\rho(G_J) \ge 1$: then $\rho(G_{GS}) \ge \rho(G_J)$, so Gauss-Seidel is the worse method (@exr:cit-stein-rosenberg-pf).

The theorem compares only the spectral radii. For the 5-point matrix @sec:cit-young shows the exact relation $\rho(G_{GS}) = \rho(G_J)^{2}$. Without the sign conditions there is no general comparison: for some matrices Jacobi converges and Gauss-Seidel does not, and for other matrices the reverse is true.

::: check chk:cit-regular
1. For $A = \begin{pmatrix} 2 & -1 \\ -1 & 2 \end{pmatrix}$, find $\tau = \rho(A^{-1} N)$ for the Jacobi splitting and check @eq:cit-varga.
2. The splitting $M = A$, $N = 0$ is regular when $A^{-1} \ge 0$. What does @thm:cit-regular-splitting give for it?
3. Why does @thm:cit-stein-rosenberg not apply to a symmetric positive definite matrix with positive entries off the diagonal?
:::
