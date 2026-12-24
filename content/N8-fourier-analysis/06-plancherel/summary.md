---
title: Summary
---

- The transform keeps the $L^2$ norm on $\mathcal{S}(\mathbb{R}^n)$ (@thm:plch-schwartz), and the box and $\frac{\sin \pi \xi}{\pi \xi}$ have the same energy.
- The transform extends from $\mathcal{S}(\mathbb{R}^n)$ to a unitary operator of $L^2(\mathbb{R}^n)$, the Fourier-Plancherel transform (@def:plch-transform-l2). It agrees with the integral on $L^1 \cap L^2$ and is the $L^2$ limit of the transforms of truncations (@thm:plch-plancherel, @prop:plch-limit).
- The Hermite functions $h_n$ satisfy $\hat h_n = (-i)^n h_n$ (@prop:plch-hermite-transform), and their normalized forms are a complete orthonormal system of $L^2(\mathbb{R})$ (@thm:plch-hermite-basis). The transform has the eigenvalues $1, -i, -1, i$, and $\mathcal{F}^4 = I$ (@cor:plch-eigenvalues).
- The transform of a product of two $L^2$ functions is the convolution of their transforms (@prop:plch-product), and the autocorrelation is the inverse transform of the energy spectrum $|\hat f|^2$ (@prop:plch-autocorrelation). This gives $\int (\frac{\sin x}{x})^4 \, dx = \frac{2\pi}{3}$.
- The Hilbert transform is the multiplier $-i \operatorname{sgn}(\xi)$. It is unitary with $H^2 = -I$ (@thm:plch-hilbert-unitary), and it is the principal value of the convolution with $\frac{1}{\pi x}$ (@prop:plch-principal-value).
- For $1 \le p \le 2$ the transform maps $L^p$ into $L^{p'}$ with norm at most $1$ (@thm:plch-hausdorff-young). Scaling and chirps show that no other pair of exponents works.
- The algorithms compute the Hermite functions by a stable recurrence (@alg:plch-hermite), compare the norms of a function and of its transform (@alg:plch-check), and compute the Hilbert transform with the fast Fourier transform (@alg:plch-hilbert).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathcal{F}$ | the Fourier-Plancherel transform on $L^2(\mathbb{R}^n)$ | @sec:plch-extension |
| $H_n$ | the $n$-th Hermite polynomial | @sec:plch-hermite |
| $h_n$ | the $n$-th Hermite function | @sec:plch-hermite |
| $e_n$ | the normalized Hermite function | @sec:plch-hermite |
| $A_f$ | the autocorrelation of $f$ | @sec:plch-convolution |
| $H$ | the Hilbert transform | @sec:plch-hilbert |
| $p'$ | the conjugate exponent $p/(p - 1)$ | @sec:plch-lp |
