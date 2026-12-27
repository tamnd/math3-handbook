---
title: Summary
---

- The Bernstein polynomials satisfy $\lVert B_n f - f \rVert \le \frac32 \omega(f, n^{-1/2})$ (@thm:jkbn-popoviciu). For smooth $f$ the error is about $\frac{x(1-x)}{2n} f''(x)$ (@thm:jkbn-voronovskaya).
- The second modulus $\omega_2(f, \delta)$ is at most $2 \omega(f, \delta)$. The Zygmund class is given by $\omega_2(f, h) \le Ch$. It contains the Lipschitz functions, and also functions without a derivative at any point (@ex:jkbn-lacunary).
- Favard: $E_n^*(f) \le \frac{\pi}{2(n+1)} \lVert f' \rVert$, with equality for a triangle wave. Also $E_n^*(f) \le \frac{\pi}{2(n+1)} E_n^*(f')$ (@thm:jkbn-favard).
- Jackson: $E_n^*(f) \le 2 \omega(f, \frac{\pi}{2(n+1)})$, and the same bound holds for $E_n(f)$ on $[-1, 1]$ (@thm:jkbn-jackson, @cor:jkbn-jackson-interval). With $r$ derivatives the rate is $n^{-r}$ (@thm:jkbn-smooth, @thm:jkbn-smooth-interval).
- M. Riesz: $T'(t)$ is a sum of $2n$ values of $T$ with weights whose absolute values add up to $n$ (@thm:jkbn-riesz). So $\lVert T' \rVert \le n \lVert T \rVert$ (@thm:jkbn-bernstein).
- On $[-1, 1]$: $|p'(x)| \le \frac{n}{\sqrt{1 - x^2}} \lVert p \rVert$ inside, and $\lVert p' \rVert \le n^2 \lVert p \rVert$ up to the ends (@cor:jkbn-bernstein-interval, @thm:jkbn-markov).
- For $0 < \alpha < 1$, $E_n^*(f) = O(n^{-\alpha})$ if and only if $f$ is Hölder continuous with the exponent $\alpha$. For $\alpha = 1$ the condition is the Zygmund class (@thm:jkbn-inverse). Derivatives shift the exponent by their number (@cor:jkbn-inverse-smooth).
- On an interval the rate belongs to $f(\cos \theta)$ (@ex:jkbn-square-root).
- $E_n(f)$ falls like $\rho^{-n}$ if and only if $f$ is holomorphic inside the ellipse of $\rho$, up to a change of $\rho$ by as little as one likes (@thm:jkbn-analytic, @thm:jkbn-analytic-converse).
- The Fejér means have the error $o(\frac1n)$ only for constants (@prop:jkbn-saturation). The best errors can fall as slowly as one likes (@thm:jkbn-lethargy).
- $\frac{1}{4\pi(n+1)} \le E_n(|x|) \le \frac{\pi}{2(n+1)}$ (@prop:jkbn-absolute). The products $n E_n(|x|)$ tend to Bernstein's constant $\beta = 0.28017$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $B_n f$, $b_{n,k}$ | the Bernstein polynomial of $f$, and its weights | @sec:jkbn-opening |
| $\omega(f, \delta)$ | the modulus of continuity | @sec:jkbn-opening |
| $\omega_2(f, \delta)$ | the second modulus of continuity | @sec:jkbn-moduli |
| $f_h$, $f_{hh}$ | the Steklov mean of $f$ over the length $h$, and the mean of the mean | @sec:jkbn-moduli |
| $\mathcal{T}_n$ | the real trigonometric polynomials of degree at most $n$ | @sec:jkbn-jackson |
| $E_n^*(f)$, $E_n(f)$ | the distance from $f$ to $\mathcal{T}_n$ on the circle, and to $\mathcal{P}_n$ on $[-1, 1]$ | @sec:jkbn-jackson |
| $B$, $\tau$ | the kernel $\frac{\pi - t}{2}$ on $(0, 2\pi)$, and its approximation in $\mathcal{T}_n$ | @sec:jkbn-jackson |
| $K_r$ | the best constants of Favard, Akhiezer and Krein | @sec:jkbn-smooth |
| $t_k$, $w_k$ | the points and weights in the formula of M. Riesz | @sec:jkbn-inequalities |
| $S_k$, $P_k$ | best approximations of degree $2^k$, and their differences | @sec:jkbn-inverse |
| $D_\rho$ | the inside of the ellipse with the foci $\pm 1$ and the half axes $\frac12(\rho \pm \frac1\rho)$ | @sec:jkbn-analytic |
| $\sigma_n f$, $F_n$ | the Fejér mean and the Fejér kernel | @sec:jkbn-saturation |
| $\beta$ | Bernstein's constant, the limit of $n E_n(\lvert x \rvert)$ | @sec:jkbn-absolute-value |
