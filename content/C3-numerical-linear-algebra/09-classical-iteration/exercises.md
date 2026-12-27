---
title: Exercises
---

::: exercise exr:cit-omega-08 {level=1}
A consistently ordered matrix has $G_J$ with real eigenvalues and $\rho_J = 0.8$.

1. Find $\rho(G_{GS})$, $\omega_{\mathrm{opt}}$ and $\rho(G_{\omega_{\mathrm{opt}}})$.
2. Estimate the number of steps for six digits for Jacobi, Gauss-Seidel and the best SOR.
:::

::: exercise exr:cit-m-2x2 {level=1}
1. Show that $A = \begin{pmatrix} 2 & -1 \\ -1 & 2 \end{pmatrix}$ is an M-matrix in the three ways of @thm:cit-m-matrix.
2. For which $a \ge 0$ is $\begin{pmatrix} 2 & -a \\ -a & 2 \end{pmatrix}$ an M-matrix?
:::

::: exercise exr:cit-richardson-19 {level=1}
The eigenvalues of a symmetric matrix $A$ lie in $[1, 9]$ and include 1 and 9.

1. Find the best Richardson step, the spectral radius and the number of steps for six digits.
2. What happens with $\alpha = 0.25$?
:::

::: exercise exr:cit-line-numbers {level=1}
For the model problem with $m = 15$, compute the spectral radii of point Jacobi, point Gauss-Seidel, line Jacobi and line Gauss-Seidel, and the number of steps of each for six digits.
:::

::: exercise exr:cit-gs-square-2x2 {level=2}
Let $A = \begin{pmatrix} 1 & a \\ b & 1 \end{pmatrix}$.

1. Compute $G_J$ and $G_{GS}$, and show that $\rho(G_{GS}) = \rho(G_J)^{2}$ for all real $a, b$.
2. Show that every matrix of order 2 with a nonzero diagonal is consistently ordered.
:::

::: exercise exr:cit-tridiagonal {level=2}
Let $A$ be tridiagonal with a nonzero diagonal. Show that $J(\alpha) = S G_J S^{-1}$ with $S = \operatorname{diag}(1, \alpha, \alpha^{2}, \dots, \alpha^{n-1})$, so $A$ is consistently ordered. Deduce that a block tridiagonal matrix with invertible diagonal blocks is consistently ordered in the block sense of @exr:cit-block-young.
:::

::: exercise exr:cit-property-a {level=2}
1. Show that the 7-point matrix of the $m \times m \times m$ grid has property A.
2. The 9-point matrix of the square grid also joins each point to its four diagonal neighbours. Show that it does not have property A.
:::

::: exercise exr:cit-dominant-m {level=2}
Let $A$ be a Z-matrix with $a_{ii} > \sum_{j \ne i} \lvert a_{ij} \rvert$ for every $i$. Show that $A$ is an M-matrix, and that Jacobi and Gauss-Seidel converge for $A$.
:::

::: exercise exr:cit-chebyshev-omegas {level=2}
Let $\sigma > 1$ and let $\omega_k$ be the parameters of @def:cit-chebyshev-iteration.

1. For $\sigma = 5/4$, compute $\omega_2$, $\omega_3$ and $\omega_4$ as fractions.
2. Show that $\omega_2 > \omega_3 > \dots$ and that the limit is $2/(1 + \sqrt{1 - \sigma^{-2}})$.
:::

::: exercise exr:cit-ssor-2x2 {level=2}
Let $A = \begin{pmatrix} 2 & -1 \\ -1 & 2 \end{pmatrix}$ and $\omega = 1$.

1. Compute $M$ and $N$ of @prop:cit-ssor-split.
2. Find the eigenvalues of $M^{-1} A$ and of the SSOR iteration matrix, and compare with $\rho(G_{GS})$.
:::

::: exercise exr:cit-block-young {level=3}
Let $A$ be block tridiagonal with invertible diagonal blocks $D_i$, and let $D$, $L$ and $U$ be its block diagonal, block lower and block upper parts.

