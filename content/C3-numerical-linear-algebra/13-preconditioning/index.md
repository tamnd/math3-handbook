---
title: Preconditioning
---

@fig:pcd-opening solves the model problem of Chapter 9 on the $63 \times 63$ grid five times. Conjugate gradients take 118 steps. With an incomplete Cholesky factor of $A$ as a preconditioner they take 51, and with two other cheap preconditioners about 35. No change of the Krylov method gives such a gain.

::: figure fig:pcd-opening {fig=c3-pcd-opening width=0.85}
The residual $\lVert r_k \rVert / \lVert b \rVert$ of preconditioned CG on the 5-point system of the $63 \times 63$ grid with $b = (1, \dots, 1)^{\mathsf T}$. Plain CG and Jacobi give the same curve and reach $10^{-8}$ at step 118. IC(0) reaches it at step 51, MIC at 36 and SSOR with the optimal $\omega$ at 34.
:::

C1 introduced the preconditioner and proved that preconditioned CG is CG on a transformed matrix. This chapter asks what makes a preconditioner good and how to build one. We compare the three ways to apply $M$ and the norms that GMRES then minimizes. Spectral equivalence turns a bound on quadratic forms into a bound on $\kappa$. Then come the main families: diagonal scaling, incomplete factorizations, splittings, polynomials, and sparse approximate inverses. For saddle point systems a block preconditioner leaves three eigenvalues. The programs are in `examples/C3/precond/`.

## Goals

After this chapter you can:

- apply a preconditioner on the left, on the right or split, and say which residual each form of GMRES minimizes;
- bound $\kappa(M^{-1} A)$ from quadratic forms, and prove that Jacobi scaling is nearly the best diagonal scaling;
- compute IC(0), ILU(0), ILU($k$) and ILUT, and prove that IC(0) exists for an M-matrix;
- build SSOR, polynomial and sparse approximate inverse preconditioners, and compare their cost;
- precondition a saddle point system so that MINRES ends in three steps.

## Prerequisites

From C1: the [[preconditioner|preconditioner]] and preconditioned CG (@def:itm-preconditioner, @prop:itm-pcg), incomplete Cholesky on the model problem (@fig:itm-preconditioning), and GMRES (@def:itm-gmres). From Chapter 8: the [[matrix-graph|graph of a matrix]] and the fill path theorem (@thm:spm-fill-path). From Chapter 9: [[m-matrix|M-matrices]] (@def:cit-m-matrix, @thm:cit-m-matrix), regular splittings (@thm:cit-regular-splitting) and SSOR (@prop:cit-ssor-split). From Chapter 11: GMRES and MINRES (@alg:gmr-gmres, @alg:gmr-minres). From Chapter 12: CG and its rate (@thm:cgm-lanczos-cg, @cor:cgm-kappa-bound).
