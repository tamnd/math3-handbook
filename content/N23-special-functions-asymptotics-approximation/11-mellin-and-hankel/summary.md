---
title: Summary
---

- The transform $f^*(s) = \int_0^\infty f(x) x^{s-1} \, dx$ is holomorphic in its strip. The sizes of $f$ at 0 and at $\infty$ give the two sides of the strip (@prop:melh-strip). With $x = e^{-u}$ it is a Fourier transform. A formula for $f^*$ determines $f$ only together with a strip (@pit:melh-strip).
- If $f$ is continuous and $f^*$ is integrable on the line $\operatorname{Re} s = c$, then $\frac{1}{2\pi i} \int f^*(s) x^{-s} \, ds$ over this line is $f(x)$ (@thm:melh-inversion). For square integrable functions there is Parseval's formula (@thm:melh-parseval).
- A term $c \, x^\lambda (\ln x)^k$ of $f$ at 0 gives a pole at $-\lambda$ with the singular part $\frac{c (-1)^k k!}{(s + \lambda)^{k+1}}$ (@thm:melh-direct). If $f^*$ decays on vertical lines, the residues of $f^*(s) x^{-s}$ on the left of the strip give the expansion of $f$ at 0 (@thm:melh-converse). The poles on the right give, with a minus sign, the expansion at $\infty$.
- The transform of $\sum_k \lambda_k \, g(\mu_k x)$ is $g^*(s) \sum_k \lambda_k \mu_k^{-s}$ (@thm:melh-harmonic). For $\sum d(n) e^{-nx}$ this gives $\frac{\gamma - \ln x}{x} + \frac14 - \frac{x}{144}$ and smaller terms (@prop:melh-divisors). Poles on a vertical line give periodic functions of $\ln x$ (@ex:melh-binary).
- If $\varphi$ is holomorphic in a half-plane with a bound $C e^{Pu + A|v|}$ and $A < \pi$, then $\sum \varphi(k) (-x)^k$ has the transform $\frac{\pi}{\sin \pi s} \, \varphi(-s)$ (@thm:melh-ramanujan). The condition $A < \pi$ is needed (@pit:melh-ramanujan).
- For real $\nu > -1$ the Hankel transform is unitary on $L^2((0, \infty), x \, dx)$, and it is its own inverse. The functions $x^\nu e^{-x^2/2} L_n^{(\nu)}(x^2)$ are eigenfunctions with the eigenvalues $(-1)^n$ (@thm:melh-hankel-plancherel). The Fourier transform of a radial function on $\mathbb{R}^d$ is a Hankel transform of order $\frac d2 - 1$ (@cor:melh-radial).
- $\int_0^\infty e^{-ax} J_0(bx) \, dx = \frac{1}{\sqrt{a^2 + b^2}}$ (@prop:melh-lipschitz). The integral of $\frac{\sin t}{t} J_0(rt)$ is $\frac\pi2$ for $r \le 1$ and $\arcsin \frac1r$ for $r \ge 1$ (@prop:melh-disc). Up to a constant factor this is the potential of a charged disc in its own plane (@ex:melh-charged-disc).
- On a grid in $\ln x$ the trapezoidal rule converges exponentially for functions that are holomorphic in a sector (@ex:melh-grid). The Hankel transform becomes a correlation there. The ends of the grid must reach far enough (@pit:melh-cutoff).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $f^*(s)$ | the Mellin transform of $f$ | @sec:melh-transform |
| $a$, $b$ | the two sides of a strip $a < \operatorname{Re} s < b$ | @sec:melh-transform |
| $c$ | the real part of the line of integration | @sec:melh-inversion |
| $\lambda_k$, $\mu_k$ | the amplitudes and the frequencies of a harmonic sum | @sec:melh-sums |
| $g$, $G$ | the base function and the harmonic sum | @sec:melh-sums |
| $\Lambda(s)$ | the Dirichlet series of a harmonic sum | @sec:melh-sums |
| $d(n)$, $D(x)$ | the number of divisors of $n$, and the sum of $d(n) e^{-nx}$ | @sec:melh-opening |
| $B(x)$ | the sum of $1 - e^{-x/2^k}$ over $k \ge 0$ | @sec:melh-sums |
| $\varphi$, $\Phi$ | the function of Ramanujan's theorem, and the sum of its power series | @sec:melh-ramanujan |
| $P$, $A$, $\delta$ | the constants in the bound for $\varphi$ | @sec:melh-ramanujan |
| $\mathcal{H}_\nu$ | the Hankel transform of order $\nu > -1$ | @sec:melh-hankel |
| $\phi_n$ | the eigenfunctions of the Hankel transform | @sec:melh-hankel |
| $h$ | the step of a grid in $\ln x$ | @sec:melh-computing |
