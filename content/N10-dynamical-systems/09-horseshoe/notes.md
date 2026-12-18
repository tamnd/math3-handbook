---
title: Notes
---

## History

Cartwright and Littlewood studied the van der Pol equation with a large parameter and a periodic forcing. They found that for some parameters it has periodic solutions of two widely different periods side by side [@cartwright1945]. Levinson simplified their equation to a piecewise linear one and found infinitely many periodic solutions, coded by sequences of symbols [@levinson1949]. Smale's horseshoe grew out of his reading of Levinson's paper.

Smale's paper of 1965 [@smale1965] proved that a diffeomorphism with a transverse homoclinic point has an iterate conjugate to a shift on a Cantor set, and so infinitely many periodic points. Poincaré had seen the tangle of a transverse homoclinic orbit in the three body problem [@poincare1890], and Birkhoff had found periodic orbits that accumulate on such a point. Smale's survey of 1967 [@smale1967] set out the programme of hyperbolic sets: Axiom A, the spectral decomposition and the structural stability conjecture. Anosov's memoir of the same year [@anosov1967] proved that the diffeomorphisms now named after him, and the geodesic flows of manifolds of negative curvature, are structurally stable.

Hénon proposed his map in 1976 as a simple model of the Poincaré map of the Lorenz equations [@henon1976], and he found its attractor by numerical experiment. Devaney and Nitecki found the parameters at which it has a horseshoe [@devaney1979]. Moser's lectures [@moser1973] proved the theorem of Smale and Birkhoff by a conjugacy to the shift on sequences, and applied it to the three body problem.

## Where it goes

Chapter 10 measures the chaos of the horseshoe by its topological entropy $\log 2$, and returns to the Hénon attractor and the Lorenz attractor with Lyapunov exponents. Chapter 11 studies the averages of functions along orbits, and the shift of Chapter 8 is one of its examples. The structural stability of hyperbolic sets, of which @thm:hors-persistence is a case, leads to the theory of Axiom A diffeomorphisms [@smale1967] and to the stability conjecture, proved by Robbin, Robinson and Mañé.

## Other books

[@katok1995, Chapter 6] treats hyperbolic sets, the cone fields, the stable manifolds, the lambda lemma and the theorem of Smale and Birkhoff in any dimension. [@katok1995, Chapter 18] treats the local product structure and the structural stability of hyperbolic sets. [@guckenheimer1983, Chapter 5] gives the horseshoe and the theorem of Smale and Birkhoff, and [@guckenheimer1983, Chapter 6] the theorem of Shilnikov and the homoclinic explosion of the Lorenz equations, with an eye on applications. [@devaney2003, Part Two] develops the horseshoe and the Hénon map at the level of this chapter. [@palis1982, Chapter 2] proves the lambda lemma and the theorem of Hartman and Grobman. [@moser1973] gives the coding by sequences and its use in celestial mechanics.

Mathlib has no hyperbolic sets and no stable manifolds. It has the pieces that the statements of this chapter use. Mathlib writes a conjugacy as `Function.Semiconj f ga gb`, which says that $f \circ g_a = g_b \circ f$. The periodic points and their prime periods are `Function.IsPeriodicPt f n x` and `Function.minimalPeriod f x`. `cantorSet` is the middle thirds Cantor set $C$. The shifts are in `SymbolicDynamics.FullShift`, as in Chapter 8. @exr:hors-lean checks the inverse of the Hénon map.
