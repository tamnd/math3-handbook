---
title: Summary
---

- The finite-dimensional laws do not decide whether the paths are continuous. A modification agrees with the process at each fixed time, and indistinguishable processes agree along the whole path. For almost surely right-continuous paths the two notions are the same (@prop:bmc-indistinguishable).
- If $\mathbb{E} \lvert X_t - X_s \rvert^\alpha \le C_T \lvert t - s \rvert^{1 + \beta}$ on each $[0, T]$ with $\beta > 0$, then $X$ has a continuous modification, Hölder continuous on $[0, T]$ of each order below $\beta/\alpha$ (@thm:bmc-kolmogorov-chentsov). The proof chains through the dyadic grids.
- Brownian motion exists by the extension theorem and the fourth moment $3 \lvert t - s \rvert^2$ (@thm:bmc-existence). Its paths have each Hölder order below $\frac12$ on $[0, T]$ (@cor:bmc-holder), and on no interval an order of $\frac12$ or more (@prop:bmc-not-holder, @prop:bmc-half).
- The Wiener series, with independent normal coefficients, converges uniformly on $[0, 1]$ almost surely, and its sum is a Brownian motion (@thm:bmc-wiener-series).
- An orthogonal matrix maps a $d$-dimensional Brownian motion to one with the same law (@prop:bmc-rotation).
- $C[0, \infty)$ is a Polish space, and the coordinates generate its Borel sets (@prop:bmc-borel-cylinder).
- On $[0, 1]^d$ the exponent $d + \beta$ takes the place of $1 + \beta$ (@thm:bmc-chentsov-fields). For a centred Gaussian field a variance of increments of at most $c \lvert t - s \rvert^{2H}$ gives each order below $H$ (@cor:bmc-continuous-examples).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $B$ | a Brownian motion | @sec:bmc-opening |
| $\tilde{X}$ | a modification of the process $X$ | @sec:bmc-chentsov |
| $\alpha, \beta$ | the exponents in the moment condition | @sec:bmc-chentsov |
| $\gamma$ | a Hölder order | @sec:bmc-chentsov |
| $D_n$ | the dyadic grid of the mesh $2^{-n}$ | @sec:bmc-chentsov |
| $M_n$ | the largest step of a path on $D_n$ | @sec:bmc-chentsov |
| $\xi_k$ | the normal coefficients of the Wiener series | @sec:bmc-wiener-series |
| $\rho$ | the metric of $C[0, \infty)$ | @sec:bmc-dimensions |
| $\mathcal{C}$ | the σ-algebra of the coordinates on $C[0, \infty)$ | @sec:bmc-dimensions |
| $H$ | the exponent of a bound on increments | @sec:bmc-fields |
