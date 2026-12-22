---
title: Notes
---

## History

Weil treated products of abstract varieties and the extension of the field with a universal domain, one large algebraically closed field that contains all coordinates [@weil1946]. Grothendieck replaced it by the change of the base. In the first volume of the *Éléments* the fibre product has the central place, and a scheme over a base is the main object [@grothendieck1960]. This made a reduction modulo $p$ and an extension of the field two cases of one construction. The dimension formula of @exr:fpr-field-dimension was already in the *Éléments* of Grothendieck. Sharp gave a separate treatment of it [@sharp1977].

## Where it goes

The base change of this chapter is the ground for Part II. Chapter 5 asks for finiteness of a morphism, and Chapter 6 uses the diagonal and closed immersions. Chapter 8 describes closed subschemes by quasi-coherent sheaves of ideals. Chapters 10 and 11 study families whose fibres are smooth or change without jumps. The general notion of a pullback is in Chapter 5 of F6, and the tensor product is in Chapter 5 of A6.

In Mathlib [@mathlib2026] the fibre product is `CategoryTheory.Limits.pullback`, and @lem:fpr-affine is `AlgebraicGeometry.pullbackSpecIso`. Closed immersions are `AlgebraicGeometry.IsClosedImmersion`. The ideals of the reduced induced structure on a closed set are `AlgebraicGeometry.Scheme.IdealSheafData.vanishingIdeal`, and a scheme over a field with reduced base changes is `AlgebraicGeometry.GeometricallyReduced`.

## Other books

Hartshorne has fibre products, fibres and immersions in Chapter II, Section 3 [@hartshorne1977]. Görtz and Wedhorn treat fibre products in Chapter 4, and geometric properties of schemes over a field in Chapter 5 [@gortzwedhorn2010]. Vakil has a long list of examples of fibre products, and a careful account of the image of a morphism [@vakil2025]. Eisenbud and Harris compute many fibres and intersections with multiplicity [@eisenbudharris2000].
