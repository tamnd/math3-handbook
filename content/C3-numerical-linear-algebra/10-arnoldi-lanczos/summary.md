---
title: Summary
---

- The Arnoldi process (@alg:arn-arnoldi) builds an orthonormal basis $V_k$ of $\mathcal{K}_k(A, v)$ with $A V_k = V_{k + 1} \tilde{H}_k$ and $H_k = V_k^{\mathsf T} A V_k$ upper Hessenberg (@thm:arn-arnoldi-relation). It stops exactly when $\mathcal{K}_k$ is invariant, and then the eigenvalues of $H_k$ are eigenvalues of $A$ (@prop:arn-breakdown). Step $j$ costs one product and about $4 n j$ flops.
- The Rayleigh-Ritz procedure (@def:arn-ritz) takes the eigenpairs of $H_k$ as approximations. The residual of a Ritz pair is $\lvert h_{k + 1, k} \rvert \lvert e_k^{\mathsf T} s \rvert$, known without the Ritz vector (@prop:arn-residual). The characteristic polynomial of $H_k$ is the monic polynomial smallest on $v_1$ (@thm:arn-minimal).
- For symmetric $A$, $H_k$ is the tridiagonal $T_k$, and the three-term recurrence of the Lanczos process (@def:arn-lanczos) costs a fixed amount per step. The Lanczos vectors are orthogonal polynomials in $A$, and $T_k$ gives the Gauss rule of the spectral measure (@thm:arn-gauss-quadrature). The Ritz values interlace (@prop:arn-ritz-interlace).
- The largest Ritz value converges at a rate set by $\gamma = (\lambda_1 - \lambda_2)/(\lambda_2 - \lambda_n)$, with the Chebyshev polynomial $T_{k - 1}(1 + 2 \gamma)$ in the bound (@thm:arn-kaniel-paige). For small $\gamma$ the factor per step is about $1 - 4 \sqrt{\gamma}$, while the power method has $(\lambda_2 / \lambda_1)^{2}$ for positive definite $A$.
- In floating point the Lanczos vectors lose orthogonality as soon as a Ritz pair converges, by Paige's relation @eq:arn-paige (@thm:arn-paige). The result is ghost eigenvalues, which full, selective or partial reorthogonalization remove.
- An implicit restart applies the filter $\psi(A)$ with the unwanted Ritz values as roots by shifted QR steps on $H_m$, with no products (@thm:arn-implicit-restart). Shift-invert (@prop:arn-shift-invert) turns eigenvalues near $\sigma$ into the ends of the spectrum. Golub-Kahan-Lanczos bidiagonalization (@def:arn-golub-kahan-lanczos) is Lanczos for $A^{\mathsf T} A$ with $T_k = B_k^{\mathsf T} B_k$, and it gives singular values.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathcal{K}_k(A, v)$ | the Krylov subspace spanned by $v, A v, \dots, A^{k - 1} v$ | @sec:arn-arnoldi |
| $V_k$ | the matrix of the orthonormal vectors $v_1, \dots, v_k$ | @sec:arn-arnoldi |
| $\tilde{H}_k$ | the $(k + 1) \times k$ upper Hessenberg matrix of @eq:arn-arnoldi | @sec:arn-arnoldi |
| $H_k$ | the $k \times k$ upper Hessenberg matrix $V_k^{\mathsf T} A V_k$ | @sec:arn-arnoldi |
| $\theta_i$ | a Ritz value, an eigenvalue of $H_k$ or $T_k$ | @sec:arn-ritz |
| $T_k$ | the Lanczos matrix, symmetric tridiagonal with the $\alpha_j$ and $\beta_j$ | @sec:arn-lanczos |
| $B_k$ | the upper bidiagonal matrix of Golub-Kahan-Lanczos bidiagonalization | @sec:arn-restart |
