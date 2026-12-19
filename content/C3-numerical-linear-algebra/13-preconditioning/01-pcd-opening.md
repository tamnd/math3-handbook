---
title: The same problem, many times faster
---

The model problem of @sec:cit-opening on the $63 \times 63$ grid has $n = 3969$ unknowns, and its 5-point matrix $A$ has $\kappa = 1659.4$. By @cor:cgm-kappa-bound, CG needs a number of steps that grows like $\sqrt{\kappa}$, and @fig:pcd-opening shows 118 steps to reduce the residual by $10^{8}$.

A **preconditioner** is a symmetric positive definite $M$ with two properties (@def:itm-preconditioner, recalled from C1). A solve $M z = r$ is cheap, and $M^{-1} A$ is closer to the identity than $A$ is. Preconditioned CG (@prop:itm-pcg, recalled) needs one solve with $M$ in each step. Its rate is governed by $\kappa(M^{-1} A)$ in place of $\kappa(A)$. The figure tries five choices of $M$.

- $M = I$ is plain CG.
- $M = \operatorname{diag}(A)$ is the Jacobi preconditioner. Here the diagonal is $4I$, so the iterates do not change (@pit:itm-jacobi-constant).
- $M = L U$ from incomplete Cholesky, IC(0), keeps the pattern of $A$ in its factor and drops all fill (@sec:pcd-incomplete). It needs 51 steps.
- The modified form MIC moves the dropped fill onto the diagonal. It needs 36 steps.
- SSOR with the SOR optimum $\omega = 2/(1 + \sin \pi h) = 1.9065$ of @eq:cit-omega-opt uses the triangles of $A$ (@sec:pcd-splitting). It needs 34 steps.

Each of the last three costs two triangular solves per step, about as much as one product with $A$. So the work of a step at most doubles, while the number of steps falls by a factor between 2.3 and 3.5.

Why does it work? @fig:pcd-spectra compares the eigenvalues of $A$ and of $M^{-1} A$ for IC(0) on the $15 \times 15$ grid. The 225 eigenvalues of $A$ spread from 0.0769 to 7.923, so $\kappa = 103.1$. Those of $M^{-1} A$ lie in $[0.1202, 1.1976]$, so $\kappa = 9.96$, and 182 of them exceed 0.9. By @prop:cgm-cluster a cluster with a few outliers costs CG little.

::: figure fig:pcd-spectra {fig=c3-pcd-spectra width=0.85}
The eigenvalues of the 5-point matrix $A$ of the $15 \times 15$ grid (top) and of $M^{-1} A$ for the IC(0) factor $M$ (bottom), on a log scale. The first lie in $[0.0769, 7.923]$; the second lie in $[0.1202, 1.1976]$, and 218 of the 225 lie in $(0.5, 1.5)$.
:::

A preconditioner does not have to be symmetric, and the Krylov method does not have to be CG. @sec:pcd-forms puts $M$ on the left, on the right, or on both sides, and shows what GMRES minimizes in each case. @sec:pcd-equivalence bounds $\kappa(M^{-1} A)$ through quadratic forms and treats diagonal scaling. @sec:pcd-incomplete builds incomplete factorizations, and @sec:pcd-splitting builds preconditioners from splittings, polynomials and least squares. @sec:pcd-saddle preconditions saddle point systems, and @sec:pcd-next surveys what lies beyond.

::: check chk:pcd-opening
1. Why does the Jacobi preconditioner not change CG on the model problem?
2. From $\kappa = 103.1$ and $\kappa = 9.96$, by what factor does @prop:cgm-steps predict that IC(0) reduces the steps?
3. Why is $M = A$ a useless preconditioner, although $M^{-1} A = I$?
:::
