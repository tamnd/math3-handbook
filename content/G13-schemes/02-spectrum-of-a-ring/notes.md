---
title: Notes
---

## History

Dedekind and Weber treated an algebraic curve in 1882 by the ideals of a ring of functions, as in number theory [@dedekindweber1882]. A point is for them a rule that gives a value to each function of the field. Krull studied the chains of prime ideals in any commutative ring in 1928 [@krull1928b]. Zariski put a topology on the set of all valuations of a function field, and proved in 1944 that this space is quasi-compact [@zariski1944].

Grothendieck took all prime ideals of any commutative ring as points, and added the structure sheaf [@grothendieck1960]. This is the first chapter of his *Éléments de géométrie algébrique*. Mumford's lecture notes contain the picture of $\operatorname{Spec}\mathbb{Z}[x]$ as a plane over the line $\operatorname{Spec}\mathbb{Z}$ [@mumford1999]. We draw it in @fig:aff-zx with computed points. Hochster found in 1969 which topological spaces are spectra of rings [@hochster1969]. The finite case is @exr:aff-finite-space.

## Where it goes

Chapter 3 glues affine schemes to schemes. Chapter 4 makes the fibre of @prop:aff-fibre a fibre product, and defines closed subschemes in general. Chapter 8 turns @thm:aff-exact into a sheaf for each module, and Chapter 10 studies the tangent vectors that $\operatorname{Spec} k[\varepsilon]$ carries. G14 measures by cohomology why the punctured plane is not affine. The comparison with varieties starts in G7 (@sec:vspc-link-g13).

In Mathlib [@mathlib2026] the spectrum as a scheme is `AlgebraicGeometry.Spec`, and $D(f)$ is `PrimeSpectrum.basicOpen`. The adjunction of @thm:aff-adjunction is `AlgebraicGeometry.ΓSpec.locallyRingedSpaceAdjunction`, and the duality of @cor:aff-duality is `AlgebraicGeometry.AffineScheme.equivCommRingCat`. The isomorphism $u_X$ of an affine scheme is `AlgebraicGeometry.Scheme.isoSpec`.

## Other books

Hartshorne has this material in Chapter II, Section 2 [@hartshorne1977]. Eisenbud and Harris explain nilpotents, intersections and schemes over $\mathbb{Z}$ with many pictures in their Chapters I and II [@eisenbudharris2000]. Mumford's Chapter II is short and close to geometry. Vakil treats the points and the sheaf in his Chapters 3 and 4, with many exercises [@vakil2025].
