---
title: Summary
---

- An integral $\int g \, e^{xf}$ with a large $x$ lives near a few points: maxima of a real exponent, stationary points and end points for an imaginary exponent, and saddle points for a holomorphic exponent (@sec:sdpt-opening).
- Laplace's method at an end point: if $\varphi(t) - \varphi(a) \sim \sum p_n (t - a)^{n+\mu}$ and $g(t) \sim \sum q_n (t - a)^{n+\alpha-1}$, then the integral of $g \, e^{-x\varphi}$ has an expansion in the powers $x^{-(n+\alpha)/\mu}$ (@thm:sdpt-laplace). The proof takes $\varphi$ as the variable and uses Watson's lemma.
- At an interior minimum $c$ the value is $e^{-x\varphi(c)} \sqrt{\frac{2\pi}{x\varphi''(c)}} \, \big( g(c) + \frac Ax + O(x^{-2}) \big)$ with an explicit $A$ (@cor:sdpt-interior). In $\mathbb{R}^d$ the factor is $\frac{(2\pi/x)^{d/2}}{\sqrt{\det H}}$ (@thm:sdpt-laplace-many).
- If $\varphi' \ne 0$, integration by parts gives the terms of the end points, of order $\frac1x$ (@prop:sdpt-endpoints). A stationary point $c$ gives $g(c) \, e^{ix\varphi(c) + i\sigma\pi/4} \sqrt{\frac{2\pi}{x|\varphi''(c)|}}$ and a full expansion (@thm:sdpt-stationary). At an end point the leading term is half of this (@cor:sdpt-half).
- At a saddle point $z_0$ with $f''(z_0) \ne 0$ the level set of $\operatorname{Re} f$ consists of two curves that cross at a right angle. Between them there are two valleys and two hills, and the path of steepest descent goes through the valleys (@prop:sdpt-saddle-shape).
- The method of steepest descent: if the path goes from one valley to the other through $z_0$ and $\operatorname{Re} f$ is lower on the rest, the integral is $e^{xf(z_0)} \sqrt{\frac{2\pi}{-xf''(z_0)}} \, \big( g(z_0) + O(\frac1x) \big)$ (@thm:sdpt-saddle). The direction of the path gives the sign of the root.
- With $\zeta = \frac23 x^{3/2}$ we have $\mathrm{Ai}(x) \sim \frac{e^{-\zeta}}{2\sqrt\pi \, x^{1/4}}$ and $\mathrm{Bi}(x) \sim \frac{e^\zeta}{\sqrt\pi \, x^{1/4}}$ with full expansions. On the negative axis the functions oscillate with the phase $\zeta - \frac\pi4$ (@thm:sdpt-airy).
- For fixed $\alpha > 0$ the Bessel function $J_n(n / \cosh\alpha)$ is exponentially small (@thm:sdpt-debye). At $\alpha = 0$ two saddle points meet, and $J_n(n)$ is of order $n^{-1/3}$ (@prop:sdpt-cauchy-bessel).
- An expansion can fail when a parameter moves the saddle point to an end point. A uniform expansion with $\operatorname{erfc}$ holds for all positions at the same time (@thm:sdpt-uniform-erfc). If two saddle points meet, Airy functions do this work (@rem:sdpt-cfu).
- The trapezoidal rule converges fast on a path of steepest descent (@sec:sdpt-computing). A saddle point counts only if the path must cross it (@pit:sdpt-not-crossed).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $I_n$ | the integral of $(1 - t^2)^n$ over $[-1, 1]$ | @sec:sdpt-opening |
| $\varphi$ | the real exponent or the phase, in $e^{-x\varphi}$ or $e^{ix\varphi}$ | @sec:sdpt-opening |
| $c_n$ | the coefficients of Laplace's expansion | @sec:sdpt-laplace |
| $\varphi_k$ | the derivative $\varphi^{(k)}(c)$ at the minimum | @sec:sdpt-laplace |
| $A$ | the coefficient of the first correction at an interior minimum | @sec:sdpt-laplace |
| $H$ | the Hessian matrix of $\varphi$ at the minimum | @sec:sdpt-laplace-use |
| $\sigma$ | the sign of $\varphi''$ at the stationary point | @sec:sdpt-stationary |
| $z_0$ | a saddle point of a holomorphic function | @sec:sdpt-paths |
| $\omega$ | the unit direction of the path at a saddle point | @sec:sdpt-paths |
| $\zeta$ | the variable $\frac23 x^{3/2}$ of the Airy functions | @sec:sdpt-airy |
| $u_k$ | the coefficients in the expansions of $\mathrm{Ai}$ and $\mathrm{Bi}$ | @sec:sdpt-airy |
| $C$ | the path of the integral for $\mathrm{Ai}$ | @sec:sdpt-airy |
| $D_\pm$ | the two paths of the integral for $\mathrm{Bi}$ | @sec:sdpt-airy |
| $h$ | the step of the trapezoidal rule | @sec:sdpt-computing |
| $N$ | the number of values in the trapezoidal rule | @sec:sdpt-computing |
