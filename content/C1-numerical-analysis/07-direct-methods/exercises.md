---
title: Exercises
---

::: exercise exr:dls-lu-3x3 {level=1}
Let $A = \begin{pmatrix} 2 & 1 & 1 \\ 4 & 3 & 3 \\ 8 & 7 & 9 \end{pmatrix}$.

1. Compute $PA = LU$ with partial pivoting. Write $P$, $L$ and $U$.
2. Check that every entry of $L$ has size at most 1.
3. Use the factors to solve $Ax = (4, 10, 24)^{\mathsf T}$.
:::

::: exercise exr:dls-forward-cost {level=1}
1. Count the flops of forward substitution for a lower triangular $L$ of order $n$. Show that the count is $n^{2}$.
2. How does the count change when $L$ has ones on the diagonal, as the factor of elimination has?
:::

::: exercise exr:dls-thomas-4 {level=1}
Solve the system with the tridiagonal matrix of order 4 with rows $(-1, 2, -1)$ and the right side $d = (1, 0, 0, 1)^{\mathsf T}$ by the Thomas algorithm. Write all the $m_i$, $u_i$ and $y_i$, and check your solution.
:::

::: exercise exr:dls-growth-given {level=1}
1. Compute the growth factor of elimination without pivoting and with partial pivoting for $\begin{pmatrix} 0.1 & 1 \\ 1 & 1 \end{pmatrix}$.
2. Compute the growth factor of partial pivoting for $\begin{pmatrix} 1 & 2 \\ 1 & -2 \end{pmatrix}$.
:::

::: exercise exr:dls-no-pivot-fails {level=2}
1. Show that the invertible matrix $\begin{pmatrix} 0 & 1 \\ 1 & 1 \end{pmatrix}$ has no factorization $A = LU$ with $L$ unit lower triangular and $U$ upper triangular.
2. For $A_\epsilon = \begin{pmatrix} \epsilon & 1 \\ 1 & 1 \end{pmatrix}$ and $b = (1, 2)^{\mathsf T}$, follow elimination without pivoting in floating point and show that the computed $x_1$ is 0 whenever $\epsilon \le u/4$ is a power of 2. What does the program compute for $\epsilon = u/2$?
3. Compute $\kappa_\infty(A_\epsilon)$, and explain why the failure belongs to the algorithm, not to the problem.
:::

::: exercise exr:dls-wilkinson-growth {level=2}
1. Write $W_4$ and carry out elimination with partial pivoting by hand. Check that no rows are exchanged and that the last column of $U$ is $(1, 2, 4, 8)^{\mathsf T}$.
2. Show that for $W_n$ the factor $L$ has $-1$ everywhere below the diagonal.
:::

::: exercise exr:dls-dominance-columns {level=2}
Let $A$ be strictly diagonally dominant by columns.

1. Show that partial pivoting makes no exchange at the first step.
2. Show that the remaining block is again strictly diagonally dominant by columns. Use @thm:dls-diagonal-dominance for $A^{\mathsf T}$, and the fact that the remaining block of $A^{\mathsf T}$ is the transpose of the remaining block of $A$.
3. Conclude that partial pivoting makes no exchanges at all.
:::

::: exercise exr:dls-band-pivot {level=2}
1. Prove part 2 of @prop:dls-band-lu by induction: under partial pivoting, row $i$ of each remaining block has nonzeros only in the columns up to $i + p + q$.
2. Factor $A = \begin{pmatrix} 1 & 1 & 0 \\ 2 & 1 & 1 \\ 0 & 1 & 1 \end{pmatrix}$ with partial pivoting, and check that $U$ has upper bandwidth $2 = p + q$.
:::

::: exercise exr:dls-triangular-2 {level=2}
For $L = \begin{pmatrix} l_{11} & 0 \\ l_{21} & l_{22} \end{pmatrix}$, write the computed $\hat{y}_1$ and $\hat{y}_2$ of forward substitution with the rounding errors $\delta_i$ of the standard model. Find $\Delta L$ explicitly with $(L + \Delta L) \hat{y} = b$, and check that $\lvert \Delta L \rvert \le \gamma_2 \lvert L \rvert$.
:::

::: exercise exr:dls-inverse-cost {level=2}
To compute $A^{-1}$, factor $PA = LU$ and solve $LUx_j = Pe_j$ for $j = 1, \dots, n$.

1. Show that forward substitution with $Pe_j$ needs only the rows below the position of the one, and that all $n$ forward substitutions together cost about $\frac{1}{3} n^{3}$ flops.
2. Show that the total cost is about $2n^{3}$ flops, three times the cost of the factorization.
3. Compare the cost of solving $Ax = b$ for $k$ right sides by the factors and by $A^{-1}$.
:::

::: exercise exr:dls-cholesky-solve {level=3}
Let $\hat{L}$ be the computed Cholesky factor of a positive definite $A$, and let $\hat{x}$ be computed by forward substitution with $\hat{L}$ and back substitution with $\hat{L}^{\mathsf T}$.

