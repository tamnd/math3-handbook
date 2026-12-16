---
title: Summary
---

- Elimination computes $PA = LU$ in $\frac{2}{3} n^{3}$ flops, and each solve with the factors costs $2n^{2}$ (@prop:dls-flops). Forward and back substitution (@def:dls-forward-substitution) are backward stable entry by entry, with $\lvert \Delta L \rvert \le \gamma_n \lvert L \rvert$ (@thm:dls-triangular-backward). Never form $A^{-1}$ to solve a system.
- Partial pivoting makes every multiplier at most 1 in size. The pivot growth factor $\rho_n$ (@def:dls-growth-factor) can still be $2^{n - 1}$ (@prop:dls-growth-bound), but for random matrices it grows like about $\sqrt{n}$. Complete pivoting has a much smaller worst case and is rarely needed.
- Wilkinson's theorem: the computed solution solves $(A + \Delta A)\hat{x} = b$ with $\lvert \Delta A \rvert \le \gamma_{3n} P^{\mathsf T} \lvert \hat{L} \rvert \lvert \hat{U} \rvert$ (@thm:dls-wilkinson), and in norms $\lVert \Delta A \rVert_\infty \le \gamma_{3n} n^{2} \rho_n \lVert A \rVert_\infty$ (@cor:dls-normwise). The forward error is then about $\kappa(A)$ times the backward error. A small residual does not prove a small error.
- Iterative refinement (@def:dls-refinement) converges when $\kappa(A)$ times the backward error is below $\frac{1}{2}$, to a limit set by the accuracy of the residual (@thm:dls-refinement). With the residual in twice the precision it gives the solution to working precision.
- Cholesky needs no pivoting and has a backward error bounded by $\gamma_{n + 1} \sqrt{a_{ii} a_{jj}}$ up to a factor near 1 (@thm:dls-cholesky-stable). LU keeps the band of a band matrix (@def:dls-band, @prop:dls-band-lu), and a strictly diagonally dominant matrix needs no pivoting and has $\rho_n \le 2$ (@def:dls-diagonally-dominant, @thm:dls-diagonal-dominance). The Thomas algorithm solves a tridiagonal system in $8n - 7$ flops (@prop:dls-thomas).
- A sparse matrix is stored by its nonzeros, for example in compressed rows. Elimination creates fill-in (@def:dls-fill-in): on the graph of the matrix, eliminating a vertex joins all its neighbours (@prop:dls-graph-elimination). The order of the unknowns decides the fill, and the minimum degree order reduces it.
- The normal equations square the condition number (@prop:dls-normal-equations-condition) and can fail for matrices of full rank. Householder QR is backward stable and gives an error of about $\kappa_2(A) u$ when the residual is small.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\rho_{n}$ | the pivot growth factor of elimination on a matrix of order $n$ | @sec:dls-pivoting |
| $\gamma_{n}$ | the constant $nu/(1 - nu)$ that bounds a product of $n$ rounding factors | @sec:dls-lu |
| $\kappa(A)$ | the condition number of an invertible matrix | @sec:dls-backward |
