---
title: Notes
---

## History

The bracket is older than the manifold. Jacobi worked around 1840 on systems of first order partial differential equations, and he formed the combination $A(B(f)) - B(A(f))$ of two linear operators, in which the second derivatives cancel. In the same memoir he proved the identity for three Poisson brackets that now carries his name. The memoir appeared after his death, edited by Clebsch [@jacobi1862] (@exr:vff-jacobi).

Lie turned these operators into geometry. An infinitesimal transformation $Xf = \sum_i \xi_i \, \partial f/\partial x_i$ is a vector field, its one-parameter group is the flow, and a family of fields generates a group when it is closed under the bracket. Lie and Engel set out the theory in the three volumes of the *Theorie der Transformationsgruppen*, the first of 1888 [@lie1888] (@exr:vff-lie). The commuting flows of @thm:vff-commuting-flows and the rotation brackets of @prop:vff-rotation-brackets are among their first examples.

Poincaré studied the curves of a field in the plane and on surfaces for their shape, not their formulas. In the third part of his memoir on the curves defined by differential equations he counted the singular points of a field on a surface by their type. He found the relation with the genus that @sec:vff-link-g3 recalls [@poincare1885]. Hopf proved the general theorem in 1927 [@hopf1927]. The Kronecker flows of @prop:vff-kronecker are named after Kronecker's theorem of 1884 on the density of the multiples of an irrational number modulo $1$.

## Where it goes

Chapter 6 treats $TM$ as a vector bundle, and a vector field as one of its sections. It asks when $n$ fields can be a basis at each point, as on $S^3$ in @exr:vff-s3-frame. Chapter 7 defines the Lie derivative of tensors by the formula @eq:vff-lie-derivative. Chapter 10 proves that each field on an even sphere has a zero. Chapter 11 proves the theorem of Frobenius: a family of fields that is closed under the bracket is tangent to a family of submanifolds, which extends @thm:vff-flow-box from one field to several. Chapter 12 finds the left-invariant fields of a Lie group, whose bracket is the Lie algebra, and the brackets of @prop:vff-rotation-brackets as those of $SO(3)$. N10 studies the long-time behaviour of flows, with the singular points of @sec:vff-canonical as its starting point.

## Other books

[@lee2013, Chapter 8 and Chapter 9] is the closest source for this chapter: vector fields, the bracket, integral curves, flows, the flow box and commuting flows, with the proof of smooth dependence in its Appendix D. [@tu2011, Chapter 14] treats vector fields as derivations and the bracket with fewer prerequisites, and works more examples of integral curves and local flows.

Mathlib defines integral curves on manifolds with `IsMIntegralCurve γ v` and its local form `IsMIntegralCurveAt` [@mathlib2026]. Local existence for a smooth field on a manifold without boundary is `exists_isMIntegralCurveAt_of_contMDiffAt_boundaryless`, uniqueness is `isMIntegralCurve_eq_of_contMDiff`, and `exists_isMIntegralCurve_of_isMIntegralCurveOn` builds a curve on all of $\mathbb{R}$ from a uniform time, the idea of @thm:vff-compact-complete. The bracket on a normed space is `VectorField.lieBracket`, and on a manifold it is `VectorField.mlieBracket`, with `mlieBracket_swap` and the Jacobi identity `leibniz_identity_mlieBracket_apply`. The pullback of a field by a map is `VectorField.mpullback`. Mathlib has no flow of a vector field on a manifold and no flow box theorem yet.
