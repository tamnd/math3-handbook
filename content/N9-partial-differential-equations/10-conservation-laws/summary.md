---
title: Summary
---

- A conservation law $u_t + f(u)_x = 0$ says that the amount in an interval changes only by the flux through its ends. Smooth solutions can end in a finite time.
- In an integral solution a jump must have the speed $s = \frac{[f(u)]}{[u]}$ (@thm:pcs-rankine-hugoniot).
- Integral solutions are not unique. For strictly convex $f$ a jump must go down, and for strictly concave $f$ up. Data that jump the other way give a fan (@prop:pcs-fan).
- An entropy solution satisfies the inequalities @eq:pcs-entropy for all constants $k$ and takes its data in the mean. At a jump this is a condition on the chord of $f$ (@prop:pcs-entropy-jump).
- Two entropy solutions never move apart in the mean, so there is at most one (@thm:pcs-kruzkov).
- For uniformly convex $f$ the entropy solution is $u = (f')^{-1}(\frac{x - y}{t})$, where $y$ minimizes $tL(\frac{x - y}{t}) + G(y)$ (@thm:pcs-lax-oleinik).
- The Riemann problem has a shock or a fan as its solution (@thm:pcs-riemann). For uniformly convex $f$ and bounded, integrable data the solution falls at least like $\frac{1}{\sqrt t}$ (@prop:pcs-decay).
- The Cole-Hopf transformation gives the heat equation. As $\varepsilon \to 0$ the solutions with viscosity tend to the entropy solution at almost every point (@thm:pcs-vanishing).
- A conservative scheme gives shocks with the right speed. The Godunov scheme is monotone and does not increase the total variation (@prop:pcs-godunov).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $f$ | the flux of a conservation law, a function of the value $u$ | @sec:pcs-opening |
| $u_-$ | the limit of $u$ from the left at a jump | @sec:pcs-integral |
| $u_+$ | the limit of $u$ from the right at a jump | @sec:pcs-integral |
| $[q]$ | the jump of $q$ across a curve, the right limit minus the left limit | @sec:pcs-integral |
| $Q(u, k)$ | the flux of the entropy of Kruzkov with the constant $k$ | @sec:pcs-entropy |
| $A(y; x, t)$ | the function whose minimum over $y$ gives the solution at $(x, t)$ | @sec:pcs-lax-oleinik |
| $N_t$ | the countable set of points $x$ with more than one minimum point at the time $t$ | @sec:pcs-lax-oleinik |
| $u^\varepsilon$ | the solution with the viscosity $\varepsilon$ | @sec:pcs-burgers |
| $F(a, b)$ | the flux between two cells with the values $a$ and $b$ | @sec:pcs-godunov |
| $U_j^k$ | the computed mean over the cell number $j$ at the time $k \tau$ | @sec:pcs-godunov |
