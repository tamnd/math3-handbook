---
title: Summary
---

- For $A$ self-adjoint and bounded below, the min-max values $\mu_k(A)$ are the eigenvalues below $\Sigma = \inf \sigma_{ess}(A)$ in order, then $\Sigma$ (@thm:mmax-min-max). A form core gives the same values (@prop:mmax-core).
- A larger form gives larger min-max values (@cor:mmax-monotone). $N(\lambda, A)$ is the largest dimension of a subspace where the form stays below $\lambda$ (@lem:mmax-glazman).
- Dirichlet cuts raise eigenvalues and Neumann cuts lower them, so boxes bracket the counting function (@thm:mmax-bracketing).
- Ritz values bound the $\mu_k(A)$ above (@prop:mmax-ritz); Temple's inequality bounds $\mu_1(A)$ below from a residual and a lower bound for $\mu_2(A)$ (@thm:mmax-temple).
- Hydrogen has infinitely many bound states (@thm:mmax-coulomb-infinite). In one dimension a weak well $\lambda V$ with $\int V < 0$ binds, with energy $-(\lambda^2/4)(\int V)^2 + O(\lambda^3)$ (@prop:mmax-weak-coupling); in three dimensions weak wells do not bind.
- Jacobi rotations give Ritz values, and Hermite residuals give Temple's bound for $-d^2/dx^2 + x^4$ (@alg:mmax-ritz, @alg:mmax-temple).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mu_k(A)$ | the $k$-th min-max value of $A$ | @sec:mmax-principle |
| $\Sigma$ | the bottom of the essential spectrum of $A$ | @sec:mmax-principle |
| $N(\lambda, A)$ | the eigenvalue counting function of $A$ | @sec:mmax-consequences |
| $N_D(\lambda)$ | the sum of the Dirichlet counting functions of the boxes | @sec:mmax-bracketing |
| $N_N(\lambda)$ | the sum of the Neumann counting functions of the boxes | @sec:mmax-bracketing |
