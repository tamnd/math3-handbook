---
title: Summary
---

- *Stiffness.* A problem is stiff when stability, not accuracy, limits the step of an explicit method, so that an implicit method solves it with much less work. Its Jacobian has eigenvalues with large negative real parts next to the slow ones, as in Robertson's problem @eq:stf-robertson.
- *Stability function.* On the test equation $y' = \lambda y$ (@def:stf-test-equation) a Runge-Kutta method gives $y_1 = R(z) y_0$ with $z = h \lambda$ (@def:stf-stability-function). $R$ is a polynomial for explicit methods and a rational function for implicit ones (@thm:stf-stability-function). For a diagonalizable linear system the method is stable when every $h \lambda_k$ lies in the region (@prop:stf-linear-system).
- *Regions.* The region of absolute stability $\mathcal{S}$ is the set of $z$ where the solutions of the test equation stay bounded (@def:stf-region). For a multistep method its boundary lies on the boundary locus (@prop:stf-boundary-locus). Adams regions are small and bounded, and BDF regions are the outside of a bounded set.
- *A-stability.* A method is A-stable when its region contains the left half plane (@def:stf-a-stable), L-stable when also $R(\infty) = 0$ (@def:stf-l-stable), and A($\alpha$)-stable when the region contains a sector around the negative axis (@def:stf-a-alpha). Explicit methods have bounded regions and are never A-stable (@thm:stf-explicit-not-a-stable). For a rational $R$ without poles in the left half plane the imaginary axis decides (@prop:stf-maximum-principle).
- *Second barrier.* An A-stable linear multistep method has order at most 2, and of order 2 it has the error constant $C \le -\frac{1}{12}$, with equality for the trapezoidal method (@thm:stf-second-barrier). Order stars give a second view of this result.
- *Implicit Runge-Kutta methods.* Collocation methods have the stability function $N/D$ and order $s + r$ when $M$ is orthogonal to the polynomials of degree below $r$ (@def:stf-collocation, @thm:stf-collocation-order). The Gauss methods have order $2 s$ and are A-stable (@thm:stf-gauss-a-stable), and the Radau IIA methods have order $2 s - 1$ and are L-stable (@prop:stf-radau-l-stable). Each step solves a system of size $s n$ by simplified Newton.
- *Practice.* On Robertson's problem Radau IIA of order 5 needs 23 steps, BDF2 393 steps, and the explicit Dormand-Prince pair 36140 steps. Codes for stiff problems use BDF methods with a change of order, or implicit Runge-Kutta methods such as Radau IIA.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $R(z)$ | the stability function of a method, the factor with $y_1 = R(z) y_0$ on the test equation $y' = \lambda y$, $z = h\lambda$ | @sec:stf-regions |
| $\mathcal{S}$ | the region of absolute stability of a method, the set of $z$ in $\mathbb{C}$ for which its solutions of $y' = \lambda y$ with $h \lambda = z$ stay bounded | @sec:stf-regions |
