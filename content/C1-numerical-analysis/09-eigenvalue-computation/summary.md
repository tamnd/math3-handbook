---
title: Summary
---

- A simple eigenvalue has the condition number $\kappa(\lambda) = \lVert y \rVert \lVert x \rVert / \lvert y^{*} x \rvert$ (@def:evc-eigenvalue-condition), and a change $E$ moves it by $y^{*} E x / y^{*} x + O(\lVert E \rVert^{2})$ (@prop:evc-condition-first-order). For normal matrices $\kappa = 1$. A Jordan block of size $n$ turns a change $\varepsilon$ into a move of order $\varepsilon^{1/n}$ (@prop:evc-jordan-perturbation).
- The power method converges to the dominant eigenvector at the rate $\lvert \lambda_2 / \lambda_1 \rvert$ (@thm:evc-power-rate). For a symmetric matrix the Rayleigh quotient has the error $(\lambda_{\max} - \lambda_{\min}) \sin^{2} \theta$, so it converges at the square of that rate (@thm:evc-rayleigh-symmetric).
- Inverse iteration with the shift $\sigma$ converges at the rate $\lvert \lambda_j - \sigma \rvert / \lvert \lambda_k - \sigma \rvert$ (@prop:evc-inverse-rate), and the nearly singular solve is harmless. The Rayleigh quotient iteration converges cubically for symmetric matrices (@thm:evc-rqi-cubic).
- The QR algorithm is simultaneous iteration on the identity: $A^{k} = \bar Q_k \bar R_k$ and $A_k = \bar Q_k^{\mathsf T} A \bar Q_k$ (@thm:evc-qr-simultaneous). On the Hessenberg form, with deflation and the Wilkinson shift (@def:evc-wilkinson-shift), it needs a few steps per eigenvalue, about $10 n^{3}$ flops for all of them.
- For a symmetric tridiagonal matrix the Sturm count $\nu(x)$, the number of negative pivots of $T - xI$, is the number of eigenvalues below $x$ (@thm:evc-sturm-count), and bisection finds any one eigenvalue in $O(n)$ flops per bit. The Jacobi method lowers $\operatorname{off}(A)^{2}$ by $2 a_{pq}^{2}$ per rotation (@prop:evc-jacobi-off).
- The roots of a polynomial are the eigenvalues of its companion matrix (@prop:evc-companion), and the Gauss nodes are the eigenvalues of the Jacobi matrix of the orthogonal polynomials.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\kappa(\lambda)$ | the condition number of a simple eigenvalue | @sec:evc-conditioning |
| $R(x)$ | the Rayleigh quotient $x^{\mathsf T} A x / x^{\mathsf T} x$ | @sec:evc-power |
| $\operatorname{off}(A)$ | the square root of the sum of the squares of the entries of a matrix off its diagonal | @sec:evc-sturm |
| $\nu(x)$ | the Sturm count, the number of eigenvalues below $x$ | @sec:evc-sturm |
