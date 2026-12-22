---
title: Summary
---

- A conservation law $u_t + f(u)_x = 0$ says that the amount in an interval changes only by the flux through its ends. Smooth solutions can end in a finite time.
- An integral solution satisfies the equation after multiplication by test functions. A jump must have the speed $s = \frac{[f(u)]}{[u]}$ (@thm:pcs-rankine-hugoniot).
- Integral solutions are not unique. For convex $f$ a jump must go down, and for concave $f$ up. Data that jump the other way give a fan (@prop:pcs-fan).
- An entropy solution satisfies the inequalities @eq:pcs-entropy for all constants $k$ and takes its data in the mean. At a jump this is a condition on the chord of $f$ (@prop:pcs-entropy-jump).
- Two entropy solutions satisfy $\int |u - v| \, dx \le \int |g - h| \, dx$ at almost every time (@thm:pcs-kruzkov). So there is at most one.
- For uniformly convex $f$ the entropy solution is $u = (f')^{-1}(\frac{x - y}{t})$, where $y$ minimizes $tL(\frac{x - y}{t}) + G(y)$ (@thm:pcs-lax-oleinik).
- The Riemann problem has a shock or a fan as its solution (@thm:pcs-riemann). For integrable data the solution falls at least like $\frac{1}{\sqrt t}$ (@prop:pcs-decay).
- The Cole-Hopf transformation turns Burgers' equation with viscosity into the heat equation. As $\varepsilon \to 0$ its solutions tend to the entropy solution at almost every point (@thm:pcs-vanishing).
- A conservative scheme gives shocks with the right speed. The Godunov scheme is monotone and does not increase the total variation (@prop:pcs-godunov).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $f$ | the flux of a conservation law, a function of the value u | @sec:pcs-opening |
| $[q]$ | the jump of q across a curve, right limit minus left limit | @sec:pcs-integral |
| $Q(u, k)$ | the flux of Kruzkov's entropy with the constant k | @sec:pcs-entropy |
| $u^\varepsilon$ | the solution with the viscosity ε | @sec:pcs-burgers |
