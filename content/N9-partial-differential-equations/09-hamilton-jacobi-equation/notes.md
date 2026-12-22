---
title: Notes
---

## History

Lagrange reduced linear and nonlinear equations of the first order to ordinary equations in the 1770s [@lagrange1779]. Charpit found a general method for two variables in a paper of 1784 that was not printed. Monge saw the geometry of cones, strips and characteristics behind the formulas. Demidov tells this history [@demidov1982]. Clairaut's equation comes from a memoir for the year 1734 [@clairaut1734].

Hamilton began with optics. His memoir of 1828 describes a system of rays by one function whose level surfaces are normal to the rays [@hamilton1828]. This is the eikonal equation (@exr:phj-hamilton1828).

The minimum formula has its origin in the study of shocks. Hopf solved $u_t + uu_x = \mu u_{xx}$ in 1950 and let $\mu$ go to $0$ [@hopf1950]. Lax gave the formula for a scalar conservation law with a convex flux in 1957 [@lax1957], and Hopf treated the Hamilton-Jacobi equation in several variables in 1965 [@hopf1965]. In 1983 Crandall and Lions found the notion of solution that works without convexity [@crandalllions1983].

## Where it goes

For $n = 1$ the slope $w = u_x$ of a solution of $u_t + H(u_x) = 0$ satisfies the conservation law $w_t + H(w)_x = 0$. A corner of $u$ is a jump of $w$, that is a shock. Chapter 10 starts from this remark: the Hopf-Lax formula gives the solution of the conservation law, and semiconcavity becomes the condition that selects it. N11 defines weak solutions of equations of the second order. N17 has the theory of viscosity solutions.

## Other books

[@evans2010, Sections 3.1 to 3.3] covers envelopes, characteristics and the Hopf-Lax formula, and our uniqueness proof follows the plan of the proof there. [@john1982, Chapter 1] has the geometry of strips and cones in two variables. [@couranthilbert1962, Chapter II] is a long account of the classical theory, with complete integrals and focal curves.

Mathlib has no theory of nonlinear equations of the first order [@mathlib2026]. It contains the two tools that are hardest to prove by hand. Rademacher's theorem is `LipschitzWith.ae_differentiableAt`, in any finite dimension. The local inverse in the proof of @thm:phj-local is `HasStrictFDerivAt.toOpenPartialHomeomorph`.
