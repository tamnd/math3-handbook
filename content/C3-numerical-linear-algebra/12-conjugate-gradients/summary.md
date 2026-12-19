---
title: Summary
---

- CG takes the vector of $\mathcal{K}_k(A, b)$ with the smallest error in the energy norm $\lVert x \rVert_A$. It is Lanczos with an $L D L^{\mathsf T}$ factorization of $J_k$, and its directions are conjugate (@thm:cgm-lanczos-cg, @prop:cgm-conjugate-directions).
- The error is $p_k(A) e_0$ with the best $p_k \in \mathcal{P}_k^0$ in the weighted norm of @eq:cgm-weighted, so the problem on the eigenvalues bounds it (@eq:cgm-minmax).
- On $[a, b]$ the shifted Chebyshev polynomial solves the min-max problem with the value $1/T_k(\gamma) = 2/(\sigma^{k} + \sigma^{-k})$ (@thm:cgm-chebyshev-minmax, @prop:cgm-cosh-form). This gives the bound $2\sigma^{k}$ and about $\tfrac12 \sqrt{\kappa} \ln(2/\varepsilon)$ steps (@cor:cgm-kappa-bound, @prop:cgm-steps).
- A large outlier costs one step, and a small one costs a few more (@thm:cgm-outlier). Clusters and Ritz values that converge to the extreme eigenvalues make CG faster than the bound (@prop:cgm-cluster).
- In floating point the Lanczos vectors lose orthogonality and CG takes more steps. It behaves as exact CG on a larger matrix with eigenvalues near those of $A$ (@thm:cgm-greenbaum).
- The sum of $\alpha_j \lVert r_j \rVert^{2}$ over $d$ more steps estimates the energy norm of the error from below (@thm:cgm-error-estimate). The residual by itself can mislead by $\sqrt{\kappa}$ (@eq:cgm-stop).
- CGNR, or CGLS, runs CG on the normal equations without forming $A^{\mathsf T} A$, at the rate of $\kappa(A)^{2}$. LSQR uses Golub-Kahan bidiagonalization and gives the same iterates in exact arithmetic (@thm:cgm-lsqr-cgls).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\lVert x \rVert_A$ | the energy norm $\sqrt{x^{\mathsf T} A x}$ | @sec:cgm-derivation |
| $e_k$ | the error $x^{*} - x_k$ of step $k$ | @sec:cgm-derivation |
| $r_k$ | the residual $b - A x_k$ of step $k$ | @sec:cgm-derivation |
| $p_k$ | the search direction of step $k$ | @sec:cgm-derivation |
| $\mathcal{P}_k^0$ | the polynomials of degree at most $k$ with $p(0) = 1$ | @sec:cgm-polynomial |
| $T_k$ | the Chebyshev polynomial of degree $k$ | @sec:cgm-chebyshev |
| $\gamma$ | the point $(b + a)/(b - a)$ outside the interval | @sec:cgm-chebyshev |
| $\sigma$ | the rate $(\sqrt{\kappa} - 1)/(\sqrt{\kappa} + 1)$ | @sec:cgm-chebyshev |
| $\kappa$ | the condition number $\lambda_n/\lambda_1$ | @sec:cgm-chebyshev |
