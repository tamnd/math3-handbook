---
title: Summary
---

- Parseval's identity $\lVert f \rVert_2^2 = \sum_n |\hat f(n)|^2$ splits the energy of $f$ among its harmonics (@eq:ltwo-parseval). The triangle wave and its slope give $\zeta(2) = \frac{\pi^2}{6}$ (@eq:ltwo-slope), and $\theta^2$ gives $\zeta(4) = \frac{\pi^4}{90}$ (@cor:ltwo-zeta-four).
- The Fejér means of $f \in L^2(\mathbb{T})$ converge to $f$ in $L^2$, so the trigonometric system is complete without the Stone-Weierstrass theorem, and $S_N f \to f$ in $L^2$ (@thm:ltwo-parseval-fejer, @prop:ltwo-polarized).
- Each square summable sequence is the sequence of coefficients of exactly one $f \in L^2(\mathbb{T})$, and $f \mapsto \hat f$ is a unitary map onto $\ell^2(\mathbb{Z})$ (@thm:ltwo-riesz-fischer).
- The Sobolev space $H^s(\mathbb{T})$ is defined by the weights $(1 + n^2)^s$ (@def:ltwo-sobolev). For integer $s$ it holds the functions with $s$ derivatives in $L^2$ (@prop:ltwo-sobolev-derivatives), and for $s > \frac12$ its functions have absolutely convergent series (@thm:ltwo-sobolev-embedding). The square wave is in $H^s$ exactly for $s < \frac12$, and the triangle wave for $s < \frac32$.
- A Hölder function of order $\alpha > \frac12$ has an absolutely convergent Fourier series (@thm:ltwo-bernstein). By Wiener's lemma, if $\sum |\hat f(n)| < \infty$ and $f$ has no zeros, then $1/f$ has the same property.
- A complex measure on the circle has bounded Fourier-Stieltjes coefficients (@def:ltwo-fourier-stieltjes), which determine it (@prop:ltwo-measure-unique). A sequence is positive definite (@def:ltwo-positive-definite) exactly when it is the sequence of coefficients of a finite positive measure (@thm:ltwo-herglotz).
- The Fourier series of the Bernoulli polynomials give all the values $\zeta(2k)$ through the Bernoulli numbers (@prop:ltwo-bernoulli), with $\zeta(2) = 1.6449341$ and $\zeta(4) = 1.0823232$ (@alg:ltwo-zeta).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathcal{T}_N$ | the trigonometric polynomials of degree at most $N$ | @sec:ltwo-completeness |
| $\ell^p$ | the complex two-sided sequences with the sum of $\lvert c_n \rvert^p$ finite, used here for $p = 2$ as $\ell^2(\mathbb{Z})$ | @sec:ltwo-riesz-fischer |
| $H^s(\mathbb{T})$ | the Sobolev space of order $s$ on the circle | @sec:ltwo-sobolev |
| $\lVert f \rVert_{H^s}$ | the norm of $H^s$, the square root of the sum of $(1 + n^2)^s \lvert \hat f(n) \rvert^2$ | @sec:ltwo-sobolev |
| $\hat\mu(n)$ | the $n$-th Fourier-Stieltjes coefficient of a measure $\mu$ | @sec:ltwo-measures |
