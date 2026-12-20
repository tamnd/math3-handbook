---
title: Notes
---

## History

Poincaré's *Analysis situs* of 1895 [@poincare1895] started algebraic topology. It compared spaces by numbers and groups that do not change under deformation, among them the Betti numbers and the fundamental group of Chapter 2. Poincaré worked with smooth manifolds, and his fundamental group came from the deformations of closed curves.

Brouwer's paper of 1911 on maps of manifolds [@brouwer1911] used continuous families of maps in a systematic way. He defined the degree of a map, showed that it does not change in such a family, and proved the fixed point theorem for the ball by this method.

Hurewicz defined the homotopy groups of all dimensions in 1935 [@hurewicz1935]. In the later notes of the same series he compared spaces by maps whose composites are homotopic to the identities, which is the homotopy equivalence of @def:htpy-equivalence, and he called the classes homotopy types. Hatcher's book [@hatcher2002, Chapter 0] gives the form of @thm:htpy-collapse and @prop:htpy-hep-retract that this chapter uses.

Stong showed in 1966 that a finite $T_0$ space is a partial order, and that the removal of what are now called beat points decides homotopy type [@stong1966]. His paper proves @thm:htpy-stong. In the same year McCord proved that each finite simplicial complex has a finite model, the space of its faces, with a weak homotopy equivalence from the complex to it [@mccord1966]. So the finite spaces, in spite of their size, carry the homology of all finite polyhedra. Barmak's book [@barmak2011] treats both results and the later theory, which also studies when a finite space is homotopy equivalent to a smaller one by a weaker form of removal.

## Where it goes

Chapter 2 builds the fundamental group, the first invariant of homotopy type, and shows that the circle is not contractible. This settles two open claims of this chapter: that $S^1$ is not a retract of $D^2$, and that the circle letters are not contractible. Chapter 3 returns to graphs: @prop:htpy-graph-wedge becomes the computation of their fundamental groups, and the figure eight is shown not to have the homotopy type of the circle. Chapter 5 builds the CW complexes and proves that CW pairs have the homotopy extension property. Section 7.5 computes the homology of the four point circle, and the McCord theorem of @exr:htpy-mccord links the finite spaces of @sec:htpy-finite to the simplicial complexes of Chapter 4.

In Mathlib [@mathlib2026], a homotopy of maps is `ContinuousMap.Homotopy`, and homotopic maps are `ContinuousMap.Homotopic`. A homotopy relative to a set is `ContinuousMap.HomotopyRel`, and `ContinuousMap.HomotopicRel.equivalence` is the relative form of @thm:htpy-equivalence-relation. A homotopy equivalence is `ContinuousMap.HomotopyEquiv`. A nullhomotopic map is `ContinuousMap.Nullhomotopic`, and a contractible space is `ContractibleSpace`, with `contractible_iff_id_nullhomotopic` as @exr:htpy-contractible-id. The straight line homotopy of @prop:htpy-convex is `ContinuousMap.Homotopy.affine`, and `Convex.contractibleSpace` and `StarConvex.contractibleSpace` say that convex and star-shaped sets are contractible. Mathlib has no notion of a retraction onto a subspace, of a deformation retraction or of a mapping cylinder for spaces, and its homotopy extension theorem lives in the setting of model categories. Finite spaces are instances of `AlexandrovDiscrete`, by `Finite.toAlexandrovDiscrete`, and `Specialization` gives their order, but beat points, cores and the theorem of Stong are not in Mathlib.

## Other books

Hatcher [@hatcher2002, Chapter 0] covers the same ground as Sections 1.2 to 1.6, with cell complexes from the start and the full proofs of @prop:htpy-hep-retract and @prop:htpy-retract-converse. Munkres [@munkres2000, Chapter 9] defines homotopy and the straight line homotopy and goes on to the fundamental group. Barmak [@barmak2011, Chapter 1] is the place to read more about finite spaces, beat points and cores.
