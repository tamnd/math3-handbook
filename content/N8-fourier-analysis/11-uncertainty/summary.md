---
title: Summary
---

- A function in $L^1(\mathbb{R})$ with compact support has an entire transform, so $f$ and $\hat f$ cannot both have compact support unless $f = 0$ (@prop:uncp-compact-support).
- Heisenberg's inequality $\lVert f \rVert^2 \le 4\pi \lVert xf \rVert \lVert \xi \hat f \rVert$ holds on $L^2(\mathbb{R})$, and $\Delta(f) \Delta(\hat f) \ge \frac{1}{4\pi}$ (@thm:uncp-heisenberg). Only the Gaussians give equality (@prop:uncp-equality).
- The Hermite functions are the eigenfunctions of the harmonic oscillator, with the eigenvalues $2\pi(2n + 1)$. The lowest one gives Heisenberg's inequality (@prop:uncp-oscillator).
- Two Gaussian bounds with $ab = 1$ leave only $c \, e^{-\pi a x^2}$, and with $ab > 1$ only $0$ (@thm:uncp-hardy). The proof uses a maximum principle in a sector (@prop:uncp-phragmen-lindelof).
- A function in $L^2(\mathbb{R})$ is band-limited to $[-M, M]$ exactly when it extends to an entire function of exponential type $2\pi M$ (@thm:uncp-paley-wiener).
- On $\mathbb{Z}/N\mathbb{Z}$ the supports of $f$ and $\hat f$ have sizes with a product of at least $N$ (@thm:uncp-donoho-stark), and subgroups give equality (@prop:uncp-subgroups).
- The short-time Fourier transform keeps the energy and determines $f$ (@prop:uncp-stft-inversion). Each atom occupies a box of area at least $\frac1\pi$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mu(f)$ | the mean of the density of a function in $L^2$ | @sec:uncp-heisenberg |
| $\Delta(f)$ | the spread of a function in $L^2$ | @sec:uncp-heisenberg |
| $C$ | the creation operator $x - \frac{1}{2\pi} \frac{d}{dx}$ | @sec:uncp-oscillator |
| $D$ | the annihilation operator $x + \frac{1}{2\pi} \frac{d}{dx}$ | @sec:uncp-oscillator |
| $\operatorname{supp} f$ | the points where $f$ is not 0 | @sec:uncp-finite |
| $V_g f$ | the short-time Fourier transform with the window $g$ | @sec:uncp-gabor |
