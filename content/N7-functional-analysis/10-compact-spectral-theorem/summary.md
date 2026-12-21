---
title: Summary
---

- A compact self-adjoint operator has the eigenvalue $\lVert T \rVert$ or $-\lVert T \rVert$ (@prop:cst-norm-eigenvalue), and it keeps the complement of an invariant subspace (@prop:cst-invariant). So it has an orthonormal sequence of eigenvectors with $T x = \sum_n \mu_n \langle e_n, x \rangle e_n$ and $\mu_n \to 0$ (@thm:cst-spectral). On a separable space there is a complete system of eigenvectors (@cor:cst-eigenbasis).
- The positive eigenvalues are maxima of minima of the Rayleigh quotient (@prop:cst-rayleigh-bound, @thm:cst-min-max). Rayleigh-Ritz bounds come from a matrix problem on a subspace (@alg:cst-rayleigh-ritz).
- Functions act on the eigenvalues (@eq:cst-function), and a positive operator has a unique positive square root (@prop:cst-square-root). The singular values $s_n(T)$ are the square roots of the eigenvalues of $T^* T$ (@def:cst-singular-values), and they give the Schmidt expansion (@thm:cst-schmidt). Also $s_n(V) = 1/((n - \frac12) \pi)$ (@prop:cst-volterra-norm).
- A Hilbert-Schmidt operator has $\sum_n \lVert T u_n \rVert^2 < \infty$ (@def:cst-hilbert-schmidt). It is compact, with $\lVert T \rVert_{\mathrm{HS}}^2 = \sum_n s_n^2$ (@prop:cst-hs-compact). On $L^2[0, 1]$ these are the integral operators with square integrable kernels (@thm:cst-hilbert-schmidt-kernel), and $K$ gives $\sum 1/n^4 = \pi^4/90$.
- The eigenfunction series of a Mercer kernel (@def:cst-positive-kernel) converges uniformly, and the sum of the eigenvalues is the integral of the diagonal (@thm:cst-mercer). This gives $\sum 1/n^2 = \pi^2/6$ (@prop:cst-basel) and the expansion of $\min(x, y)$ (@prop:cst-min-kernel). An operator with $\sum_n s_n < \infty$ is of trace class (@def:cst-trace-class).
- The equation $f - \lambda T f = g$ is solved in eigenfunctions, with a condition when $1/\lambda$ is an eigenvalue (@thm:cst-hilbert-schmidt-solution). The string has $N(t) = \lfloor \sqrt t/\pi \rfloor$ eigenvalues below $t$ (@prop:cst-weyl-string).
- The Green operator of a regular Sturm-Liouville problem is compact and self-adjoint on $L^2_w$, so the eigenfunctions are complete (@prop:cst-sturm-liouville), and the min-max formula of N4 holds (@prop:cst-strm-minmax).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mu_n$, $e_n$ | the nonzero eigenvalues of a compact self-adjoint operator and orthonormal eigenvectors | @sec:cst-theorem |
| $R_T(x)$ | the Rayleigh quotient $\langle x, T x \rangle / \langle x, x \rangle$ | @sec:cst-min-max |
| $\mu_n^+$, $e_n^+$ | the positive eigenvalues in decreasing order and their eigenvectors | @sec:cst-min-max |
| $f(T)$ | a function of a compact self-adjoint operator | @sec:cst-functions |
| $s_n(T)$ | the singular values of a compact operator | @sec:cst-functions |
| $\tilde e_n$ | the vectors $T e_n / s_n$ of the Schmidt expansion | @sec:cst-functions |
| $\lVert T \rVert_{\mathrm{HS}}$ | the Hilbert-Schmidt norm | @sec:cst-hilbert-schmidt |
| $\operatorname{tr} T$ | the trace of a positive trace class operator | @sec:cst-mercer |
| $N(t)$ | the number of eigenvalues $\lambda \le t$ | @sec:cst-integral-equations |
| $T_G$ | the Green operator of a Sturm-Liouville problem | @sec:cst-link-n4 |
| $L^2_w$ | $L^2[a, b]$ with the weight $w$ | @sec:cst-link-n4 |
| $D(y, z)$ | the energy form of a Sturm-Liouville problem | @sec:cst-link-n4 |