1. Prove @thm:cit-young for block SOR, with $G_J = D^{-1}(L + U)$ the block Jacobi matrix.
2. For the model problem with grid rows as blocks, find $\omega_{\mathrm{opt}}$ and $\rho$ of line SOR for $m = 15$, and compare with point SOR.
:::

::: exercise exr:cit-stein-rosenberg-pf {level=3}
Under the conditions of @thm:cit-stein-rosenberg, show that $\rho(G_J) \ge 1$ implies $\rho(G_{GS}) \ge \rho(G_J)$.
:::

::: exercise exr:cit-m-real-eigenvalues {level=3}
Show that a Z-matrix is an M-matrix if and only if every real eigenvalue of it is positive.
:::

::: exercise exr:cit-chebyshev-optimal {level=3}
Let $0 < \lambda_{\mathrm{lo}} < \lambda_{\mathrm{hi}}$. Show that $p_k$ of @eq:cit-chebyshev-p is the only polynomial of degree at most $k$ with $p(0) = 1$ that has the least maximum of $\lvert p \rvert$ on $[\lambda_{\mathrm{lo}}, \lambda_{\mathrm{hi}}]$.
:::

::: exercise exr:cit-ordering-vector {level=4 source=young1954}
Young called a vector of integers $\gamma$ an ordering vector of $A$ if $a_{ij} \ne 0$ with $i \ne j$ implies $\lvert \gamma_i - \gamma_j \rvert = 1$, and $\gamma_j = \gamma_i - 1$ when $j < i$, $\gamma_j = \gamma_i + 1$ when $j > i$. Show that a matrix with an ordering vector is consistently ordered. Find an ordering vector for the 5-point matrix of an L-shaped region of grid squares in the natural order, and compute $\omega_{\mathrm{opt}}$ for such a region with a program.
:::

::: exercise exr:cit-strict-comparison {level=4 source=varga2000}
Let $A = M_1 - N_1 = M_2 - N_2$ be regular splittings with $A^{-1} > 0$, $N_1 \ne 0$, $N_1 \le N_2$ and $N_1 \ne N_2$. Prove Varga's strict comparison $0 < \rho(M_1^{-1} N_1) < \rho(M_2^{-1} N_2) < 1$. Deduce that line Jacobi is strictly faster than point Jacobi for the 5-point matrix.
:::

::: exercise exr:cit-compute-omega {level=2 compute=true}
Use the package `examples/C3/classical` or your own program. For the model problem with $m = 31$, $b$ the vector of ones and $x_0 = 0$, run SOR for $\omega = 1.70, 1.71, \dots, 1.95$ until the relative residual is at most $10^{-6}$. Which $\omega$ needs the fewest steps? Compare with $\omega_{\mathrm{opt}}$ of @eq:cit-omega-opt and explain the difference.
:::

::: exercise exr:cit-lean-omega {level=2 lean=true}
In Lean with Mathlib, prove that $1 \le 2/(1 + \sqrt{1 - \rho^{2}}) < 2$ for every real $\rho$ with $0 \le \rho < 1$. So $\omega_{\mathrm{opt}}$ lies in the range where SOR can converge.
:::

::: lean exr:cit-lean-omega
:::

## Talk about it

- SOR with $\omega_{\mathrm{opt}}$ needs 94 steps on the $31 \times 31$ grid, and conjugate gradients need fewer with no parameter. Is there a reason left to teach the classical methods?
- The best $\omega$ depends on $\rho_J$, which is rarely known. How would you estimate it while the iteration runs?
- Red-black Gauss-Seidel has the same rate as the natural order but runs in parallel. What does the order cost on a computer with many cores?
- Small project: write a multigrid V-cycle for the model problem with two red-black Gauss-Seidel sweeps as the smoother, and count its steps for $m = 15, 31, 63$.
