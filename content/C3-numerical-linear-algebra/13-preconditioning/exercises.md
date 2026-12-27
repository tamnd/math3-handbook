---
title: Exercises
---

::: exercise exr:pcd-pcg-hand {level=1}
Let $A = \begin{pmatrix} 4 & 1 \\ 1 & 3 \end{pmatrix}$, $b = (1, 2)^{\mathsf T}$ and $M = \operatorname{diag}(A)$.

1. Run two steps of @alg:pcd-pcg by hand. Show that $\alpha_0 = 19/23$ and $x_2 = (1/11, 7/11)^{\mathsf T}$.
2. Check that $r_0^{\mathsf T} M^{-1} r_1 = 0$, as @prop:pcd-pcg says.
:::

::: exercise exr:pcd-scaling-2x2 {level=1}
Let $A = \begin{pmatrix} 100 & 1 \\ 1 & 1 \end{pmatrix}$. Show that $\kappa(A) \approx 101.03$ and that $\kappa(D^{-1/2} A D^{-1/2}) = 11/9 \approx 1.2222$ for $D = \operatorname{diag}(A)$. What does @thm:pcd-van-der-sluis say about every other diagonal scaling of $A$?
:::

::: exercise exr:pcd-ic0-tridiagonal {level=1}
Show that IC(0) of a symmetric positive definite tridiagonal matrix is its Cholesky factorization. Which positions of the factor can fill?
:::

::: exercise exr:pcd-breakdown {level=1}
Compute IC(0) of the matrix @eq:pcd-breakdown by @alg:pcd-ic0 and confirm the pivots $3$, $5/3$, $3/5$ and $-5$. Check that $(1, \sqrt{2}, 1, 0)^{\mathsf T}$ is an eigenvector of $A$ with the eigenvalue $3 - 2\sqrt{2} > 0$.
:::

::: exercise exr:pcd-three-eigenvalues {level=2}
Let $n = 2$, $m = 1$, $A = I$ and $B = (1, 0)$. Write down $K$, $S$ and $P$ of @thm:pcd-saddle-three, and find the eigenvalues of $P^{-1} K$ directly. Which eigenvector belongs to the eigenvalue 1?
:::

::: exercise exr:pcd-left-right {level=2}
1. Show that if $\lVert M^{-1} r_k \rVert \le \epsilon \lVert M^{-1} b \rVert$, then $\lVert r_k \rVert \le \kappa(M) \, \epsilon \lVert b \rVert$.
2. Let $A = I$, $M = \operatorname{diag}(1, 2)$ and $b = (1, 1)^{\mathsf T}$. Find the first GMRES iterate with left and with right preconditioning, and show that they differ.
:::

::: exercise exr:pcd-neumann {level=2}
Let $A$ be strictly diagonally dominant by rows with a positive diagonal $D$, and $D^{-1/2} A D^{-1/2} = I - B$. Show that $\rho(B) < 1$, so @prop:pcd-neumann applies. For $p_2$, what is the preconditioner in terms of $A$ and $D$?
:::

::: exercise exr:pcd-spai-columns {level=2}
Prove @prop:pcd-spai-columns in your own words. For $A = \operatorname{tridiag}(-1, 2, -1)$ and the pattern of $A$, find $\lvert J_j \rvert$ and $\lvert I_j \rvert$ for an interior column.
:::

::: exercise exr:pcd-split-symmetric {level=2}
Let $A$ and $M = C C^{\mathsf T}$ be symmetric positive definite. Show that $C^{-1} A C^{-\mathsf T}$ is symmetric positive definite, while $M^{-1} A$ is in general not symmetric. Show that $M^{-1} A$ is self-adjoint in the inner product $\langle x, y \rangle_M = x^{\mathsf T} M y$.
:::

::: exercise exr:pcd-ilu1-diagonal {level=2}
For the 5-point matrix of the $m \times m$ grid in the natural order, show that ILU(1) adds to $L$ one diagonal at the offset $m - 1$, with $(m - 1)^{2}$ entries. Check the count $225 - 176 = 49$ of @fig:pcd-ilu-pattern.
:::

::: exercise exr:pcd-equivalence-proof {level=3}
Prove @thm:pcd-equivalence without a factorization of $M$: use the generalized eigenproblem $A x = \lambda M x$ and an $M$-orthonormal basis of eigenvectors.
:::

::: exercise exr:pcd-van-der-sluis {level=3}
Prove @thm:pcd-van-der-sluis. Where does the proof use that $A$ is positive definite, and where that a row has at most $q$ nonzero entries?
:::

::: exercise exr:pcd-meijerink {level=3}
Prove @thm:pcd-meijerink for ILU(0) of a strictly diagonally dominant Z-matrix with a positive diagonal, by showing that every reduced matrix stays strictly diagonally dominant.
:::

::: exercise exr:pcd-saddle-three {level=3}
Prove @thm:pcd-saddle-three. Then let $P = \operatorname{diag}(A, -S)$ instead and show that $P^{-1} K$ has the eigenvalues 1 and $(1 \pm \sqrt{3} i)/2$.
:::

::: exercise exr:pcd-mic-order {level=4 source=gustafsson1978}
Read Gustafsson's analysis of modified incomplete factorizations and outline why the perturbation $c h^{2} \operatorname{diag}(A)$ in @thm:pcd-mic gives $\kappa(M^{-1} A) = O(h^{-1})$. Where does the row sum condition $L U e = A e$ enter?
:::

::: exercise exr:pcd-survey {level=4 source=benzi2002}
Read Benzi's survey of preconditioning techniques. Choose two preconditioners that this chapter does not treat, such as factorized approximate inverses or multilevel ILU, and say for which matrices each is meant.
:::

::: exercise exr:pcd-compute {level=2 compute=true}
Use `examples/C3/precond` or your own program. For the model problem with $m = 15, 31, 63, 127$ and $b$ the vector of ones, count the PCG steps to $10^{-8}$ with no preconditioner, Jacobi, SSOR at $\omega_{\mathrm{opt}}$, IC(0) and MIC. Fit the growth of each count in $h^{-1}$ and compare with @fig:pcd-kappa-h and @prop:cgm-steps.
:::

::: exercise exr:pcd-lean {level=2 lean=true}
In Lean with Mathlib, prove that $\varphi = (1 + \sqrt{5})/2$ satisfies $\varphi^{2} - \varphi - 1 = 0$, so it is an eigenvalue in @thm:pcd-saddle-three. Use `Real.sq_sqrt` and `ring`.
:::

::: lean exr:pcd-lean
:::

## Talk about it

- A preconditioner that halves the steps and doubles the cost of a step gains nothing. How would you measure the gain on your own machine, and what would you report to a colleague?
- @thm:pcd-saddle-three needs the exact Schur complement, which nobody forms. Why is an ideal result like this still worth knowing?
