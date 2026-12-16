---
title: Notes
---

## History

Menelaus of Alexandria proved his theorem about the year $100$, in his book on triangles on the sphere, where he used the plane case as a lemma [@heath1921]. Giovanni Ceva proved his theorem in 1678 by statics, with weights at the corners [@ceva1678]. Pierre Varignon's theorem appeared in 1731 [@varignon1731].

August Ferdinand Möbius turned the method of weights into a calculus in 1827 [@mobius1827]. He classified maps by what they keep, and he called the maps that keep lines and the ratios of parallel segments affine.

Constantin Carathéodory proved his theorem in 1907 [@caratheodory1907]. Eduard Helly found his theorem in 1913 and published it in 1923 [@helly1923]. Johann Radon proved it first in print, in 1921 [@radon1921].

## Where it goes

Chapter 6 classifies conics and quadrics up to affine maps, with the signature of a quadratic form. Chapter 8 adds points at infinity to an affine space and so gets a projective space, in which two lines of a plane always meet. Volume G26 develops convex sets further, and Volume N2 studies convex functions. Computer graphics spreads a value given at the corners of a triangle over the triangle by barycentric coordinates.

## Other books

[@berger1987, Chapters 2, 3 and 11] treats affine spaces, barycentric coordinates and convex sets, and proves the fundamental theorem over each field with at least three elements. [@coxeter1967] proves Ceva's and Menelaus's theorems with the same signed ratios. In Mathlib an affine space is a torsor `AddTorsor V P` of an additive group $V$, and the difference of two points is `-ᵥ` [@mathlib2026]. Affine maps are `AffineMap` and `AffineEquiv`, and affine subspaces are `AffineSubspace`. Affine independence and affine bases are `AffineIndependent` and `AffineBasis`. The convex hull is `convexHull`, with Carathéodory's theorem as `convexHull_eq_union`, Radon's theorem as `radon_partition` and Helly's theorem as `helly_theorem`. We found no statement of the fundamental theorem of affine geometry in Mathlib.
