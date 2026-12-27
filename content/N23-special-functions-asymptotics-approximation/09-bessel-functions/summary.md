---
title: Summary
---

- The tones of a round drum are the zeros $j_{n,k}$ of the functions $J_n$, and the zeros of $J_1$ are the dark rings in the image of a star. For large $x$ the power series is no help (@sec:bsfn-opening).
- $J_\nu(z)$ is entire in $\nu$ for each $z$ in the slit plane. $W(J_\nu, J_{-\nu}) = -\frac{2 \sin \nu\pi}{\pi z}$ (@prop:bsfn-wronskian). The function $Y_\nu$ is a second solution for all $\nu$, with $W(J_\nu, Y_\nu) = \frac{2}{\pi z}$ (@thm:bsfn-second-solution).
- Poisson's integral (@thm:bsfn-poisson-integral) shows $z^{-\nu} J_\nu$ as the Fourier transform of $(1 - t^2)^{\nu - 1/2}$ on $[-1, 1]$, up to a factor. Schläfli's integral (@thm:bsfn-schlafli-integral) holds for all $\nu$ and $\operatorname{Re} z > 0$. For an integer it is Bessel's integral.
- The Fourier transform of a radial function in $\mathbb{R}^d$ is an integral over the half-line with $J_{d/2-1}$ (@thm:bsfn-radial-fourier).
- $H_\nu^{(1)} = J_\nu + iY_\nu$ is $\sqrt{\frac{2}{\pi z}} \, e^{i\omega}$ times an integral that tends to 1 (@thm:bsfn-hankel-integral). Its expansion $\sum i^k a_k(\nu) z^{-k}$ holds for $|\operatorname{Arg} z| \le \pi - \delta$ (@thm:bsfn-hankel-expansion). For real $\nu$ and $x > 0$ the error after $\ell \ge \max(1, |\nu| - \frac12)$ terms is at most $|a_\ell(\nu)| x^{-\ell}$ (@prop:bsfn-hankel-bound).
- For $\nu > -1$ all zeros of $z^{-\nu} J_\nu$ are real and simple (@thm:bsfn-zeros). The zeros of $J_\nu$ and $J_{\nu+1}$ alternate (@prop:bsfn-interlacing). Zero number $k$ is $\beta - \frac{4\nu^2 - 1}{8\beta} + O(k^{-3})$ with $\beta = (k + \frac\nu2 - \frac14)\pi$ (@thm:bsfn-mcmahon), and it increases with $\nu > 0$ (@prop:bsfn-zero-derivative).
- $J_\nu$ is a product over its zeros (@thm:bsfn-product), and $\sum_k j_{\nu,k}^{-2} = \frac{1}{4(\nu + 1)}$ (@cor:bsfn-rayleigh).
- $K_\nu(z) = \int_0^\infty e^{-z \cosh t} \cosh \nu t \, dt$ for $\operatorname{Re} z > 0$ (@thm:bsfn-macdonald-integral). For large $x$, $K_\nu(x)$ falls like $\sqrt{\frac{\pi}{2x}} \, e^{-x}$ and $I_\nu(x)$ grows like $\frac{e^x}{\sqrt{2\pi x}}$ (@cor:bsfn-modified-expansion). The Airy function is $\mathrm{Ai}(x) = \frac1\pi \sqrt{\frac x3} \, K_{1/3}(\frac23 x^{3/2})$ for $x > 0$ (@prop:bsfn-airy).
- For $\nu > -1$ the functions $J_\nu(j_{\nu,k} r)$ are orthogonal in $L^2((0, 1), r \, dr)$ (@prop:bsfn-orthogonality) and complete (@thm:bsfn-complete).
- $J_0$ of a distance is a sum of products $J_n(a) J_n(b) e^{in\theta}$ (@thm:bsfn-addition). A plane wave is the sum of the spherical waves $(2n + 1) \, i^n j_n(r) P_n(\cos \theta)$ (@thm:bsfn-plane-wave).
- For the computation of $J_n(x)$ there are the series, the recurrence downward and Hankel's expansion. A test of the terms chooses between them in advance (@sec:bsfn-computing). Do not go upward beyond $n \approx x$ (@pit:bsfn-upward).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $j_{\nu,k}$ | the positive zero number $k$ of $J_\nu$, for real $\nu > -1$ | @sec:bsfn-opening |
| $J_\nu(z)$ | the Bessel function of the first kind for complex $\nu$ and $z$ | @sec:bsfn-second-solution |
| $G_\nu(w)$ | the entire function with $J_\nu(z) = (z/2)^\nu \, G_\nu(z^2)$ | @sec:bsfn-second-solution |
| $W(f, g)$ | the Wronskian $f g' - f' g$ | @sec:bsfn-second-solution |
| $Y_\nu(z)$ | the Bessel function of the second kind | @sec:bsfn-second-solution |
| $H_m$ | the harmonic number $1 + \frac12 + \dots + \frac1m$ | @sec:bsfn-second-solution |
| $\sigma_d$ | the area of the unit sphere in $\mathbb{R}^d$ | @sec:bsfn-integrals |
| $H_\nu^{(1)}$, $H_\nu^{(2)}$ | the Hankel functions | @sec:bsfn-hankel |
| $\omega$ | the number $z - \frac{\nu\pi}{2} - \frac\pi4$ | @sec:bsfn-hankel |
| $a_k(\nu)$ | the coefficients of Hankel's expansion | @sec:bsfn-hankel |
| $R_\ell(z)$ | the error of Hankel's expansion after $\ell$ terms | @sec:bsfn-hankel |
| $P_\ell$, $Q_\ell$ | the sums of the terms with even and with odd $k$ in the expansions of $J_\nu$ and $Y_\nu$ | @sec:bsfn-hankel |
| $\beta_{\nu,k}$ | the first approximation $(k + \frac\nu2 - \frac14)\pi$ of $j_{\nu,k}$ | @sec:bsfn-zeros |
| $I_\nu$, $K_\nu$ | the modified Bessel functions | @sec:bsfn-modified |
| $c_k$ | the coefficients of a Fourier-Bessel series | @sec:bsfn-fourier-bessel |
| $j_n(z)$ | the spherical Bessel function, with one index | @sec:bsfn-addition |
| $S_N$ | the sum that gives the factor in Miller's algorithm | @sec:bsfn-computing |
