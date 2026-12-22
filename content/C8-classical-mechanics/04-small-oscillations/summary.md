---
title: Summary
---

- The equilibria of a natural system are the critical points of $U$ (@prop:sosc-equilibria). A strict local minimum is stable (@thm:sosc-lagrange-dirichlet). A critical point with a negative definite Hessian is unstable (@prop:sosc-maximum-unstable).
- The quadratic parts of $T$ and $U$ give the linear equations $T_0q'' + U_0q = 0$ (@prop:sosc-linearized). They do not prove stability.
- One basis makes both quadratic parts diagonal (@thm:sosc-normal-modes). A positive root of $\det(U_0 - \lambda T_0) = 0$ gives a normal mode with $\nu = \sqrt\lambda$, and the root $0$ gives $a + bt$.
- Two modes with close frequencies give beats with the period $2\pi/(\nu_2 - \nu_1)$. The modes of a chain are sine waves (@prop:sosc-chain).
- The numbers $\lambda_k$ are min-max values of $U_2/T_2$ (@prop:sosc-minmax). More stiffness raises them (@prop:sosc-stiffer). One constraint gives new ones between the old ones, with equality possible (@prop:sosc-interlace).
- A periodic force excites each mode separately. Without friction there is no periodic motion at resonance (@prop:sosc-forced).
- For a periodic coefficient the trace of the monodromy matrix decides, except when it is $\pm2$ (@prop:sosc-trace). The upright pendulum on a fast pivot is stable in the linear equation near the condition $d^2\Omega^2 > 2g\ell$, for small $d/\ell$ (@prop:sosc-kapitza).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $T_0$, $U_0$ | the matrices of the quadratic parts at an equilibrium | @sec:sosc-linearization |
| $T_2$, $U_2$, $L_2$ | the quadratic parts and the linearized Lagrangian | @sec:sosc-linearization |
| $\lambda_k$, $\nu_k$ | the roots of @eq:sosc-secular and the normal frequencies | @sec:sosc-normal-modes |
| $s_k$, $y_k$ | the shapes and the normal coordinates | @sec:sosc-normal-modes |
| $R(x)$ | the quotient $U_2(x)/T_2(x)$ | @sec:sosc-rayleigh |
| $\Omega$, $\gamma$, $f$ | the rate of a force or a pivot, the friction and the force | @sec:sosc-forced |
| $c(t)$, $\tau$, $M$ | the periodic coefficient, its period and the monodromy matrix | @sec:sosc-parametric |
| $z$, $d$ | the height of the pivot and its amplitude | @sec:sosc-parametric |
