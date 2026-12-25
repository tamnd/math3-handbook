---
title: Summary
---

- $H$ has the symbol $-i \operatorname{sgn} \xi$ on $L^2(\mathbb{R})$. The transform of a block has logarithms at the ends and decays like $\frac1x$, so there is no bound on $L^\infty$ or $L^1$ (@eq:hht-block).
- For $f \in L^2 \cap L^\infty$, $(Hf)^2 = f^2 + 2 H(f \, Hf)$ (@lem:hht-square). So $H$ is bounded on $L^p(\mathbb{R})$ for $1 < p < \infty$, with the constant $\cot \frac{\pi}{2p}$ for $p = 2, 4, 8, \dots$ (@thm:hht-riesz).
- For $f \in L^1(\mathbb{R})$, $\alpha \, |\{ |Hf| > \alpha \}| \le 9 \lVert f \rVert_1$ (@thm:hht-kolmogorov). The proof divides $f$ into a bounded part and pieces with the integral $0$.
- For each set $E$ of finite measure and $\alpha > 0$, $|\{ |H 1_E| > \alpha \}| = \frac{2|E|}{\sinh \pi \alpha}$ (@thm:hht-stein-weiss).
- For $f \in L^p(\mathbb{R})$, $1 \le p < \infty$, maximal functions of $Hf$ and $f$ control $H^* f$ (@thm:hht-cotlar), and $H_\varepsilon f(x) \to Hf(x)$ for almost every $x$ (@cor:hht-pointwise).
- $S_R$ and $S_N$ are made of modulated copies of $H$. So partial sums converge in $L^p$ for $1 < p < \infty$, and this fails for $p = 1$ (@thm:hht-partial-sums).
- An orthogonal series with $\sum |a_k|^2 (1 + \log_2 k)^2 < \infty$ converges almost everywhere (@thm:hht-rademacher-menshov). Carleson's theorem removes the logarithm for Fourier series (@rem:hht-carleson).
- A bounded operator on $L^2(\mathbb{R})$ that commutes with translations and dilations and anticommutes with the reflection is a multiple of $H$ (@prop:hht-characterization).
- The matrix $\frac{1}{i - j}$, $i \ne j$, has the norm $\pi$ on $\ell^2(\mathbb{Z})$ (@thm:hht-discrete), and it is bounded on $\ell^p(\mathbb{Z})$ for $1 < p < \infty$ (@cor:hht-discrete-lp).
- The discrete Fourier transform computes $H$ with an error from the period (@alg:hht-fft), and bisection finds the level sets of $H 1_E$ (@alg:hht-level-set).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $N_p$ | the norm of $H$ on the space with exponent $p$ | @sec:hht-riesz |
| $H_\varepsilon f$ | the truncated transform | @sec:hht-truncations |
| $H^* f$ | the maximal Hilbert transform | @sec:hht-truncations |
| $\tilde f$ | the periodic conjugate function | @sec:hht-fourier |
| $S_R, S_N$ | partial integrals and partial sums | @sec:hht-fourier |
| $\mathcal{C}$ | the Carleson operator | @sec:hht-fourier |
| $H_d$ | the discrete Hilbert transform | @sec:hht-discrete |
