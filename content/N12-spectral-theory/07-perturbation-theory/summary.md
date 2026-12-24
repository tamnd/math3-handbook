---
title: Summary
---

- $B$ is $A$-bounded if $\lVert B x \rVert \le a \lVert A x \rVert + b \lVert x \rVert$; the relative bound is the limit of $\lVert B (A - i\mu)^{-1} \rVert$ (@prop:krel-relative-resolvent).
- Kato-Rellich: a symmetric perturbation with relative bound below $1$ keeps self-adjointness, the domain, cores and a lower bound (@thm:krel-kato-rellich). So $-\Delta + V$ with $V \in L^2(\mathbb{R}^3) + L^\infty(\mathbb{R}^3)$, hydrogen among them, is self-adjoint on $H^2$ (@thm:krel-kato).
- KLMN: a form bound below $1$ gives a self-adjoint operator bounded below (@thm:krel-klmn). With Hardy's inequality it defines $-\Delta - c/|x|^2$ for $c < \frac14$ (@thm:krel-hardy); the point interaction is a form sum (@prop:krel-delta).
- Riesz projections split off the spectrum inside a circle (@prop:krel-riesz-projection), and isolated eigenvalues of finite multiplicity are stable (@thm:krel-stability).
- In an analytic family of type (A), simple isolated eigenvalues are analytic (@thm:krel-rellich), with the Rayleigh-Schrödinger coefficients of @prop:krel-rayleigh-schrodinger and the derivative of @prop:krel-hellmann-feynman. Coupling avoids crossings (@ex:krel-crossing).
- The anharmonic series has radius $0$ but is asymptotic (@eq:krel-anharmonic-series, @eq:krel-bender-wu).
- Strong resolvent limits cannot add spectrum, norm resolvent limits cannot remove it either (@thm:krel-spectral-continuity); convergence on a core gives strong resolvent convergence (@eq:krel-core-test, @ex:krel-boxes).
- The Hermite basis gives exact matrices and the ground states; the Bender-Wu recursion gives the series exactly (@alg:krel-hermite-matrix, @alg:krel-bender-wu).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $c(\mu)$ | the norm of $B (A - i \mu)^{-1}$ | @sec:krel-relative |
| $H_\alpha$ | the point interaction $-\frac{d^2}{dx^2} + \alpha \delta$ | @sec:krel-klmn |
| $P_\Gamma$ | the Riesz projection of a circle $\Gamma$ | @sec:krel-riesz |
| $T(\beta)$ | an analytic family of type (A) | @sec:krel-analytic |
| $E_k$ | the $k$-th coefficient of the Rayleigh-Schrödinger series | @sec:krel-analytic |
| $H_{osc}$ | the oscillator $-\frac{d^2}{dx^2} + x^2$ | @sec:krel-anharmonic |
| $H(\beta)$ | the anharmonic oscillator $-\frac{d^2}{dx^2} + x^2 + \beta x^4$ | @sec:krel-anharmonic |
| $H_L$ | the Dirichlet Laplacian of $(-L, L)$ plus $-1$ outside | @sec:krel-convergence |
