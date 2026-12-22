---
title: Notes
---

## History

André Weil's book of 1946 defines an "abstract variety" by representatives in affine spaces with birational correspondences between them [@weil1946]. He needed such varieties for his theory of curves over finite fields. Oscar Zariski's topology made the overlaps open sets, and in 1955 Jean-Pierre Serre described a variety by its rings of functions on open sets [@serre1955]. Section 12.2 follows this idea. Serre's paper also computes the sections of the bundles $\mathcal{O}(d)$, together with their higher cohomology.

The lemma of Wei-Liang Chow is from 1956 [@chow1956]. Masayoshi Nagata showed in 1962 that every variety is an open part of a complete one [@nagata1962]. In the same year Heisuke Hironaka published a complete smooth variety of dimension $3$ that is not projective [@hironaka1962]. The proof that the ring of invariants of a finite group is finitely generated in every characteristic, by integral elements and finite modules, is Emmy Noether's of 1926 [@noether1926].

## Where it goes

A11 Algebraic Groups divides a linear group by a closed subgroup, and the result is a variety with a gluing. G13 Schemes replaces the functions with values in $k$ by elements of rings.

In Mathlib [@mathlib2026] the objects of this chapter are special schemes. The type of schemes is `AlgebraicGeometry.Scheme`, and gluing data are `AlgebraicGeometry.Scheme.GlueData`. A separated scheme is described by `AlgebraicGeometry.Scheme.IsSeparated`, and the file `Mathlib/AlgebraicGeometry/Normalization.lean` treats normalization. The invariants of a group are `FixedPoints.subalgebra`, and `Algebra.IsInvariant.isIntegral` says that a ring is integral over the invariants of a finite group. We found no definition of a space with functions with values in $k$ in the sense of @def:vspc-space.

## Other books

Mumford's Chapter I defines prevarieties, products, varieties and complete varieties in Sections 4 to 6 [@mumford1999]. Shafarevich treats normal varieties in Chapter II, Section 5, and quotients by finite groups among his examples, and his second volume goes on to vector bundles and schemes [@shafarevich2013]. Hartshorne compares divisors and line bundles in Section II.6 [@hartshorne1977]. Serre's book on algebraic groups and class fields treats quotients of varieties by finite groups in Chapter III [@serre1959].
