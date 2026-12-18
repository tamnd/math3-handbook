---
title: GMRES and its relatives
---

@fig:gmr-opening shows GMRES on three matrices with the same eigenvalues. It converges in 14 steps, in 33 steps, or not at all in 60. This chapter explains why.

::: figure fig:gmr-opening {fig=c3-gmr-opening width=0.85}
The relative residual $\lVert r_k \rVert / \lVert r_0 \rVert$ of GMRES on $A_\beta x = b$ for $\beta = 0$, $1$ and $2$. The three matrices have the same eigenvalues.
:::

C1 defined GMRES as the Krylov method with the smallest residual. Here we build it from the Arnoldi relation and Givens rotations, so that each step costs one product and knows its residual. We read GMRES as a problem of polynomial approximation and bound it by the eigenvalues, the field of values and the pseudospectra. A theorem of Greenbaum, Pták and Strakoš shows that for a nonnormal matrix the eigenvalues by themselves say nothing. Restarts limit the cost, and the Faber-Manteuffel theorem shows why short recurrences need special matrices. MINRES is the symmetric case, and BiCG, QMR and BiCGSTAB trade the minimum for a short recurrence. The programs are in `examples/C3/gmres/`.

## Goals

After this chapter you can:

- run GMRES with Givens rotations and read the residual from the sines at each step;
- bound the GMRES residual by the eigenvalues and $\kappa(X)$, by the field of values, and by the pseudospectra;
- explain why no bound from the eigenvalues only holds for every matrix;
- choose the restart length, and state when an optimal method with a short recurrence exists;
- derive MINRES and bound it on two intervals;
- compare BiCG, QMR, BiCGSTAB and GMRES, and choose among them.

## Prerequisites

From C1: [[gmres-method|GMRES]] (@def:itm-gmres), conjugate gradients and its polynomial form (@prop:itm-cg-polynomial, @thm:itm-cg-chebyshev), the Chebyshev polynomials (@def:bap-chebyshev-t, @eq:bap-chebyshev-outside), and [[preconditioner|preconditioners]]. From A2: the [[krylov-subspace|Krylov subspace]] (@def:nla-krylov-subspace). From Chapter 10: the Arnoldi process and relation (@alg:arn-arnoldi, @thm:arn-arnoldi-relation) and the Lanczos process (@def:arn-lanczos). From A1: QR by reflections and Givens rotations (@alg:householder-qr).
