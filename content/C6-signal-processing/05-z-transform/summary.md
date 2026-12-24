---
title: Summary
---

- The z-transform $X(z) = \sum_n x[n] z^{-n}$ is a Laurent series on an annulus, which can be empty. The formula and the annulus together fix the signal, by an integral or by residues (@def:ztrf-z-transform, @prop:ztrf-region, @thm:ztrf-inversion).
- A delay multiplies by $z^{-1}$, and a convolution becomes a product (@prop:ztrf-rules).
- A recursion with a zero past has the transfer function $H = B/A$. Its impulse response is a sum of polynomials in $n$ times powers of the poles, apart from finitely many samples (@def:ztrf-transfer-function, @thm:ztrf-rational).
- In lowest terms it is stable if and only if all nonzero poles lie in $|z| < 1$. The test of Schur and Cohn decides this from the coefficients (@thm:ztrf-stability, @thm:ztrf-schur-cohn, @alg:ztrf-schur-cohn).
- The gain is a quotient of distances to zeros and poles. A notch has zeros on the circle and poles near them. An all-pass filter has the gain $1$ (@prop:ztrf-distances, @def:ztrf-notch, @def:ztrf-all-pass, @prop:ztrf-all-pass).
- A trigonometric polynomial $R \ge 0$ is the squared gain of a finite filter. The factor with all zeros in the closed disc has minimum phase and the earliest energy (@thm:ztrf-fejer-riesz, @alg:ztrf-spectral-factor, @def:ztrf-minimum-phase, @prop:ztrf-energy-delay).
- The Butterworth filter has its poles on a half circle. The map $s = \frac{z-1}{z+1}$ turns it into a stable recursion of the same order, with $\Omega = \tan\frac\omega2$ (@def:ztrf-butterworth, @prop:ztrf-butterworth, @prop:ztrf-bilinear, @alg:ztrf-bilinear).
- Rounding moves a simple pole by the error divided by the product of the distances to the other poles. Second-order sections keep these distances large (@prop:ztrf-sensitivity, @def:ztrf-sections, @alg:ztrf-sections).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $X(z)$ | the z-transform of the signal $x$ | @sec:ztrf-transform |
| $H(z)$ | the transfer function of a filter | @sec:ztrf-difference |
| $A(z)$ | the denominator of the transfer function $H$ | @sec:ztrf-difference |
| $B(z)$ | the numerator of the transfer function $H$ | @sec:ztrf-difference |
| $P^*(z)$ | the reversed polynomial $z^N\, \overline{P(1/\bar z)}$ | @sec:ztrf-stability |
| $\gamma_n$ | the test numbers of Schur and Cohn | @sec:ztrf-stability |
| $H_p(z)$ | the all-pass filter with the pole $p$ | @sec:ztrf-geometry |
| $\Omega$ | the frequency in continuous time | @sec:ztrf-bilinear |
| $\Omega_c$ | the edge of a filter in continuous time | @sec:ztrf-bilinear |
