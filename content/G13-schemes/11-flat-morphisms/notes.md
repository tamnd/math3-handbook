---
title: Notes
---

## History

Flat modules appear in Serre's paper of 1956 on algebraic and analytic geometry [@serre1956]. Its appendix defines them by tensor products and exact sequences. It also studies "flat pairs" $(A, B)$, where $B$ and $B/A$ are flat over $A$. The main example is this: the local ring of a complex variety and the ring of germs of holomorphic functions form such a pair.

The Éléments build the geometry of flat morphisms [@grothendieck1965]. There Theorem 2.4.6 is @thm:flm-open, Corollary 6.1.2 is the formula for dimensions, and Theorem 6.9.1 is generic flatness. Proposition 2.8.1 is the theorem on flat closures, for quasi-coherent modules over a regular base of dimension $1$.

The complex of @sec:flm-descent has its name from a paper of Amitsur of 1959 on simple algebras and cohomology groups of fields [@amitsur1959]. Exposé VIII of the seminar SGA 1 has the title "Descente fidèlement plate" [@grothendieck1971]. Its Theorem 1.1 is @thm:flm-descent for quasi-coherent sheaves and for all faithfully flat quasi-compact morphisms. The seminar calls descent for Galois extensions "the Galois descent of Weil" (before Corollary 7.6).

## Where it goes

For modules this chapter continues A6, Chapter 5, and Chapters 9 and 12 of A7.

A family of closed subschemes of $\mathbb{P}^n$ that is flat over $T$ is a $T$-point of the Hilbert scheme. By @thm:flm-hilbert this scheme is a disjoint union, with one part for each Hilbert polynomial (Chapter 12). In a flat projective family the Euler characteristic of the fibres is constant, and this is a second proof of @thm:flm-hilbert, with cohomology. Descent works for schemes too, when they are affine or have a compatible ample line bundle. The forms of a projective space are the Severi-Brauer varieties, and a cohomology group of the Galois group classifies them. The conic $Q$ is the first example.

In Mathlib [@mathlib2026] flat morphisms are `AlgebraicGeometry.Flat`, with `AlgebraicGeometry.Flat.iff_flat_stalkMap` for the local rings, and `Module.FaithfullyFlat` is the notion for modules. The theorem `PrimeSpectrum.isOpenMap_comap_of_hasGoingDown_of_finitePresentation` gives @thm:flm-open, and `AlgebraicGeometry.Smooth.of_smooth_fiberToSpecResidueField` is one half of @thm:flm-smooth. The other half is an instance. There is a general notion of descent data, `CategoryTheory.Pseudofunctor.DescentData`. We did not find generic freeness, flat limits, the Amitsur complex beyond its first two maps, or Galois descent for vector spaces there.

## Other books

Hartshorne treats flat morphisms in Chapter III, Section 9, with flat limits and the theorem on Hilbert polynomials [@hartshorne1977]. Eisenbud and Harris have many pictures and examples of flat limits in their Chapter II [@eisenbudharris2000]. For the algebra read Chapters 6 and 14 of Eisenbud [@eisenbud1995]. Görtz and Wedhorn treat flat morphisms and descent in Chapter 14 [@gortzwedhorn2010]. Vakil has a chapter on flatness with good exercises [@vakil2025].
