---
title: Notes
---

## History

Mazur proved in 1933 that a closed linear manifold with no interior point of a convex body lies in a hyperplane that leaves the body on one side [@mazur1933]. His proof uses the Minkowski functional. He also showed that a closed convex set is weakly closed, in this form: a weak limit of a sequence is a norm limit of convex combinations of its terms. @cor:csep-mazur contains this result. Krein and Šmulian studied in 1940 the regularly convex sets in the dual of a Banach space [@kreinsmulian1940]. A set is regularly convex when an element of the space separates it from each point outside. They proved that a set is regularly convex when its intersection with each bounded regularly convex set is regularly convex, and this is @thm:csep-krein-smulian.

Bishop and Phelps published in 1961 a two-page note with the title "A proof that every Banach space is subreflexive" [@bishopphelps1961]. A space is subreflexive when the functionals that attain their norm are dense in the dual, and part 2 of @thm:csep-bishop-phelps gives this for any bounded closed convex set. James proved in 1964 that a Banach space is reflexive when each continuous linear functional attains its supremum on the unit sphere [@james1964]. Dieudonné published in 1966 a three-page note on the separation of convex sets [@dieudonne1966], and the closedness test @thm:csep-dieudonne carries his name. Borwein and Lewis wrote in 1992 on quasi-relative interiors and duality theory for partially finite convex programs [@borweinlewis1992].

## Where it goes

Chapter 2 uses dual pairs and support functions for conjugate functions. It proves the Fenchel-Moreau theorem by separating a point from an epigraph, as in the proof of @thm:csep-bipolar. It uses @thm:csep-core for the continuity of convex functions on a Banach space. Chapters 8 and 9 treat conic programs. There an image of a cone that is not closed, as in @ex:csep-image-not-closed, leads to a gap between the values of a program and its dual.

## Other books

Zălinescu treats convex analysis in general vector spaces, with the algebraic interior, closed sums and images, and constraint qualifications [@zalinescu2002]. Barbu and Precupanu treat convexity in Banach spaces with applications to optimization [@barbuprecupanu2012]. Phelps's lecture notes contain the Bishop-Phelps theorem and its uses for convex functions and monotone operators [@phelps1993]. In $\mathbb{R}^n$, Rockafellar's book treats recession cones and closed images in full [@rockafellar1970].

In Mathlib the separation theorems are `geometric_hahn_banach_open`, `geometric_hahn_banach_compact_closed` and `geometric_hahn_banach_point_closed` [@mathlib2026]. A closed convex set is the intersection of half-spaces by `iInter_halfSpaces_eq`. For a bilinear pairing, `LinearMap.polar` is the absolute polar of a set, and `PointedCone.dual` is the dual cone. In a Hilbert space, `ProperCone.hyperplane_separation'` separates a point from a closed convex cone. `ProperCone.relative_hyperplane_separation` is @thm:csep-farkas for a continuous linear map between Hilbert spaces.
