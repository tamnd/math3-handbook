---
title: Summary
---

- The covariance functions on a set are the symmetric functions with positive semidefinite matrices. Each of them, with each mean, belongs to a Gaussian process whose finite-dimensional distributions are unique (@thm:gpr-existence).
- Sums with nonnegative factors, products, pointwise limits and changes of time give new covariance functions (@prop:gpr-closure).
- Covariance continuous on the diagonal means continuity in mean square. It does not make the paths continuous (@lem:gpr-mean-square).
- For Gaussian processes weak and strict stationarity agree. The continuous stationary covariances on $\mathbb{R}$ are the cosine transforms of finite symmetric measures (@prop:gpr-stationary, @thm:gpr-spectral).
- A stationary Gaussian Markov process that is continuous in probability has the covariance $\sigma^2 e^{-\lambda |s - t|}$, and for $\sigma, \lambda > 0$ this is the Ornstein-Uhlenbeck process, a time change of Brownian motion (@prop:gpr-doob, @prop:gpr-ou-time-change).
- The Brownian bridge $B_t - tB_1$ is independent of $B_1$, and its law is that of $B$ given $B_1 = 0$ (@prop:gpr-bridge). Fractional Brownian motion exists for $0 < H < 1$ (@prop:gpr-fbm).
- A centered Gaussian process on $[0, 1]$ with continuous paths and a continuous covariance is a series of independent normal multiples of fixed functions, in mean square (@thm:gpr-karhunen-loeve).
- Given noisy values with an invertible matrix $A$, a Gaussian process is again Gaussian, with an explicit mean and covariance (@thm:gpr-posterior). The band is only as good as the chosen covariance: the best fit to Mauna Loa to 2015 held $50$ of $120$ later months.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $K(s, t)$, $m(t)$ | the covariance function and the mean | @sec:gpr-covariance |
| $r(h)$ | the covariance of a stationary process at the difference $h$ | @sec:gpr-stationary |
| $\ell$ | the length of the squared exponential covariance | @sec:gpr-covariance |
| $\mu$ | the spectral measure | @sec:gpr-stationary |
| $\sigma^2$, $\lambda$ | the variance and the rate of an Ornstein-Uhlenbeck process | @sec:gpr-ou |
| $H$, $K_H$ | the Hurst index and the covariance of fractional Brownian motion | @sec:gpr-bridge |
| $\lambda_k$, $e_k$, $Z_k$ | the eigenvalues, the eigenfunctions and the coefficients of the expansion | @sec:gpr-karhunen |
| $A$, $k(s)$ | the covariance matrix of the noisy values, and their covariances with $X_s$ | @sec:gpr-regression |
| $\hat m_y$, $\hat K$ | the mean and the covariance given the values $y$ | @sec:gpr-regression |
| $\theta$ | the parameters of a covariance | @sec:gpr-regression |
