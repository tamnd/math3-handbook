---
title: Summary
---

- The partial sums of a Fourier series are $S_N f = D_N * f$, with the Dirichlet kernel $D_N(t) = \frac{\sin ((N + \frac12) t)}{\sin (t/2)}$ (@def:fejr-dirichlet-kernel, @prop:fejr-dirichlet-formula). Its Lebesgue constants $L_N$, the means of $|D_N|$, grow like $\frac{4}{\pi^2} \log N$, and $L_{10} = 2.2234$ (@eq:fejr-lebesgue-bounds).
- Convergence at a point depends only on $f$ near the point (@prop:fejr-localization). Dini's test (@thm:fejr-dini) and the test of Dirichlet and Jordan for bounded variation (@thm:fejr-jordan) give convergence, to the mean of the two one-sided limits at a jump.
- A good kernel has mean $1$, bounded means of $|K_n|$, and mass that leaves each neighbourhood of $0$ (@def:fejr-good-kernel). Convolution with good kernels converges uniformly for continuous $f$, in $L^p$ for $f \in L^p$, and at each point of continuity of a bounded $f$ (@thm:fejr-good-kernel).
- The Fejér means $\sigma_N f$, the Cesàro means of the partial sums, are $F_N * f$, with the positive Fejér kernel $F_N(t) = \frac{1}{N + 1} \frac{\sin^2 ((N + 1) t/2)}{\sin^2 (t/2)}$ (@def:fejr-fejer-kernel, @prop:fejr-fejer-formula).
- Fejér's theorem: the Fejér means of a continuous function converge to it uniformly (@thm:fejr-fejer). So the trigonometric polynomials are dense, and a continuous function is fixed by its coefficients. The means converge at every Lebesgue point, so almost everywhere (@cor:fejr-lebesgue-points).
- The Abel means of a Fourier series are its Poisson integral, $P_r$ is a good kernel, and so the Poisson integral solves the Dirichlet problem of the disc (@prop:fejr-poisson-good, @cor:fejr-dirichlet-problem). A Cesàro summable series is Abel summable to the same sum (@prop:fejr-cesaro-abel), and $\sum (-1)^n n$ has the Abel sum $-\frac14$ and no Cesàro sum.
- The partial sums of the square wave overshoot the jump: their maxima tend to $\frac{2}{\pi} \operatorname{Si}(\pi) = 1.17898$, at the points $\frac{\pi}{N + 1}$ (@thm:fejr-gibbs). The overshoot is about $9$ percent of the jump at every jump of a piecewise smooth function, and the Fejér means do not overshoot.
- Blocks $2 \sin (m\theta) \sum_{k \le n} \frac{\sin k\theta}{k}$ with disjoint bands give a continuous function whose Fourier series diverges at $0$ (@thm:fejr-divergent). Kolmogorov's integrable function has a series that diverges almost everywhere, and Carleson proved convergence almost everywhere for $L^2$ (@rem:fejr-kolmogorov, @rem:fejr-carleson).
- The programs compute $D_N$, $F_N$ and $P_r$, the Cesàro and Abel means, and the Gibbs peak by Newton's method (@alg:fejr-kernels, @alg:fejr-means, @alg:fejr-gibbs).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $D_n$ | the Dirichlet kernel of order n, the sum of e^{ikt} over \|k\| <= n | @sec:fejr-dirichlet |
| $L_n$ | the Lebesgue constant L_n of order n, the mean of \|D_n\| over the circle | @sec:fejr-dirichlet |
| $F_n$ | the Fejér kernel of order n, the mean of D_0, ..., D_n | @sec:fejr-fejer |
| $\sigma_N f$ | the N-th Fejér mean of f, the mean of the partial sums S_0 f, ..., S_N f | @sec:fejr-fejer |
| $\operatorname{Si}$ | the sine integral, Si(x) the integral of sin(t)/t from 0 to x | @sec:fejr-gibbs |
