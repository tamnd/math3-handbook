---
title: Summary
---

- A Z-matrix is an M-matrix (@def:cit-m-matrix) exactly when $A^{-1} \ge 0$, and exactly when $Ax > 0$ for some $x > 0$ (@thm:cit-m-matrix). The 5-point matrix is one, with a positive inverse (@prop:cit-five-point-m).
- A regular splitting (@def:cit-regular-splitting) converges exactly when $A^{-1} \ge 0$, with $\rho(G) = \tau/(1 + \tau)$ (@thm:cit-regular-splitting). A smaller $N$ gives a smaller radius (@prop:cit-comparison).
- For a Z-matrix with a positive diagonal, Jacobi converges exactly when Gauss-Seidel does, and Gauss-Seidel is at least as fast (@thm:cit-stein-rosenberg).
- For a consistently ordered matrix (@def:cit-consistently-ordered), the eigenvalues of SOR and Jacobi satisfy $(\lambda + \omega - 1)^{2} = \lambda \omega^{2} \mu^{2}$ (@thm:cit-young). So $\rho(G_{GS}) = \rho_J^{2}$, and $\omega_{\mathrm{opt}} = 2/(1 + \sqrt{1 - \rho_J^{2}})$ gives $\rho = \omega_{\mathrm{opt}} - 1$ (@thm:cit-best-omega). The red-black order is consistently ordered for every matrix with property A (@prop:cit-red-black).
- Richardson iteration with the best step has the rate $(\kappa - 1)/(\kappa + 1)$ (@prop:cit-richardson-optimal). The Chebyshev iteration (@def:cit-chebyshev-iteration) uses the shifted Chebyshev polynomial and has the rate $(\sqrt{\kappa} - 1)/(\sqrt{\kappa} + 1)$ (@thm:cit-chebyshev-semi).
- SSOR is a symmetric splitting with the eigenvalues of $M^{-1} A$ in $(0, 1]$ (@prop:cit-ssor-split), so Chebyshev acceleration applies. Line methods have twice the gap of point methods. The classical methods leave a smooth error, which multigrid removes.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $A = D - L - U$ | the diagonal, strictly lower and strictly upper parts of $A$ | @sec:cit-opening |
| $G_J$, $G_{GS}$, $G_\omega$ | the iteration matrices of Jacobi, Gauss-Seidel and SOR | @sec:cit-opening |
| $\rho_J$ | the spectral radius of $G_J$ | @sec:cit-opening |
| $B \ge C$, $x > 0$ | entrywise order of matrices and vectors | @sec:cit-m-matrices |
| $J(\alpha)$ | the matrix $\alpha D^{-1} L + \alpha^{-1} D^{-1} U$ | @sec:cit-young |
| $\omega_{\mathrm{opt}}$ | the best SOR parameter | @sec:cit-young |
| $\gamma$, $\sigma$, $\omega_k$ | the step, the shifted zero and the parameters of the Chebyshev iteration | @sec:cit-chebyshev |
