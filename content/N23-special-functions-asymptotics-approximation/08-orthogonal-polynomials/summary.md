---
title: Summary
---

- A positive measure $\mu$ with finite moments and an infinite support has exactly one sequence of orthonormal polynomials $p_n$ with positive first coefficients (@def:opol-orthonormal). They satisfy $x p_n = a_{n+1} p_{n+1} + b_n p_n + a_n p_{n-1}$ with $a_n > 0$ and real $b_n$ (@thm:opol-recurrence).
- The Christoffel-Darboux formula writes the kernel $\sum_{j<n} p_j(x) \, p_j(y)$ with $p_n$ and $p_{n-1}$ only (@thm:opol-christoffel-darboux). The number $\lambda_n(x) = 1/K_n(x, x)$ is the least value of $\int |p|^2 \, d\mu$ for polynomials of a degree less than $n$ with $p(x) = 1$ (@prop:opol-christoffel-function).
- The zeros of $p_n$ are real, simple, and inside the smallest interval that contains the support. The zeros of $p_n$ separate those of $p_{n+1}$ (@thm:opol-zeros). They are the eigenvalues of the Jacobi matrix $J_n$ (@prop:opol-jacobi-matrix). For $P_n$ the angles of the zeros have distances less than $\frac{\pi}{n + 1/2}$ (@prop:opol-legendre-spacing).
- The Gauss rule has the zeros of $p_n$ as nodes and the numbers $\lambda_n(x_k)$ as weights. It is exact up to the degree $2n - 1$, and no rule with $n$ nodes is exact up to $2n$ (@thm:opol-gauss). Its error is $\frac{f^{(2n)}(\xi)}{(2n)! \, \kappa_n^2}$ (@thm:opol-gauss-error). On a bounded interval the rules converge for each continuous function (@cor:opol-gauss-convergence).
- Favard's theorem: each pair of sequences $a_n > 0$ and $b_n \in \mathbb{R}$ comes from a measure with total mass 1. For bounded sequences there is only one such measure (@thm:opol-favard). The proof takes a limit of Gauss rules with a selection lemma (@lem:opol-selection).
- The weights $x^{-\ln x} (1 + \varepsilon \sin(2\pi \ln x))$ on $(0, \infty)$ have the same moments for all $\varepsilon \in [-1, 1]$ (@prop:opol-stieltjes).
- The polynomials are dense in $L^2(\mu)$ if the support is compact (@prop:opol-complete-compact), or if $\int e^{c|x|} w \, dx < \infty$ for some $c > 0$ (@thm:opol-complete).
- The polynomials of Jacobi, Gegenbauer, Laguerre and Hermite (@def:opol-classical) have formulas of Rodrigues (@thm:opol-rodrigues), differential equations of order two (@prop:opol-classical-ode) and explicit norms (@prop:opol-norms). Books use different constant factors (@pit:opol-normalization).
- Generating functions: $\sum C_n^{(\lambda)}(x) \, r^n = (1 - 2xr + r^2)^{-\lambda}$, and similar formulas for the Laguerre and the Hermite polynomials (@thm:opol-generating). Mehler's formula sums the products $H_n(x) \, H_n(y)$ to a Gaussian function in two variables (@thm:opol-mehler).
- For large $n$ and inside the interval, $P_n(\cos\theta) \approx \sqrt{\frac{2}{\pi n \sin\theta}} \, \cos \big( (n + \frac12) \theta - \frac\pi4 \big)$ (@thm:opol-legendre-asymptotic). Near the end, $n^{-\alpha} P_n^{(\alpha,\beta)}(\cos\frac zn)$ converges to $(z/2)^{-\alpha} J_\alpha(z)$ (@thm:opol-mehler-heine).
- A program finds the nodes as eigenvalues of $J_n$ and the weights from the first entries of the eigenvectors (@prop:opol-golub-welsch). The coefficients of $p_n$ are a bad start (@pit:opol-coefficients).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mu$ | a positive measure on the line with finite moments and an infinite support | @sec:opol-recurrence |
| $s_n$ | the moments $\int x^n \, d\mu$ | @sec:opol-recurrence |
| $p_n$, $\kappa_n$ | the orthonormal polynomial of degree $n$ and its first coefficient | @sec:opol-recurrence |
| $\pi_n$ | the polynomial $p_n/\kappa_n$ with the first coefficient 1 | @sec:opol-recurrence |
| $a_n$, $b_n$ | the numbers of the recurrence | @sec:opol-recurrence |
| $K_n(x, y)$ | the kernel $\sum_{j<n} p_j(x) \, p_j(y)$ | @sec:opol-recurrence |
| $\lambda_n(x)$ | the Christoffel function | @sec:opol-recurrence |
| $J_n$ | the Jacobi matrix with $n$ rows | @sec:opol-zeros |
| $x_k$, $w_k$ | the nodes and the weights of the Gauss rule | @sec:opol-quadrature |
| $w_\varepsilon$ | the weights of the example of Stieltjes | @sec:opol-favard |
| $P_n^{(\alpha,\beta)}$ | the Jacobi polynomial | @sec:opol-classical |
| $C_n^{(\lambda)}$ | the Gegenbauer polynomial | @sec:opol-classical |
| $L_n^{(\alpha)}$ | the Laguerre polynomial | @sec:opol-classical |
| $H_n$ | the Hermite polynomial for the weight $e^{-x^2}$ | @sec:opol-classical |
| $P_n$ | the Legendre polynomial | @sec:opol-classical |
