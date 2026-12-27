---
title: Summary
---

- A scale is a sequence of functions $\varphi_n$ with $\varphi_{n+1} = o(\varphi_n)$. The expansion $f \sim \sum a_n \varphi_n$ means that for each $N$ the error after $N$ terms is $O(\varphi_N)$ (@def:asxp-scale, @def:asxp-expansion). It is a statement about a limit with a fixed number of terms, and the series may diverge.
- The coefficients are unique, and the function is not (@prop:asxp-unique). A function beyond all orders, such as $e^{-x}$ against the powers of $\frac1x$, changes no coefficient.
- Expansions in powers of $\frac1z$ can be added, multiplied and divided (@prop:asxp-algebra), and integrated (@prop:asxp-integration). They can be differentiated if the function is holomorphic in a sector, with a loss at its border (@thm:asxp-differentiation). An expansion that is uniform in all directions converges (@prop:asxp-convergent).
- Every sequence of coefficients belongs to a holomorphic function in the slit unit disc (@thm:asxp-borel-ritt).
- Watson's lemma: if $f(t) \sim \sum a_n t^{\lambda_n - 1}$ as $t \to 0+$, then $\int_0^\infty e^{-zt} f(t) \, dt \sim \sum a_n \Gamma(\lambda_n) z^{-\lambda_n}$ as $z \to \infty$, uniformly for $|\operatorname{Arg} z| \le \frac\pi2 - \delta$ (@thm:asxp-watson). A bound for the error of $f$ gives a bound for the error of the integral (@prop:asxp-watson-bound).
- If $f$ is holomorphic for $|\operatorname{Arg} t| < \beta$, the expansion holds for $|\operatorname{Arg} z| < \frac\pi2 + \beta - \delta$ (@thm:asxp-watson-sector). On a loop around the negative axis the factor is $\frac{1}{\Gamma(1 - \lambda_n)}$, and all real $\lambda_n$ are allowed (@thm:asxp-loop).
- For $q \sim 1 + \sum q_k x^{-k}$ the equation $w'' = qw$ has solutions $w_\pm \sim e^{\pm x} x^{\pm q_1/2} \sum a_k^\pm x^{-k}$. The decaying one is unique, and the growing one is unique up to a multiple of the decaying one (@thm:asxp-irregular). For $q \sim -1 + \sum q_k x^{-k}$ there are two solutions $w_\pm \sim e^{\pm ix} x^{\mp i q_1/2} \sum a_k^\pm x^{-k}$, each of them is unique, and they oscillate (@cor:asxp-oscillating).
- The error of Euler's series for $S(x)$ has the sign of the first omitted term and is smaller than it. The partial sum with $\lfloor \frac1x \rfloor$ terms has an error below $\frac{e}{\sqrt x} e^{-1/x}$ (@prop:asxp-euler-error).
- $S$ jumps by $-\frac{2\pi i}{y} e^{-1/y}$ across the cut at $-y$. Its continuation has the same expansion for $|\arg x| \le \frac{3\pi}2 - \delta$, and an exponential appears at $\arg x = \pi$ (@prop:asxp-euler-jump). This is the Stokes phenomenon.
- Iteration of $y = g(y)$ with a small derivative of $g$ gives expansions of roots: $x_k = k\pi + \frac{1}{k\pi} - \frac{4}{3(k\pi)^3} + O(k^{-5})$ for $x \tan x = 1$ (@prop:asxp-tangent-roots), and $W(y) = \ln y - \ln \ln y + \frac{\ln \ln y}{\ln y} + \cdots$ for $W e^W = y$ (@prop:asxp-lambert).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $S(x)$ | the integral $\int_0^\infty \frac{e^{-t}}{1 + xt} \, dt$ | @sec:asxp-opening |
| $s_N(x)$ | the sum of the first $N$ terms of $\sum (-1)^n n! \, x^n$ | @sec:asxp-opening |
| $\varphi_n$ | the functions of an asymptotic scale | @sec:asxp-definition |
| $f \sim \sum a_n \varphi_n$ | the series is an asymptotic expansion of $f$ | @sec:asxp-definition |
| $\operatorname{Arg} z$, $\operatorname{Log} z$ | the principal argument in $(-\pi, \pi]$ and the principal logarithm | @sec:asxp-borel-ritt |
| $I(x)$ | the integral $\int_0^\infty e^{-xt} \frac{dt}{\sqrt{t(1 + t)}}$ | @sec:asxp-watson |
| $H_{r,\eta}$ | the Hankel contour with the radius $r$ and rays at the angles $\pm(\pi - \eta)$ | @sec:asxp-loop |
| $J(x)$ | the loop integral $\frac{1}{2\pi i} \int e^{xt} f(t) \, dt$ | @sec:asxp-loop |
| $\kappa$, $\rho$, $a_k^\pm$ | the rate, the exponent and the coefficients of a solution at infinity | @sec:asxp-ode |
| $w_+$, $w_-$ | the two solutions of $w'' = qw$ with a given expansion | @sec:asxp-ode |
| $R_N(x)$ | the error $S(x) - s_N(x)$ | @sec:asxp-stokes |
| $S_\pm(-y)$ | the limits of $S$ at $-y$ from above and from below | @sec:asxp-stokes |
| $\tilde S$ | the continuation of $S$ to $\lvert \arg x \rvert < \frac{3\pi}2$ | @sec:asxp-stokes |
| $W(y)$ | Lambert's function, the solution of $W e^W = y$ | @sec:asxp-roots |
