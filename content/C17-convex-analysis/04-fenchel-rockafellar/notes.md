---
title: Notes
---

## History

Fenchel defined the conjugate of a convex function in 1949 and proved that the conjugate of the conjugate gives the function back [@fenchel1949]. The duality of @sec:frdl-theorem with $A = I$ on $\mathbb{R}^n$ is in the notes of his Princeton lectures of 1951, for a convex and a concave function [@fenchel1953, Chapter III, Section 6]. Proposition 47 there asks only that both problems have feasible points. @ex:frdl-gap shows that this is not enough. A condition such as those of @prop:frdl-relative-interior is needed. Rockafellar's lectures of 1974 present the theorem through perturbations on paired spaces, with the value function of @sec:frdl-perturbation [@rockafellar1974]. Ekeland and Temam use the same frame for problems of the calculus of variations [@ekelandtemam1999, Chapter III].

The theorem of @sec:frdl-qualification has two sources. Ursescu proved in 1975 that a multifunction with a closed convex graph between Banach spaces is open over the algebraic interior of its range [@ursescu1975]. Robinson proved a regularity theorem for convex multivalued functions in 1976, for the stability of convex inequalities [@robinson1976]. Attouch and Brezis replaced the interior by a closed subspace in 1986 [@attouchbrezis1986].

Kantorovich used dual prices, his resolving multipliers, for problems of planning in 1939 [@kantorovich1939]. Sion proved the minimax theorem of @sec:frdl-minimax in 1958, for quasiconvex and quasiconcave functions on topological vector spaces [@sion1958]. Fan proved in 1953 a theorem for functions that are convexlike in one variable and concavelike in the other, on a compact Hausdorff space [@fan1953]. Komiya gave the elementary proof of @sec:frdl-minimax in 1988 [@komiya1988], and Mathlib formalizes it in the file Topology/Sion.lean. Toland proved the duality of @sec:frdl-toland for differences of convex functions in 1978 [@toland1978].

## Where it goes

Chapter 4 of C4 treats Lagrange duality in finite dimension, and this chapter is its version in Banach spaces. Section 4.8 of N7 gives the separation arguments that the proofs here refine. The transportation problem of C4 is the finite case of @thm:frdl-kantorovich. Chapter 5 of this volume treats monotone operators and proximal maps. Chapter 9 treats conic duality and facial reduction, for problems where the conditions of @sec:frdl-qualification fail.

## Other books

Rockafellar's lectures give a short account of duality through perturbations on paired spaces [@rockafellar1974]. Ekeland and Temam apply it to the calculus of variations and to convex integral functionals [@ekelandtemam1999]. Zălinescu treats the qualification conditions in general locally convex spaces, with Ursescu's theorem [@zalinescu2002].
