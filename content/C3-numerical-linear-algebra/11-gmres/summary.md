---
title: Summary
---

- GMRES takes the vector of $x_0 + \mathcal{K}_k(A, r_0)$ with the smallest residual. The Arnoldi relation turns this into a $(k + 1) \times k$ least squares problem with $\tilde{H}_k$ (@eq:gmr-residual). Givens rotations solve it step by step and give $\lVert r_k \rVert = \beta \lvert s_1 \cdots s_k \rvert$ without forming $x_k$ (@prop:gmr-givens-residual).
- The residual is $p_k(A) r_0$ with the best $p_k \in \mathcal{P}_k^0$ (@eq:gmr-minpoly). It does not increase and it reaches 0 by the degree of the minimal polynomial (@prop:gmr-finite).
- For diagonalizable $A$ the residual is bounded by $\kappa(X)$ times a polynomial problem on the eigenvalues (@thm:gmr-diagonalizable). Elman's bound uses the field of values (@thm:gmr-elman), and the pseudospectral bound uses a contour around $\Lambda_\varepsilon(A)$ (@thm:gmr-pseudospectral).
- Every nonincreasing curve of residuals occurs with every set of nonzero real eigenvalues (@thm:gmr-any-curve), so no bound from the eigenvalues only holds for all nonnormal matrices.
- GMRES($m$) keeps the storage at $m + 1$ vectors but can stall, as on the cyclic shift (@prop:gmr-stagnation). FOM is the Galerkin relative of GMRES (@eq:gmr-fom). By the Faber-Manteuffel theorem, optimal methods with short recurrences exist only for special matrices (@thm:gmr-faber-manteuffel).
- MINRES is GMRES for symmetric matrices with the Lanczos process and a three-term update (@alg:gmr-minres). On two intervals around 0 its rate is set by $\kappa^2$, not $\kappa$ (@prop:gmr-minres-intervals).
- BiCG, QMR, CGS and BiCGSTAB use a second Krylov space or polynomial products to keep short recurrences. They give up the minimum and can break down. MGS-GMRES is backward stable (@thm:gmr-mgs-stable).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $r_k$ | the residual $b - A x_k$ of step $k$ | @sec:gmr-algorithm |
| $c_k$ | the cosine of the Givens rotation $G_k$ | @sec:gmr-algorithm |
| $s_k$ | the sine of the Givens rotation $G_k$ | @sec:gmr-algorithm |
| $\gamma_k$ | the last entry of the rotated $\beta e_1$, with $\lVert r_k \rVert = \lvert \gamma_{k + 1} \rvert$ | @sec:gmr-algorithm |
| $R_k$ | the upper triangular matrix of the rotated $\tilde{H}_k$ | @sec:gmr-algorithm |
| $\mathcal{P}_k^0$ | the polynomials of degree at most $k$ with $p(0) = 1$ | @sec:gmr-polynomial |
| $\kappa(X)$ | the condition number of the eigenvector matrix | @sec:gmr-polynomial |
| $W(A)$ | the field of values of $A$ | @sec:gmr-polynomial |
| $\Lambda_\varepsilon(A)$ | the $\varepsilon$-pseudospectrum of $A$ | @sec:gmr-polynomial |
| $C_l$ | the Chebyshev polynomial of degree $l$, written $T_l$ in C1 | @sec:gmr-minres |
| $\tilde{T}_k$ | the $(k + 1) \times k$ tridiagonal matrix of Lanczos or of the biorthogonalization | @sec:gmr-minres |
| $\tilde{r}_0$ | the shadow residual that starts the second Krylov space | @sec:gmr-bicg |
