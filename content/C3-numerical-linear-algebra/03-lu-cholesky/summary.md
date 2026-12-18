---
title: Summary
---

- Partial pivoting on the matrix $W_n$ gives the growth factor $\rho_n = 2^{n - 1}$ although $\kappa_\infty(W_n) = n$, and for $n = 60$ the computed solution in double precision has six wrong entries (@thm:luc-wilkinson-matrix, @fig:luc-wilkinson-solve). Such matrices are rare in practice.
- LU is a sequence of updates of rank one (@eq:luc-outer). A blocked algorithm does most of its flops in matrix products of blocks, which are level 3 BLAS and move $O(1/n)$ numbers per flop instead of $O(1)$ (@def:luc-blocked, @eq:luc-blocked, @def:luc-blas, @prop:luc-blas-ratio).
- Complete pivoting has the bound $f(n)$ of @eq:luc-complete-bound, rook pivoting has $\rho_n \le 1.5 \, n^{\frac{3}{4} \ln n}$, and partial pivoting has $2^{n - 1}$ (@def:luc-rook, @prop:luc-growth-order). On random matrices the growth is much smaller, and it orders the strategies as partial, rook, complete (@fig:luc-growth-random).
- The Schur complement $S = A_{22} - A_{21} A_{11}^{-1} A_{12}$ is the active block after $k$ steps of elimination. It gives $\det A = \det A_{11} \det S$, and it keeps positive definiteness and strict diagonal dominance (@def:luc-schur-complement, @prop:luc-schur-det, @thm:luc-schur-spd, @prop:luc-dominance-kept).
- A symmetric indefinite matrix has the factorization $P A P^{\mathsf T} = L D L^{\mathsf T}$ with blocks of order 1 and 2 in $D$. Bunch-Kaufman pivoting chooses them with the constant $\alpha = (1 + \sqrt{17})/8$, searches at most two columns at each step, and has $\rho_n \le 2.57^{n - 1}$ (@def:luc-ldlt, @def:luc-bunch-kaufman, @eq:luc-alpha, @thm:luc-bunch-kaufman-growth).
- A condition estimator gives a lower bound for $\lVert A^{-1} \rVert$ in $O(n^{2})$ operations once $A$ is factored. Hager's method climbs a convex function over the unit ball of the 1-norm and is often exact (@def:luc-condition-estimator, @alg:luc-hager, @thm:luc-hager).
- Iterative refinement with LU factors in the precision $u_f$ and residuals in the precision $u$ converges when $u_f \kappa(A)$ is well below 1, and it reaches the accuracy of a backward stable solve in the precision $u$ (@alg:luc-mixed-refinement, @thm:luc-mixed-refinement, @fig:luc-refinement).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $W_n$ | the matrix of order $n$ with 1 on the diagonal and in the last column, $-1$ below the diagonal and 0 elsewhere | @sec:luc-opening |
| $b$ | the block size of a blocked algorithm | @sec:luc-lu |
| $f(n)$ | the bound of Wilkinson for the growth factor of complete pivoting | @sec:luc-pivoting |
| $S$ | the Schur complement $A_{22} - A_{21} A_{11}^{-1} A_{12}$ of the block $A_{11}$ | @sec:luc-schur |
| $\alpha$ | the constant $(1 + \sqrt{17})/8 \approx 0.6404$ of Bunch-Kaufman pivoting | @sec:luc-symmetric |
| $\lambda$, $\sigma$ | the largest entries off the diagonal in column $k$ and in column $r$ of the active block, in Bunch-Kaufman pivoting | @sec:luc-symmetric |
| $\gamma$ | the estimate of $\lVert B \rVert_1$ in Hager's method | @sec:luc-estimate |
| $u_f$ | the unit roundoff of the precision in which the factors are computed | @sec:luc-refinement |
| $\eta$, $\varphi$, $\psi$ | the bounds on the errors of the solve, the residual and the update in one step of refinement | @sec:luc-refinement |
