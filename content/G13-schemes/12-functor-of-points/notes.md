---
title: Notes
---

## History

Yoneda's paper of 1954 is about Ext groups of modules [@yoneda1954]. Mac Lane named the lemma after him. The first part of the Éléments defines points of a scheme with values in another scheme [@grothendieck1960, Section 3.4], and the third part has a section on representable functors [@grothendieck1961, Chapter 0, Section 8]. In May 1961 Grothendieck gave a talk on Hilbert schemes in the Séminaire Bourbaki [@grothendieck1961b]. It constructs schemes from their functors: the scheme of quotients of a coherent sheaf, and as a special case the Hilbert scheme. Its Corollary 5.3 finds their tangent spaces.

In a talk of 1962 Cartier defined an algebraic group as a representable functor from commutative algebras to groups [@cartier1962]. This is the point of view of @sec:fop-groups.

## Where it goes

The Yoneda lemma and universal elements are in F6, Chapter 4. G7, Chapter 10, treats the Grassmannian over a field with its equations. In this volume the circle began as a set of solutions. The chapter used the points of Chapter 3, the fibre products of Chapter 4, the valuative criterion of Chapter 6 and the lifting property of Chapter 10. That property is a statement on functors: for a smooth scheme the points lift locally along nilpotent thickenings (@thm:smo-lifting).

A10 has the cohomology of sheaves, and G14 applies it to schemes. With it one can compute the tangent space of the Picard scheme. A11 studies affine group schemes, G19 takes étale maps as covers, G23 treats stacks, and X6 treats condensed sets.

In Mathlib [@mathlib2026] we found no theorem that corresponds to @thm:fop-grassmannian, @prop:fop-tangent-grassmannian or @prop:fop-points-on-line. The file `Mathlib/AlgebraicGeometry/Sites/Representability.lean` has the general theorem on representable functors, and `AlgebraicGeometry/Group/Affine.lean` compares affine group schemes with Hopf algebras.

## Other books

Chapter VI of Eisenbud and Harris is a friendly introduction to functors of points, with tangent spaces and Hilbert schemes [@eisenbudharris2000]. Görtz and Wedhorn use functors from the start, and their Chapter 8 proves the theorem on representable functors and constructs the Grassmannian [@gortzwedhorn2010]. Mumford introduces points with values in a scheme in Chapter II of The Red Book [@mumford1999]. Vakil has many exercises on universal properties and Grassmannians [@vakil2025].
