---
title: Summary
---

- The model problem is the five-point discrete Laplacian on an $m \times m$ grid (@def:itm-discrete-laplacian). Its eigenvalues are $\frac{4}{h^{2}} (\sin^{2} \frac{k\pi h}{2} + \sin^{2} \frac{l\pi h}{2})$ with sine eigenvectors, and $\kappa_2 \approx 4/(\pi^{2} h^{2})$ (@prop:itm-laplacian-eigen).
- A splitting $A = M - N$ (@def:itm-splitting) gives the iteration $x_{k + 1} = x_k + M^{-1}(b - A x_k)$, with the error $e_k = G^{k} e_0$, $G = M^{-1} N$. It converges for every start exactly when $\rho(G) < 1$ (@thm:itm-splitting-converges).
- Jacobi ($M = D$, @def:itm-jacobi) converges for strictly diagonally dominant matrices (@thm:itm-jacobi-dominant). Gauss-Seidel ($M = D - L$, @def:itm-gauss-seidel) converges for symmetric positive definite matrices (@prop:itm-gauss-seidel-spd). On the model problem their spectral radii are $\cos \pi h$ and $\cos^{2} \pi h$ (@prop:itm-model-rates), so both need $O(h^{-2})$ steps.
- SOR (@def:itm-sor) moves $\omega$ times the Gauss-Seidel correction. It can converge only for $0 < \omega < 2$ (@prop:itm-kahan-bound), and it does for symmetric positive definite matrices (@thm:itm-ostrowski-reich). For the model problem $\omega_{\mathrm{opt}} = 2/(1 + \sin \pi h)$ gives $\rho \approx 1 - 2\pi h$ (@prop:itm-optimal-omega), so $O(h^{-1})$ steps.
- For symmetric positive definite $A$, solving $Ax = b$ means minimizing $f(x) = \frac{1}{2} x^{\mathsf T} A x - b^{\mathsf T} x$, and $f(y) - f(x^{*}) = \frac{1}{2} \lVert y - x^{*} \rVert_A^{2}$ (@prop:itm-quadratic). Steepest descent (@def:itm-steepest-descent) reduces the A-norm error by $(\kappa - 1)/(\kappa + 1)$ per step (@thm:itm-descent-rate), and it zigzags.
- Conjugate gradients minimize the A-norm error over the Krylov space, so $\lVert e_k \rVert_A \le \min_{p(0) = 1} \max_i \lvert p(\lambda_i) \rvert \, \lVert e_0 \rVert_A$ (@prop:itm-cg-polynomial). They end in $d$ steps for $d$ distinct eigenvalues (@cor:itm-cg-distinct), and the Chebyshev bound $2((\sqrt{\kappa} - 1)/(\sqrt{\kappa} + 1))^{k}$ (@thm:itm-cg-chebyshev) gives about $\frac{1}{2} \sqrt{\kappa} \ln(2/\varepsilon)$ steps.
- A preconditioner $M$ (@def:itm-preconditioner) is a symmetric positive definite matrix that is cheap to invert and makes the eigenvalues of $M^{-1} A$ clustered. Preconditioned conjugate gradients need only solves with $M$ and satisfy the bound with $\kappa(M^{-1} A)$ (@prop:itm-pcg). GMRES (@def:itm-gmres) minimizes the residual over the Krylov space for nonsymmetric systems.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $h$ | the mesh width $1/(m + 1)$ of the model problem | @sec:itm-model |
| $\rho(G)$ | the spectral radius of an iteration matrix | @sec:itm-splitting |
| $\omega$ | the relaxation parameter of SOR | @sec:itm-sor |
| $\lVert v \rVert_A$ | the A-norm $(v^{\mathsf T} A v)^{1/2}$ | @sec:itm-descent |
| $\mathcal{P}_k$ | the polynomials of degree at most $k$ with $p(0) = 1$ | @sec:itm-cg |
