---
title: Summary
---

- The trigonometric interpolant of $N$ equispaced samples has the coefficients $\tilde{c}_k = F_k/N$, where $F$ is the unscaled discrete Fourier transform of the samples (@def:tgi-interpolant). For even $N$ the top term is $\tilde{c}_{N/2} \cos(Nx/2)$. The interpolant exists, is unique in its space of dimension $N$, and is real for real data (@thm:tgi-interpolant).
- The wave $e^{i(k + N)x}$ has the same samples as $e^{ikx}$. So $\tilde{c}_k$ is the sum of the exact coefficients $c_{k + mN}$ (@thm:tgi-aliasing), and the interpolation error is at most twice the tail $\sum_{\lvert k \rvert \ge N/2} \lvert c_k \rvert$.
- For a periodic function analytic in the strip $\lvert \operatorname{Im} z \rvert < a$ the coefficients fall like $e^{-a \lvert k \rvert}$ and the interpolation error like $e^{-aN/2}$ (@thm:tgi-geometric). The trapezoidal rule for such a function has an error of order $e^{-aN}$ (@prop:tgi-trapezoid-periodic).
- The radix-2 FFT splits a transform of length $N$ into two of length $N/2$ and combines them with $N/2$ butterflies (@def:tgi-butterfly). It costs $\frac{N}{2} \log_2 N$ complex multiplications (@thm:tgi-fft-count). The iterative form first applies the bit-reversal permutation (@def:tgi-bit-reversal), and the inverse is a forward transform with conjugations (@prop:tgi-inverse).
- The transform turns circular convolution into an entrywise product (@thm:tgi-convolution). With zero padding to length $L + M - 1$ the circular convolution gives the linear one (@prop:tgi-zero-padding), so polynomials and long integers can be multiplied in $O(n \log n)$ operations.
- Spectral differentiation multiplies $\tilde{c}_k$ by $ik$ (@prop:tgi-spectral-derivative). For periodic analytic functions it converges geometrically, against $O(h^2)$ for the central difference, but it amplifies noise by a factor of order $N$.
- The Chebyshev coefficients of the interpolant in $n + 1$ Chebyshev points come from one FFT of length $2n$ of an even sequence, a discrete cosine transform (@def:tgi-dct, @prop:tgi-chebyshev-dct).
- The rounding error of the FFT grows like $u \log_2 N$ in the 2-norm, while the bound for the direct sum grows like a power of $N$; the measured errors grow like $\log N$ and like $\sqrt{N}$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\omega_{N}$ | the root of unity $e^{2\pi i/N}$ | @sec:tgi-interpolation |
| $F_{k}$ | the unscaled discrete Fourier transform $\sum_j f_j \omega^{-jk}$ of the samples | @sec:tgi-interpolation |
| $\tilde{c}_{k}$ | the discrete Fourier coefficient $F_k/N$ of the samples on $N$ points | @sec:tgi-interpolation |
| $a \circledast b$ | the circular convolution of two vectors of length $N$ | @sec:tgi-convolution |
