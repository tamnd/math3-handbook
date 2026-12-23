---
title: Notes
---

## History

Dedekind and Weber built the theory of algebraic functions of one variable with ideals, in the same way as the theory of algebraic numbers [@dedekindweber1882]. Their divisors are the first ones of this chapter: products of points of a curve. Weil wrote the foundations of algebraic geometry over an arbitrary field, with abstract varieties and an intersection theory [@weil1946]. Serre introduced the sheaves $\mathcal{O}(n)$ for varieties and proved that a coherent sheaf has enough sections after a large twist [@serre1955]. This theorem is the model for @def:lbd-ample. Auslander and Buchsbaum proved that each regular local ring has unique factorization [@auslanderbuchsbaum1959]. So on a regular scheme each Weil divisor is a Cartier divisor.

Grothendieck gave the general forms in the second part of the Éléments [@grothendieck1961a]. Proposition 4.2.3 describes the maps to a projective bundle by invertible quotients, and @thm:lbd-maps is the case of a free module. Definitions 4.4.2 and 4.5.3 introduce very ample and ample sheaves, and @thm:lbd-ample is contained in Proposition 4.5.10. Claborn proved that each abelian group is the class group of a Dedekind domain [@claborn1966]. Kleiman corrected a common description of the sheaf $\mathcal{K}$ on schemes that are not integral [@kleiman1979].

## Where it goes

Chapter 10 defines the canonical sheaf of a smooth scheme, and its divisor on a curve is the canonical divisor of G7 (Chapter 9). Chapter 12 uses the degree of line bundles on the fibres of a family. A10 has the cohomology of sheaves. There $\operatorname{Pic}(X)$ becomes a cohomology group, @eq:lbd-cocycle is its cocycle condition, and Serre's criterion decides ampleness by the vanishing of cohomology.

In Mathlib [@mathlib2026] `CommRing.Pic` is the Picard group of a ring, and `ClassGroup.equivPic` is @prop:lbd-dedekind for a domain. The order along a point of codimension one is `AlgebraicGeometry.Scheme.ord`. The Weil divisors are `AlgebraicGeometry.AlgebraicCycle.weilDivisors`, a part of the algebraic cycles. We did not find @thm:lbd-intersection, @thm:lbd-maps, @thm:lbd-ample or the class group of the cone there.

## Other books

Hartshorne has divisors in Chapter II, Section 6, and ample sheaves in Section 7 [@hartshorne1977]. His Weil divisors live on a Noetherian integral separated scheme that is regular in codimension one. It need not be normal. Görtz and Wedhorn treat divisors in Chapter 11 and ample sheaves in Chapter 13 [@gortzwedhorn2010]. Vakil has many examples of class groups and of maps to projective space [@vakil2025]. Eisenbud has the algebra of invertible modules and divisors in Chapter 11 [@eisenbud1995]. The Stacks project has ample sheaves on schemes that need not be Noetherian [@stacksproject2026].
