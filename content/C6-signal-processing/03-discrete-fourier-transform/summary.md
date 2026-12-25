---
title: Summary
---

- The entry $X[k]$ stands for the frequency $\frac{kF}{N}$ and is a sample of the transform of the cut signal. Zero padding gives more samples of the same curve (@prop:fftp-bins).
- A cut spreads each tone by the transform of the window (@prop:fftp-leakage). The Hann window has side lobes below $-31$ dB relative to its peak, at the price of a main lobe of twice the width. Cosine windows mix neighboring bins (@prop:fftp-cosine-windows).
- For $N = N_1 N_2$ the transform splits into shorter ones with twiddle factors between them (@thm:fftp-cooley-tukey). The cost is of the order $N(p_1 + \dots + p_r)$ for the prime factors of $N$ (@alg:fftp-mixed). A real signal costs half (@prop:fftp-real).
- Every length has a transform with order $N \log N$ operations, by a convolution with a chirp (@thm:fftp-bluestein, @alg:fftp-bluestein).
- A long signal is filtered in blocks, and the overlapping outputs are added (@prop:fftp-overlap-add, @alg:fftp-overlap-add).
- Circulant matrices are diagonal in the Fourier basis, and a Toeplitz matrix is a block of a circulant one (@prop:fftp-toeplitz-product). With Strang's preconditioner the number of steps of conjugate gradients does not grow with $N$, if the generating function is positive and in the Wiener algebra (@thm:fftp-circulant-preconditioner).
- The relative error of the radix-2 transform is at most about $4.83\, u \log_2 N$ in the 2-norm, for correctly rounded twiddle factors (@thm:fftp-rounding).
- The ordinates of Gaussian white noise are independent, and between the two end bins they are exponential with the mean $\sigma^2$ for every $N$ (@thm:fftp-periodogram). The mean of $K$ separate segments has the variance $\frac{\sigma^4}{K}$ (@prop:fftp-averaging, @alg:fftp-welch).
- The largest of 511 ordinates of noise exceeds $9.207\, \sigma^2$ with the probability $0.05$, if $\sigma^2$ is known (@prop:fftp-largest-ordinate).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $X[k]$ | the entry $k$ of the discrete Fourier transform of a record $x$, without a factor | @sec:fftp-opening |
| $\hat r$ | the transform of the rectangular window of length $N$ | @sec:fftp-windows |
| $\hat w$ | the transform of a window function $w$ | @sec:fftp-windows |
| $T_N$ | the $N \times N$ Toeplitz matrix with the entries $t[j - k]$ | @sec:fftp-toeplitz |
| $C_N$ | Strang's circulant matrix for $T_N$ | @sec:fftp-toeplitz |
| $I[k]$ | the ordinate $k$ of the periodogram | @sec:fftp-periodogram |
