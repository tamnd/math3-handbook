---
title: Notes
---

## History

Weil needed varieties that lie in no fixed projective space. In 1946 he put abstract varieties together from affine pieces with rules for the change of coordinates [@weil1946]. Serre gave the pieces a sheaf of functions in 1955, and cohomology became a tool for varieties over any field [@serre1955]. In the same year Chevalley used the word *schéma* for a collection of local rings in a function field [@chevalley1955].

Grothendieck took all commutative rings as pieces [@grothendieck1960]. In his first edition a *préschéma* is what we call a scheme, and a *schéma* is a separated one. Later the shorter word won. A quasi-compact scheme always has a closed point. Schwede constructs a scheme without closed points by gluing [@schwede2005], and @exr:schm-no-closed-point finds one in the spectrum of a valuation ring.

## Where it goes

Chapter 4 works with schemes over a base and constructs products. Chapter 6 excludes the line with two origins, and shows that $\mathbb{P}^n$ is proper. Chapter 7 constructs $\mathbb{P}^n_A$ from a graded ring. Chapter 9 describes morphisms to $\mathbb{P}^n$ by line bundles, which repairs the failure of @thm:schm-local-points over general rings. Chapter 12 counts the points of a scheme over all finite fields. The varieties of @thm:schm-varieties are in Chapter 12 of G7, and their topology is in Chapter 1 of A7.

In Mathlib [@mathlib2026] gluing data are `AlgebraicGeometry.Scheme.GlueData`. The properties of @sec:schm-local-properties are the classes `AlgebraicGeometry.IsReduced`, `AlgebraicGeometry.IsIntegral` and `AlgebraicGeometry.IsLocallyNoetherian`, and the function field is `AlgebraicGeometry.Scheme.functionField`. The last statement of @lem:schm-qcqs is `AlgebraicGeometry.isLocalization_basicOpen_of_qcqs`.

## Other books

Hartshorne treats schemes and their first properties in Chapter II, Sections 2 and 3 [@hartshorne1977]. Vakil has the affine communication lemma under this name, with many exercises [@vakil2025]. Görtz and Wedhorn study the functor of points early, and treat varieties as schemes in their Chapter 3 [@gortzwedhorn2010]. Eisenbud and Harris draw the schemes over $\mathbb{Z}$ [@eisenbudharris2000].
