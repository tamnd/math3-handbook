---
title: Notes
---

## History

Alexandrov compared triangles in metric spaces with triangles in the plane in 1951 [@alexandrov1951]. Bruhat and Tits used the inequality @eq:catz-cn in 1972 to find fixed points of groups that act on buildings [@bruhattits1972]. Gromoll and Wolf [@gromollwolf1971] and Lawson and Yau [@lawsonyau1972] proved the flat torus theorem for manifolds. In 1987 Gromov introduced the name CAT(0) and the link condition [@gromov1987]. Alexander and Bishop proved @thm:catz-cartan-hadamard for geodesic spaces in 1990 [@alexanderbishop1990].

A torsion-free group that acts geometrically on $E^3$ gave a surprise in 2021. Gardam found a unit that is not trivial in the group ring of
$$ P = \langle a, b \mid b^{-1}a^2b = a^{-2}, \ a^{-1}b^2a = b^{-2} \rangle $$
over the field with two elements [@gardam2021]. It was the first counterexample to a conjecture of Kaplansky on units.

## Where it goes

Chapter 11 treats complexes of cubes, for which the link condition is combinatorial. G8 has the manifolds with $K \leq 0$ and the symmetric spaces, G30 has their lattices and G25 has the buildings.

## Other books

Bridson and Haefliger is the standard text, and our proofs follow it often [@bridsonhaefliger1999, Chapters II.1 to II.7]. For another view see [@drutukapovich2018, Chapter 3].

Mathlib has the parallelogram law `parallelogram_law_with_norm` and the nearest point of a convex set in an inner product space, `exists_norm_eq_iInf_of_complete_convex` [@mathlib2026]. We found no CAT(0) space there.
