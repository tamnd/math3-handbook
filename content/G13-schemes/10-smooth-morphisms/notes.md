---
title: Notes
---

## History

Kähler defined the module of differentials of an algebra in a long article of 1953 [@kahler1953]. According to Illusie it did not attract much attention until Grothendieck used it extensively [@illusie2025].

Zariski's paper of 1947 is on the concept of a simple point of an abstract algebraic variety [@zariski1947]. The seminar SGA 1 names him for the Jacobian criterion over a field, and states the criterion over any base (Exposé II, Remark 4.14) [@grothendieck1971]. This seminar was held in 1960 and 1961. It defines an étale morphism as flat and unramified. Its definition of a smooth morphism is part 2 of @thm:smo-etale-local, and Theorem 3.1 of its Exposé III is the lifting criterion. In the first notes of the seminar smooth morphisms were called "simple". The word was given up because it led to confusion, for example with simple groups.

The Éléments take the lifting property as the definition (17.3.1) [@grothendieck1967]. Corollary 17.5.2 there gives the form with flat morphisms and geometrically regular fibres. The theorem of number theory in @exr:smo-minkowski is due to Minkowski [@minkowski1891].

## Where it goes

Chapter 11 proves that smooth morphisms are flat. The étale morphisms of @sec:smo-etale are the open sets of étale cohomology (G19). The powers of $\Omega_{X/S}$ and the maps $d$ between them give the de Rham cohomology of a scheme. The cohomology of the canonical sheaf is the subject of Serre duality.

In Mathlib [@mathlib2026] the module $\Omega_{B/A}$ is `KaehlerDifferential`, and `KaehlerDifferential.exact_mapBaseChange_map` and `KaehlerDifferential.exact_kerCotangentToTensor_mapBaseChange` are the sequences of @thm:smo-sequences. `Algebra.IsStandardSmooth` is the standard form. The morphisms of schemes are `AlgebraicGeometry.Smooth`, `AlgebraicGeometry.SmoothOfRelativeDimension` and `AlgebraicGeometry.Etale`. We did not find the sheaf $\Omega_{X/S}$ of a morphism of schemes, the Euler sequence or the adjunction formula there.

## Other books

Hartshorne treats differentials in Chapter II, Section 8, and smooth morphisms in Chapter III, Section 10, where smooth includes flat [@hartshorne1977]. Görtz and Wedhorn define smooth morphisms by the Jacobian matrix, as we do, in Chapter 6 [@gortzwedhorn2010]. Matsumura's Chapter 9 is on derivations [@matsumura1986]. Vakil has a chapter on differentials with many examples [@vakil2025]. The Stacks project has the most general statements [@stacksproject2026].
