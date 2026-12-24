---
title: Notes
---

## History

Poincaré introduced limit cycles in his memoir on the curves defined by a differential equation, published in four parts from 1881 to 1886 [@poincare1881a]. He called them cycles limites: closed integral curves that the other curves approach as spirals. He showed that a curve that stays in a ring between two closed curves without contact, which the curves of the field cross in one direction, approaches a closed curve in the ring. This is the annulus form of @thm:pbt-trapping. He worked with polynomial fields, for which the singular points are finite in number.

Ivar Bendixson proved the general theorem in 1901 [@bendixson1901]. He studied the limit points of a half integral curve in a bounded region. He showed that they form a closed integral curve unless singular points lie among them, and he described the limit sets that contain singular points. His argument uses the separation of the plane by a closed curve, which Jordan had stated in 1887 [@jordan1887] and which Veblen proved rigorously in 1905 [@veblen1905]. The same paper contains the criterion of Bendixson of Chapter 11.

Balthasar van der Pol studied the triode oscillator in 1926 [@vanderpol1926]. He drew the integral curves of his equation by isoclines and found a single closed curve for each value of the parameter. He followed its change from a near circle to the slow phases and jumps of what he called relaxation oscillations. He also proposed such oscillations as models of the heartbeat. Alfred Liénard proved two years later that the closed curve exists and is unique, for the class of equations that now bears his name [@lienard1928]. He worked in the plane of $x$ and $y = x' + F(x)$ used in @sec:pbt-trapping.

E. E. Sel'kov proposed his model of glycolysis in 1968 [@selkov1968], to explain the oscillations of the concentrations of the intermediate products that had been observed in yeast extracts. Edward Lorenz found in 1963 that the solutions of his three equations from a model of convection are neither periodic nor convergent, and that small differences in the initial state grow [@lorenz1963]. Warwick Tucker proved in 2002, with the help of a computer, that the Lorenz attractor exists.

## Where it goes

The Poincaré map is the bridge from flows to maps. N10 studies it in any dimension, where a periodic orbit is hyperbolic when no Floquet multiplier other than $1$ lies on the unit circle, and the stable manifold theorem describes the solutions near it. The same volume treats the structural stability of planar flows, the flows on the torus of @sec:pbt-next and the Hopf bifurcation. In that bifurcation a limit cycle is born from a focus as the trace of the Jacobian matrix changes sign. Hilbert's sixteenth problem asks for a bound on the number of limit cycles of a polynomial system of a given degree. The finiteness of the number of cycles of a single polynomial system was proved only around 1990. Even for degree $2$ no refereed proof of a bound for all systems is known as of December 2026. A preprint of OpenAI, dated September 24, 2026, claims that for each degree there is such a bound [@openai2026ac], and this chapter does not use it. The computation of periodic orbits by shooting and by collocation belongs to C1.

## Other books

[@strogatz2018, Chapter 7] treats limit cycles at the level of this chapter. It rules out closed orbits, proves their existence with trapping regions for the glycolysis model, states Liénard's theorem and computes relaxation oscillations. Its Chapter 8 has Poincaré maps. [@hirsch2013, Chapter 10] proves the Poincaré-Bendixson theorem with local sections and flow boxes, and Chapter 12 proves the existence and uniqueness of the van der Pol cycle. [@teschl2012, Chapter 7] proves the theorem for planar flows, and Chapter 12 treats the Poincaré map and the stability of periodic solutions.

Mathlib has $\omega$-limit sets for any action of a monoid with a filter: `omegaLimit`, with `isClosed_omegaLimit`, `Flow.isInvariant_omegaLimit` for flows and `nonempty_omegaLimit_of_isCompact_absorbing` [@mathlib2026]. Periodic points of a map are `Function.IsPeriodicPt`. It has neither the Jordan curve theorem nor transversals, and so not the Poincaré-Bendixson theorem. @exr:pbt-lean uses `mem_omegaLimit_iff_frequently` and `hasDerivAt_const`.
