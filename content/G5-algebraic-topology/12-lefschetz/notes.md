---
title: Notes
---

## History

Brouwer proved in 1911 that each map of a closed ball into itself has a fixed point [@brouwer1911], with the degree he defined in the same paper. In that work he also approximated continuous maps by simplicial ones. Alexander used simplicial approximation in 1915 [@alexander1915] to prove that the Betti numbers of a complex depend only on its space. The theorem of Section 12.3 is the form of their method found in books today.

Lefschetz proved his theorem in 1926 for closed orientable manifolds [@lefschetz1926]. He counted the fixed points as the intersections of the graph of $f$ with the diagonal of $M \times M$, and computed that intersection number by traces on homology. Hopf proved the trace formula of @thm:lef-hopf-trace in 1929 [@hopf1929], and with it extended the theorem to all finite polyhedra, by the route of Section 12.4. Two years before, he had shown that the indices of a vector field on a closed manifold add up to the Euler characteristic [@hopf1927].

Artin and Mazur introduced the zeta function of the periodic points of a map in 1965 [@artin1965]. Smale asked in 1967 whether it is rational for the diffeomorphisms of his Axiom A [@smale1967], and Manning proved in 1971 that it is [@manning1971]. For the linear maps of tori, the Lefschetz numbers of Section 12.7 already give a rational function.

## Where it goes

The fixed point index is the local form of the theorem. For an isolated fixed point it is a local degree, and its sum over the fixed points of $f$ is $L(f)$. Hopf's theorem on vector fields is the case of a map near the identity, as the converse quoted after @thm:lef-euler suggests. On a closed manifold, the Lefschetz number is the intersection number of the graph with the diagonal, the point of view of Lefschetz's own proof. Poincaré duality (@thm:pdual-closed) and the intersection form (@def:pdual-intersection-form) make this precise. The Nielsen number of Section 12.5 is the start of a theory of the least number of fixed points in a homotopy class.

In Mathlib [@mathlib2026], a fixed point is `Function.IsFixedPt`, the set of fixed points is `Function.fixedPoints`, and a periodic point is `Function.IsPeriodicPt`, with `Function.minimalPeriod` for its least period. The formula $\det A = a d - b c$ of a $2 \times 2$ matrix is `Matrix.det_fin_two`, which @exr:lef-lean-cat uses for the cat map. Simplicial approximation, the Lefschetz number and the fixed point theorems of Brouwer and Lefschetz are not yet in Mathlib.

## Other books

Hatcher [@hatcher2002, Section 2.C] proves the theorem by simplicial approximation and the trace formula, as this chapter does, and his appendix shows that a compact manifold is a retract of a finite simplicial complex. Brown [@brown1971] covers the fixed point index and the Nielsen number of Section 12.5.
