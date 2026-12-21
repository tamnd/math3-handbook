---
title: Summary
---

- A function of period $2\pi$ is a function on the circle $\mathbb{T}$, and the measure $d\theta / 2\pi$ has mass $1$. Translation is continuous in $L^p(\mathbb{T})$ for $1 \le p < \infty$ (@lem:fser-translation).
- The coefficients $\hat f(n) = \frac{1}{2\pi} \int f(\theta) e^{-i n \theta} \, d\theta$ are defined for $f \in L^1(\mathbb{T})$, and $|\hat f(n)| \le \lVert f \rVert_1$ (@def:fser-fourier-coefficient). The square wave has $2/(\pi i n)$, the triangle wave $-2/(\pi n^2)$ at odd $n$, the sawtooth $(-1)^n i/n$ (@ex:fser-three-waves), and the Poisson kernel $r^{|n|}$ (@prop:fser-poisson-coefficients). From samples, the coefficients are a discrete Fourier transform (@alg:fser-coefficients).
- Translation multiplies $\hat f(n)$ by $e^{-i n a}$, and modulation by $e_k$ shifts it to $\hat f(n - k)$. Conjugation and reflection act as in @prop:fser-symmetries.
- A derivative multiplies the coefficients by $i n$ (@prop:fser-derivative). A function of class $C^k$ has $|n|^k \hat f(n) \to 0$ (@prop:fser-decay). A jump gives decay of order $1/n$ and a corner of order $1/n^2$ (@ex:fser-jumps), and bounded variation $V$ gives $|\hat f(n)| \le V/(\pi |n|)$ (@prop:fser-bounded-variation).
- By the Riemann-Lebesgue lemma, $\hat f(n) \to 0$ for every $f \in L^1(\mathbb{T})$ (@thm:fser-riemann-lebesgue), but the decay can be as slow as we like (@ex:fser-slow-decay).
- Convolution on the circle satisfies $\lVert f * g \rVert_1 \le \lVert f \rVert_1 \lVert g \rVert_1$ and $\widehat{f * g}(n) = \hat f(n) \hat g(n)$, and $f * g$ is continuous when $g$ is bounded (@thm:fser-convolution). The partial sum is $S_N f = D_N * f$ (@eq:fser-partial-sum-kernel).
- Two functions of $L^1(\mathbb{T})$ with the same coefficients are equal almost everywhere (@thm:fser-uniqueness). If the coefficients are summable, $S_N f$ converges uniformly to $f$ (@thm:fser-absolute-convergence), and for $f \in C^1(\mathbb{T})$ with $f'$ piecewise $C^1$ the error is at most $2 \lVert f'' \rVert_1 / N$ (@cor:fser-c2-convergence).
- The triangle wave gives $\sum_{k \text{ odd}} 1/k^2 = \pi^2/8$ and $\sum 1/n^2 = \pi^2/6$ (@cor:fser-odd-squares), and $\sum_{k \ge 1} \cos(k x)/k^2 = \pi^2/6 - \pi x/2 + x^2/4$ on $[0, 2\pi]$ (@prop:fser-cosine-series).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $e_n$ | the wave e^{i n theta} on the circle, for an integer n | @sec:fser-examples |
| $\mathbb{T}$ | the circle R/2 pi Z, with the measure d theta / 2 pi of mass 1 | @sec:fser-circle |
| $\hat f(n)$ | the n-th Fourier coefficient of f, (1/2 pi) times the integral of f(theta) e^{-i n theta} over [-pi, pi] | @sec:fser-coefficients |
| $S_N f$ | the partial sum of order N of the Fourier series of f, the sum of hat f(n) e_n over abs(n) <= N | @sec:fser-coefficients |
| $P_r$ | the Poisson kernel, with the coefficients r^{abs(n)} for 0 <= r < 1 | @sec:fser-coefficients |
| $f * g$ | the convolution on the circle, (1/2 pi) times the integral of f(theta - phi) g(phi) d phi | @sec:fser-convolution |
