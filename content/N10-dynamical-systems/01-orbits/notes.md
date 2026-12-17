---
title: Notes
---

## History

Poincaré studied the integral curves of a vector field on a torus in the third part of his memoir on the curves defined by differential equations [@poincare1885]. He cut the torus along a closed curve that the integral curves cross, and he followed each point of the curve to its next crossing, its *conséquent*. This return map is the map of @thm:orb-poincare-map. He showed that it keeps the cyclic order of the points, and he measured its mean rotation, the number that Chapter 6 calls the rotation number. When the number is rational, closed integral curves exist; when it is irrational, there are none. A flow became a map of the circle, and the question of periodic solutions became a question about periodic points.

George Birkhoff made this point of view a subject. His book *Dynamical Systems* of 1927 [@birkhoff1927] studies the motions of a system in general, with the recurrent motions, the minimal sets and the wandering and nonwandering points. It works with the transformation of a surface of section into itself, the discrete form of the flow, and its title became the name of the subject.

The logistic map came to wide attention through Robert May's review of 1976 [@may1976]. He showed that the equation $x_{t+1} = a x_t (1 - x_t)$, a model of an insect population with separate generations, has fixed points, cycles of period $2^n$ and orbits without any pattern as $a$ grows. He asked that it be taught early, since a simple rule can give complicated behaviour. The cobweb diagram is the standard graphical tool of the first courses [@strogatz2018, Chapter 10]. The detection of a cycle with two pointers, one twice as fast as the other, is due to Floyd [@knuth1997, Section 3.1].

Robert Devaney's textbook [@devaney2003] first appeared in 1986. It made the dynamics of maps of the line and the circle a subject for undergraduates, with the doubling map, the quadratic family, symbolic dynamics and Newton's method as examples. Its definition of chaos, by transitivity, dense periodic points and sensitive dependence, is the subject of Chapter 10.

## Where it goes

Chapter 2 linearizes a map at a fixed point. A fixed point with no eigenvalue of modulus $1$ is hyperbolic, and near it the map is conjugate to its linear part. Chapter 3 gives the stable and unstable manifolds of such a point, and Chapter 4 asks which maps keep their conjugacy class under perturbation. The multiplier $4 + 2\mu - \mu^2$ of @ex:orb-logistic-two-cycle crosses $-1$ at $\mu = 1 + \sqrt6$, and Chapter 7 follows the cycles of period $2^n$ that are born there. The lifts and the degree of @sec:orb-circle lead to the rotation number of Chapter 6. The binary digits of the doubling map lead to the symbolic dynamics of Chapter 8, and its dense orbit and dense periodic points lead to chaos in Chapter 10.

## Other books

[@strogatz2018, Chapter 10] treats maps of the line at the level of this chapter, with fixed points, cobwebs and the logistic map, and its Chapter 8 has Poincaré maps. [@devaney2003, Chapter 1] covers orbits, graphical analysis, hyperbolicity, the quadratic family and maps of the circle in more detail, with many exercises. [@hirsch2013, Chapter 15] treats discrete dynamical systems after flows, with bifurcations, the logistic map and chaos.

Mathlib has the periodic points of a map: `Function.IsPeriodicPt f n x` says that $f^n(x) = x$, `Function.minimalPeriod` is the prime period, with the value $0$ for a point that is not periodic [@mathlib2026]. The set of periodic points is `Function.periodicPts`. `Function.Semiconj f ga gb` says that $f \circ g_a = g_b \circ f$, and `Function.Semiconj.iterate_right` passes it to the iterates, as in the proof of @thm:orb-conjugacy-keeps. `isFixedPt_of_tendsto_iterate` says that a limit of an orbit of a continuous map is fixed. `CircleDeg1Lift` is the type of lifts of circle maps of degree $1$, with the translation number of Chapter 6. @exr:orb-lean uses `Function.minimalPeriod_eq_prime`.
