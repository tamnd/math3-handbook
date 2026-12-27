---
title: Notes
---

## History

Skorokhod built solutions of stochastic equations with continuous coefficients as limits in law of approximations, and represented the limits on one probability space [@skorokhod1961], [@skorokhod1965]. This is the method of Section 6.5. Tanaka studied the absolute value of Brownian motion through its local time [@tanaka1963], and the equation driven by the sign of the solution goes back to this work. Stroock and Varadhan posed the martingale problem for a second-order operator and proved that it is well posed for continuous, uniformly elliptic $a$ and bounded $b$ [@stroockvaradhan1969]. Their book develops the theory, with the strong Markov property [@stroockvaradhan1979]. Yamada and Watanabe proved pathwise uniqueness in dimension one under a modulus condition, and showed that weak existence with pathwise uniqueness gives a strong solution [@yamadawatanabe1971]. Zvonkin removed a bounded measurable drift by a change of the space variable [@zvonkin1974]. Engelbert and Schmidt found the exact conditions for weak existence and uniqueness in law of $dX_t = \sigma(X_t) \, dB_t$ [@engelbertschmidt1985].

## Where it goes

Chapter 7 builds weak solutions of $dX_t = b(X_t) \, dt + dB_t$ for bounded Borel $b$ by a change of measure, with no continuity of $b$. Chapter 9 proves Tanaka's formula, and Section 9.7 uses it to show that no solution of @eq:wsol-tanaka is adapted to the completed filtration of $B$. Chapter 12 studies the generator $\mathcal{L}$ and the semigroup of a diffusion, and joins the martingale problem of Section 6.4 with the backward equation of Section 6.6.

## Other books

[@karatzasshreve1991, Sections 5.3 and 5.4] treats weak solutions, the theorem of Yamada and Watanabe, and the martingale problem, with the existence and the strong Markov property for well-posed problems. [@revuzyor1999, Chapter IX] gives weak solutions, Tanaka's example and pathwise uniqueness in dimension one. [@stroockvaradhan1979] is the standard work on the martingale problem. [@ethierkurtz1986, Chapter 4] treats the martingale problem for general generators, with jump processes. [@ikedawatanabe1989, Chapter IV] proves Skorokhod's existence theorem and the theorem of Yamada and Watanabe.

Mathlib has `MeasureTheory.Martingale`, the property asked of $M^f$ in @def:wsol-martingale-problem, and `ODE_solution_unique`, the uniqueness of solutions of an ordinary differential equation with a Lipschitz right side; @exr:wsol-peano-lean shows that it fails without the Lipschitz condition. Mathlib has no stochastic integral, no weak solutions and no martingale problem at the commit used for this volume [@mathlib2026].
