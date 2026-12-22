---
title: Notes
---

## History

André Weil's book of 1946 defines an "abstract variety" by representatives in affine spaces with birational correspondences between them [@weil1946]. He needed such varieties to construct the Jacobian variety of a curve in every characteristic. In 1955 Jean-Pierre Serre described a variety by its rings of functions on open sets [@serre1955]. Section 12.2 follows this idea.

Chow's lemma has its name from Wei-Liang Chow. Masayoshi Nagata showed in 1962 that every variety is an open part of a complete one [@nagata1962b]. In a paper of the same year Heisuke Hironaka constructed a complete smooth variety of dimension $3$ that is not projective [@hironaka1962]. The proof that the ring of invariants of a finite group is finitely generated in every characteristic, by integral elements and finite modules, is Emmy Noether's of 1926 [@noether1926].

## Where it goes

A11 Algebraic Groups divides a linear group by a closed subgroup. G13 Schemes replaces the functions by elements of rings.

In Mathlib [@mathlib2026] the objects of this chapter are special schemes. The type of schemes is `AlgebraicGeometry.Scheme`, with gluing data `AlgebraicGeometry.Scheme.GlueData` and the property `AlgebraicGeometry.Scheme.IsSeparated`. The file `Mathlib/AlgebraicGeometry/Normalization.lean` treats normalization. The invariants of a group are `FixedPoints.subalgebra`, and `Algebra.IsInvariant.isIntegral` says that a ring is integral over the invariants of a finite group. We found no definition of a space with functions with values in $k$ in the sense of @def:vspc-space.

## Other books

Mumford's Chapter I defines prevarieties, products, varieties and complete varieties in Sections 5, 6 and 9 [@mumford1999]. Shafarevich treats normal varieties in Chapter II, Section 5, and quotients by finite groups among his examples, and his second volume treats schemes [@shafarevich2013]. Hartshorne compares divisors and line bundles in Section II.6 [@hartshorne1977]. Serre's book on algebraic groups and class fields treats quotients of varieties by finite groups in Chapter III [@serre1959].
