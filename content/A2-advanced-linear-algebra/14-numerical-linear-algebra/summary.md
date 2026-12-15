---
title: Summary
---

- Every real operation in floating point is exact up to a relative error at most $u = \varepsilon_{\mathrm{mach}} / 2$ (@def:nla-machine-epsilon, @eq:nla-model). Products of $n$ such factors give the constant $\gamma_n = nu / (1 - nu)$ (@lem:nla-gamma), and an inner product has the error $\gamma_n \sum \lvert x_i y_i \rvert$ (@prop:nla-dot).
- An algorithm is backward stable if its answer is the exact answer for data within a small relative distance of the true data (@def:nla-backward-stable). Then the forward error is at most about $\kappa$ times the backward error (@eq:nla-rule).
- Householder QR is backward stable (@prop:nla-householder-stable). Elimination with partial pivoting is backward stable up to the growth factor $\rho_n \le 2^{n - 1}$, which is small in practice (@prop:nla-growth).
- Every square matrix is orthogonally similar to an upper Hessenberg matrix (@thm:nla-hessenberg), and a QR step with a shift keeps this form and the eigenvalues (@thm:nla-qr-step).
- The QR algorithm is the power method and inverse iteration at once. With the Wilkinson shift the last subdiagonal entry tends to 0 fast, and about two steps per eigenvalue suffice (@alg:nla-qr).
- The Arnoldi method builds an orthonormal basis of the Krylov subspace $\mathcal{K}_k(A, b)$ and the Hessenberg matrix $H_k = Q_k^{\mathsf T} A Q_k$ (@def:nla-krylov-subspace, @prop:nla-arnoldi). For a symmetric $A$ it becomes the three-term Lanczos recurrence (@eq:nla-lanczos), whose Ritz values find the extreme eigenvalues first.
- Conjugate gradients minimize the $A$-norm of the error over $\mathcal{K}_k(A, b)$ (@thm:nla-cg-optimal), and the error falls at least like $\bigl((\sqrt{\kappa} - 1)/(\sqrt{\kappa} + 1)\bigr)^k$ (@eq:nla-cg-bound).
- A random sample of $\ell \ge \operatorname{rank} A$ vectors spans the range of $A$ with probability 1 (@prop:nla-range-exact). With a few extra samples the error is close to $\sigma_{k + 1}$ (@eq:nla-halko), and power steps make it closer.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\varepsilon_{\mathrm{mach}}$ | machine epsilon, the distance from 1 to the next floating point number | @sec:nla-floating-point |
| $\mathcal{K}_{k}(A, b)$ | the Krylov subspace spanned by $b, Ab, \dots, A^{k - 1} b$ | @sec:nla-krylov |
