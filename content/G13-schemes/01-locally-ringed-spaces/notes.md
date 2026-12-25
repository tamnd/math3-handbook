---
title: Notes
---

## History

Leray introduced sheaves in 1946, in short notes on the homology of a continuous map [@leray1946]. His sheaves gave a module to each closed set of a space. In a talk of 1951, Cartan defines a sheaf by its stalks: a space with a projection to the base that is locally a homeomorphism. He attributes this form of the definition to Lazard [@cartan1951].

Serre brought sheaves into algebraic geometry in 1955 [@serre1955]. An algebraic variety in his paper is a space with a sheaf of functions with values in an algebraically closed field, glued from affine pieces. Grothendieck kept the space and the sheaf, and gave up the condition that the sections are functions with values in one field [@grothendieck1960]. The preliminary chapter of his book contains sheaves on a basis, the gluing of sheaves and ringed spaces.

Gelfand and Kolmogorov proved in 1939 that a compact Hausdorff space is determined by its ring of continuous functions [@gelfandkolmogorov1939]. You prove this in @exr:lrs-gelfand, where the points come back as maximal ideals.

## Where it goes

Chapter 2 defines a sheaf of rings on the spectrum of a ring with @thm:lrs-basis, and there $X_f$ is the basic open set $D(f)$. Chapter 3 defines schemes and glues them with @thm:lrs-glue-spaces. The line bundles of Chapter 9 are glued by units, as the sheaf of @ex:lrs-twisted is glued by signs. Chapter 12 describes a scheme by the morphisms into it, and it starts from @prop:lrs-glue-morphisms.

A direct image can lose the exactness on the right (@ex:lrs-not-exact). Volume A10 measures the loss by the cohomology groups of a sheaf, and there the flasque sheaves of @exr:lrs-flasque have no higher cohomology.

In Mathlib [@mathlib2026] a sheaf on a space is `TopCat.Sheaf`, and its stalks are `TopCat.Presheaf.stalk`. The spaces of this chapter are `AlgebraicGeometry.RingedSpace` and `AlgebraicGeometry.LocallyRingedSpace`, and the open set $X_f$ is `AlgebraicGeometry.RingedSpace.basicOpen`. The condition on a homomorphism of rings is `IsLocalHom`.

## Other books

Hartshorne treats sheaves in Chapter II, Section 1, and locally ringed spaces at the start of his Section 2 [@hartshorne1977]. Vakil gives sheaves his Chapter 2, with many small exercises [@vakil2025]. Görtz and Wedhorn treat sheaves and locally ringed spaces in their Chapter 2, together with the spectrum of a ring [@gortzwedhorn2010]. The chapter "Sheaves on Spaces" of the Stacks Project has full proofs, also for a basis that is not closed under finite intersections (tag 009H) [@stacksproject2026].
