---
title: Notes
---

## History

Kan defined adjoint functors in 1958 [@kan1958], and he described limits and colimits as adjoints of the diagonal functor. The converse question, when a functor that preserves limits has an adjoint, was answered by Freyd in his book on abelian categories [@freyd1964]. Freyd proved the general adjoint functor theorem with the solution set condition, and the special theorem with a coseparating set, and he used them to build free objects in many categories at once. @thm:aft-freyd-preorder is also his. It shows that the solution set condition is a condition of the right form: a complete category cannot be small, except in a preorder.

In the same year Gaifman and Hales proved independently that complete Boolean algebras have no free objects on a countable set [@gaifman1964; @hales1964]. Their results give one of the first natural functors that preserve limits and have no left adjoint. Later proofs of @thm:aft-gaifman-hales use the method of forcing from set theory, and they are shorter.

## Where it goes

Chapter 8 starts from an adjunction and builds a monad on the codomain of the right adjoint. With the theorems of this chapter, each forgetful functor of algebra that preserves limits and satisfies a bound on size gives a monad. For the free group, the algebras of this monad are the groups. Chapter 12 builds the sheaf of a presheaf as a reflection, another left adjoint of an inclusion.

The package `aft` computes left adjoints of maps between finite lattices by @alg:aft-poset, initial objects from weakly initial sets by @alg:aft-initial, and solution sets of maps into finite groups by @alg:aft-solution-set. Its tests check the closure of all $29$ topologies on $3$ points, random monotone maps between small lattices against the package `galois`, and the subgroups of $S_3$ and $S_4$ that one or two elements generate.

## Mathlib

In Mathlib [@mathlib2026] the solution set condition of @def:aft-solution-set is `CategoryTheory.SolutionSetCondition`, with the index set in a universe `w` that is a parameter. The theorem needs limits of size `w` in $\mathcal{D}$ and hom-sets that are small in `w`. @thm:aft-general is `isRightAdjoint_of_preservesLimits_of_solutionSetCondition`, and its converse is `solutionSetCondition_of_isRightAdjoint`. The comma category $(X \downarrow G)$ is `CategoryTheory.StructuredArrow X G`, and the proof goes through `isRightAdjointOfStructuredArrowInitials`, which is @lem:aft-comma-initial. @thm:aft-initial is the two lemmas `has_weakly_initial_of_weakly_initial_set_and_hasProducts`, from a set to one object, and `hasInitial_of_weakly_initial_and_hasWideEqualizers`, from one object to an initial object. Subobjects are `CategoryTheory.Subobject`, a well-powered category is the class `CategoryTheory.WellPowered`, and a coseparating set is `CategoryTheory.ObjectProperty.IsCoseparating`. @thm:aft-special is `isRightAdjoint_of_preservesLimits_of_isCoseparating`, and @exr:aft-cocomplete is `hasColimits_of_hasLimits_of_isCoseparating`. The adjunction `stoneCechAdjunction` goes from types to Stonean spaces, the extremally disconnected compact Hausdorff spaces, and the reflection of spaces into compact Hausdorff spaces is `topToCompHaus`.

## Other books

[@maclane1998, Chapter V] proves the general and the special adjoint functor theorems, with the same steps as @thm:aft-general and @thm:aft-special, and treats the representability theorem. [@riehl2016, Chapter 4] states the theorems with many examples. [@leinster2014, Chapter 6] treats the interaction of adjoints, representable functors and limits, and states the general theorem.
