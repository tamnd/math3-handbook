---
title: Notes
---

## History

Hartogs found in 1906 that some domains have no function that stops at the boundary. Cartan and Thullen proved in 1932 that the domains of holomorphy are the holomorphically convex ones [@cartanthullen1932]. The history in this part follows the chronicle of Noguchi, where not said otherwise [@noguchi2018]. Behnke and Thullen wrote a survey of the theory in 1934, and it names three open problems: the problem of Levi, the problems of Cousin and the approximation of functions. Oka solved them between 1936 and 1953, and holomorphic convexity was one of his tools.

The step from $K$ to the hull by Cauchy's estimates, as in @lem:dhol-radius, is often called the argument of Cartan and Thullen. The survey of Merker and Porten uses it under this name [@merkerporten2006].

The same history describes the idea behind @prop:dhol-oka-map: embed a domain into a polydisc of higher dimension, extend the problem to the polydisc, and solve it there. Oka used this in his first papers.

## Where it goes

Chapter 4 replaces the functions $\lvert f \rvert$ by a larger class of functions. This gives a condition of convexity that one can test near each boundary point. More functions give smaller hulls, so by @thm:dhol-cartan-thullen each domain of holomorphy satisfies it. Chapters 5 and 6 prove that this condition is sufficient.

Section 6.5 approximates functions near a compact set that is its own hull. There the analytic polyhedra of @cor:dhol-polyhedra return. In Chapter 10 holomorphic convexity becomes a part of the definition of a class of complex manifolds.

## Link: convex sets

The proofs in this chapter use the separation of a point from a closed convex set two times: in part 2 of @prop:dhol-hull, and in @thm:dhol-reinhardt for the logarithms. N7 proves the separation theorem in all normed spaces, @cor:hahn-closed-convex. Holomorphic convexity repeats the idea of N7 with other functions: a set is convex if each point outside can be separated from it, and the class of functions decides what convex means.

## Other books

The books of Hörmander [@hormander1990], Range [@range1986] and Krantz [@krantz2001] have chapters on domains of holomorphy and holomorphic convexity.

## Lean

Mathlib has convex hulls as `convexHull` and the separation of a point from a closed convex set as `geometric_hahn_banach_closed_point`. The form for complex linear functions is `RCLike.geometric_hahn_banach_closed_point` [@mathlib2026]. We did not find holomorphically convex hulls, domains of holomorphy or the theorem of Cartan and Thullen there. In @exr:dhol-lean the convex hull and the entire functions meet, and this is part 2 of @prop:dhol-hull.