1. Show that $\gamma_a + \gamma_b + \gamma_a \gamma_b \le \gamma_{a + b}$ and $\gamma_a + \gamma_b \le \gamma_{a + b}$.
2. Show that $(A + \Delta A) \hat{x} = b$ with $\lvert \Delta A \rvert \le \gamma_{3n + 1} \lvert \hat{L} \rvert \lvert \hat{L} \rvert^{\mathsf T}$.
3. Deduce a bound for $\lvert \Delta a_{ij} \rvert$ in terms of $\sqrt{a_{ii} a_{jj}}$, as in @thm:dls-cholesky-stable.
:::

::: exercise exr:dls-cholesky-positive {level=3}
Let $A$ be symmetric positive definite.

1. Show that $a_{11} > 0$ and that the remaining block $a'_{ij} = a_{ij} - a_{i1} a_{1j} / a_{11}$ is again symmetric positive definite.
2. Show that $a'_{ii} \le a_{ii}$, and that $\lvert a_{ij} \rvert \le \sqrt{a_{ii} a_{jj}}$ for any positive definite matrix.
3. Conclude that elimination without pivoting runs to the end in exact arithmetic with positive pivots, and that $\rho_n \le 1$.
:::

::: exercise exr:dls-arrow-fill {level=3}
Let $A$ be the arrow matrix of order $n$ with nonzeros on the diagonal and in the first row and column, and suppose that no cancellation occurs.

1. Show that elimination without pivoting fills every zero of $A$, so the fill-in has $(n - 1)(n - 2)$ entries.
2. Show that after reversing the order of the unknowns and the equations there is no fill.
3. Compare the costs of the two factorizations.
4. Use @prop:dls-graph-elimination to explain both results on the graph of $A$, which is a star.
:::

::: exercise exr:dls-lauchli {level=3}
Let $A$ be the Läuchli matrix of @sec:dls-least-squares with $\epsilon > 0$.

1. Find the eigenvalues of $A^{\mathsf T} A$, and show that $\kappa_2(A) = \sqrt{2 + \epsilon^{2}}/\epsilon$.
2. Show that $Ax = b$ with $b = (2, \epsilon, \epsilon)^{\mathsf T}$ has the exact solution $x = (1, 1)^{\mathsf T}$ with zero residual.
3. Show that the computed $A^{\mathsf T} A$ is singular for $\epsilon \le 2^{-27}$, and that for $\epsilon = 10^{-6}$ the normal equations can be expected to give only about 4 correct digits.
:::

::: exercise exr:dls-complete-growth {level=4 source=wilkinson1961}
Read Wilkinson's derivation of the growth bound for complete pivoting. It writes the pivots $p_k$ in terms of the determinants of the remaining blocks and applies Hadamard's inequality to each block. Reproduce the argument, derive the bound of @sec:dls-pivoting, and compute it for $n = 10$, $100$ and $1{,}000$. Explain why this bound grows more slowly than $2^{cn}$ for every $c > 0$.
:::

::: exercise exr:dls-mixed-refinement {level=4 source=higham2002}
Read the analysis of iterative refinement in mixed precision in Chapter 12 of Higham. Write a Go program that factors $A$ in single precision (`float32`), computes the residuals in double precision and solves for the corrections with the single precision factors. Test it on matrices of order 100 with $\kappa_2(A) = 10^{2}, 10^{4}, 10^{6}$ and $10^{8}$, and compare the observed limit and speed of convergence with @thm:dls-refinement.
:::

::: exercise exr:dls-compute-growth {level=2 compute=true}
Use the function `Growth` of the package `linsys` to measure the growth factor of partial pivoting for random matrices with independent standard normal entries.

1. Take 20 matrices of each order $n = 10, 50, 100, 200$ and $500$, and print the mean and the largest growth factor for each $n$.
2. Fit $\rho_n \approx c n^{\alpha}$ to the means by least squares on the logarithms, and compare $\alpha$ with @fig:dls-growth.
3. Compare the largest observed growth factor for $n = 500$ with the bound $2^{499}$.
:::

## Talk about it

- A friend says: "My program checks $\lVert b - A\hat{x} \rVert$ after every solve, and it is always tiny, so the solutions are correct." What would you answer, and what would you add to the program?
- Partial pivoting has the growth bound $2^{n - 1}$, which is useless for $n = 100$, yet every library uses it. Is this good engineering or luck? What would convince you either way?
- When would you choose the normal equations over Householder QR for a least squares problem, and what would you check first?
- Small project: write a sparse Cholesky program for the five-point Laplacian on an $m \times m$ grid. It should store only the lower triangle, find the pattern of $L$ by elimination on the graph, and then compute $L$ numerically. Compare the fill and the time for the natural order, the minimum degree order and an order that numbers a middle row of the grid last, for $m = 20, 40$ and $80$.
