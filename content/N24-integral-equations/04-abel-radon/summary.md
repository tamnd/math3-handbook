---
title: Summary
---

- Abel's equation $\int_0^t (t - s)^{-\alpha} u(s) \, ds = f(t)$ with $0 < \alpha < 1$ has at most one solution in $L^1$. We multiply by $(x - t)^{\alpha - 1}$ and integrate, and only $\int_0^x u$ remains. A solution exists exactly when $\int_0^x f(t) (x - t)^{\alpha - 1} \, dt$ is absolutely continuous with the value 0 at 0 (@thm:abeq-inversion).
- For an absolutely continuous $f$ the solution is an integral of $f'$ plus a term with $f(0) \, t^{\alpha - 1}$ (@cor:abeq-smooth-data).
- The integral $J^\beta$ of order $\beta$ gives $\beta$ orders of smoothness (@prop:abeq-smoothing). Its singular values lie between two multiples of $n^{-\beta}$ (@thm:abeq-singular-values). So the inversion of $J^{1/2}$ is half as bad as a derivative.
- With a factor $k(t, s)$ that has $k(t, t) \ne 0$ the same second integration gives an equation of the first kind with a smooth kernel. So the solution is still unique, and it exists for smooth data (@thm:abeq-general).
- The curve on which the time of descent does not depend on the height is the cycloid (@thm:abeq-tautochrone).
- For a radial function the integrals over lines are $F(p) = 2 \int_p^\infty f(r) \frac{r \, dr}{\sqrt{r^2 - p^2}}$. The variables $b^2 - r^2$ and $b^2 - p^2$ make this Abel's equation with $\alpha = \frac12$, and $f(r) = -\frac1\pi \int_r^\infty \frac{F'(p) \, dp}{\sqrt{p^2 - r^2}}$ (@thm:abeq-radial-inversion).
- The mean $F_x(q)$ of the integrals over all lines at the distance $q$ from $x$ is the line transform of a radial function with the value $f(x)$ at its center. This gives Radon's formula $f(x) = -\frac1\pi \int_0^\infty \frac{F_x'(q)}{q} \, dq$ (@thm:abeq-radon). It needs also the lines that are far from $x$ (@ex:abeq-interior).
- The Fourier coefficients in the angle satisfy equations of Abel's type with a Chebyshev polynomial in the kernel (@thm:abeq-cormack). So the lines that miss a disc determine a continuous function of compact support outside the disc (@thm:abeq-support). Without a condition on the decay this is false (@ex:abeq-power-counterexample).
- $\lVert f \rVert_2^2 = \int_0^\pi \int |\sigma| \, |\hat g(\varphi, \sigma)|^2 \, d\sigma \, d\varphi$, and so the inversion of the Radon transform loses half a derivative (@thm:abeq-stability).
- The integral $\int p^m \, Rf(\varphi, p) \, dp$ is a homogeneous polynomial of degree $m$ in $\cos \varphi$ and $\sin \varphi$ (@prop:abeq-moments).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $T(h)$ | the time of descent from the height $h$ | @sec:abeq-opening |
| $S(y)$ | the length of the curve up to the height $y$ | @sec:abeq-opening |
| $J^\beta$ | the integral of order $\beta$, with the kernel $\frac{(t - s)^{\beta - 1}}{\Gamma(\beta)}$ | @sec:abeq-inversion |
| $L(x, s)$ | the kernel after the second integration | @sec:abeq-general |
| $Rf$ | the Radon transform of $f$. The number $Rf(\varphi, p)$ is the integral of $f$ over the line $x \cdot \theta = p$ with $\theta = (\cos \varphi, \sin \varphi)$ | @sec:abeq-radial |
| $F(p)$ | the line transform of a radial function | @sec:abeq-radial |
| $F_x(q)$ | the mean of the integrals over the lines at the distance $q$ from $x$ | @sec:abeq-radon |
| $f_l(r)$, $g_l(p)$ | the Fourier coefficients of $f$ and $Rf$ in the angle | @sec:abeq-support |
| $T_n$ | the Chebyshev polynomial with $T_n(\cos \psi) = \cos n\psi$ | @sec:abeq-support |
| $\hat g(\varphi, \sigma)$ | the Fourier transform of $Rf(\varphi, p)$ in $p$ | @sec:abeq-stability |
