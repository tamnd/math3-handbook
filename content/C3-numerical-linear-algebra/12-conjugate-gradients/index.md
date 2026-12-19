---
title: Conjugate gradients and the Chebyshev bound
---

@fig:cgm-opening shows conjugate gradients on the model problem of Chapter 9 for three grids. At every step the error lies under the bound $2\sigma^k$ of C1, and after a while it falls faster than the bound. This chapter proves that the bound is the best one that the condition number can give, and explains why the method still beats it.

::: figure fig:cgm-opening {fig=c3-cgm-opening width=0.85}
The energy norm of the error of CG, divided by its first value, on the 5-point system of the $m \times m$ grid for $m = 15$, $31$ and $63$ (solid), with the bounds $2/(\sigma^k + \sigma^{-k})$ of @cor:cgm-kappa-bound (dashed). The errors reach $10^{-6}$ at steps 42, 83 and 166, and the bounds $2\sigma^k$ at steps 74, 148 and 296.
:::

C1 stated conjugate gradients with their first error bound, and A2 proved that they minimize the error in the energy norm. Here we derive the method from the Lanczos process of Chapter 10. We prove the Chebyshev min-max theorem with its best constant and its unique minimizer, and we turn it into a count of steps. Then we look at what the bound does not see: outliers, clusters, the superlinear phase, and the effect of rounding. The last section solves least squares problems with CGLS and LSQR. The programs are in `examples/C3/cg/`.

## Goals

After this chapter you can:

- derive CG from the Lanczos process and an $L D L^{\mathsf T}$ factorization, and explain why its directions are conjugate;
- prove that the scaled Chebyshev polynomial solves the min-max problem on an interval, and derive the bound $2 / (\sigma^k + \sigma^{-k})$;
- predict the number of steps from $\kappa$, and say how outliers and clusters change it;
- explain why CG in floating point needs more steps, and estimate the error during the run;
- solve least squares problems by CGLS and LSQR, and state their rate.

## Prerequisites

From C1: [[conjugate-gradient|conjugate gradients]] and their polynomial form (@prop:itm-cg-polynomial, @cor:itm-cg-distinct, @thm:itm-cg-chebyshev), steepest descent (@sec:itm-descent), and the Chebyshev polynomials (@def:bap-chebyshev-t, @eq:bap-chebyshev-outside). From A2: the [[krylov-subspace|Krylov subspace]] and the optimality of CG (@def:nla-krylov-subspace, @thm:nla-cg-optimal). From Chapter 9: the model problem (@sec:cit-opening) and Chebyshev acceleration (@thm:cit-chebyshev-semi). From Chapter 10: the [[lanczos-iteration|Lanczos process]] (@def:arn-lanczos), Ritz values (@def:arn-ritz) and Paige's theorem (@thm:arn-paige). From Chapter 5: [[golub-kahan-bidiagonalization|Golub-Kahan bidiagonalization]] (@thm:svdc-golub-kahan).
