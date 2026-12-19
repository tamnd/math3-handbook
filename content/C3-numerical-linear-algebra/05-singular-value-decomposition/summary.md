---
title: Summary
---

- The singular values move by at most $\lVert E \rVert_2$ when $A$ changes by $E$, by Weyl's theorem for the matrix $J(A)$ with the eigenvalues $\pm \sigma_i$. Singular vectors move by about $\lVert E \rVert_2$ divided by a gap (@prop:svdc-jordan-wielandt, @thm:svdc-perturbation, @thm:svdc-mirsky).
- Reflections from both sides reduce $A$ to a bidiagonal $B$ in $4 m n^{2} - \tfrac43 n^{3}$ flops. QR first is cheaper for $m > \tfrac53 n$ (@thm:svdc-golub-kahan, @alg:svdc-bidiagonalize).
- The Golub-Reinsch step is a shifted QR step on $B^{\mathsf T} B$, carried out by rotations that chase a bulge down $B$. With the Wilkinson shift a superdiagonal entry goes to 0 at a cubic rate (@prop:svdc-implicit-shift, @alg:svdc-golub-reinsch, @fig:svdc-convergence).
- The singular values of a bidiagonal matrix have high relative accuracy, and the zero-shift step computes the small ones accurately (@thm:svdc-demmel-kahan).
- The numerical rank counts the $\sigma_i > \tau$. It is well defined when the gap around $\tau$ exceeds the uncertainty. The truncated SVD has the errors $\sigma_{k + 1}$ and $(\sum_{j > k} \sigma_j^{2})^{1/2}$, and a random sample of the range finds it fast (@def:svdc-numerical-rank, @prop:svdc-truncated-error, @prop:svdc-randomized).
- The truncated SVD and Tikhonov regularization filter the naive solution with the factors 0 or 1 and $\sigma^{2} / (\sigma^{2} + \lambda^{2})$. The corner of the L-curve gives $\lambda$ (@thm:svdc-filter, @prop:svdc-tikhonov-stacked, @alg:svdc-tikhonov).
- Total least squares takes $x$ from the last right singular vector of $[A, b]$ when $\sigma_n(A) > \sigma_{n + 1}([A, b])$ (@thm:svdc-tls).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $J(A)$ | the symmetric matrix with the blocks 0, $A$, $A^{\mathsf T}$ and 0 | @sec:svdc-perturbation |
| $B$ | the upper bidiagonal matrix of the Golub-Kahan reduction | @sec:svdc-bidiagonal |
| $d_i$ | the diagonal entry $b_{ii}$ of an upper bidiagonal matrix $B$ | @sec:svdc-bidiagonal |
| $f_i$ | the superdiagonal entry $b_{i, i + 1}$ of an upper bidiagonal matrix $B$ | @sec:svdc-bidiagonal |
| $\mu$ | the shift of a Golub-Reinsch step | @sec:svdc-golub-reinsch |
| $\operatorname{rank}_\tau(A)$ | the numerical rank of $A$ for the tolerance $\tau$ | @sec:svdc-rank |
| $A_k$ | the truncated SVD of rank $k$ of a matrix $A$ | @sec:svdc-rank |
| $\varphi_i$ | the filter factor of the $i$-th singular component | @sec:svdc-regularization |
| $\lambda$ | the regularization parameter of Tikhonov regularization | @sec:svdc-regularization |
| $x_\lambda$ | the Tikhonov solution for the regularization parameter $\lambda$ | @sec:svdc-regularization |
| $x_{\mathrm{TLS}}$ | the total least squares solution | @sec:svdc-tls |
