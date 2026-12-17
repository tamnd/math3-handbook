---
title: Notes
---

## History

Modules over rings that are not commutative came from two sources. One was the theory of ideals, where Dedekind and then Noether (A4, Chapter 8) used modules over commutative rings. The other was the theory of algebras, such as Hamilton's quaternions [@hamilton1844] and the group algebras of Frobenius and Molien. Noether joined the two in 1929 [@noether1929]. She treated a representation of an algebra as a module over it, so that the questions about matrices became questions about modules, and the isomorphism theorems did the work that computations with matrices had done before.

Quivers are younger. Kronecker classified pairs of matrices in 1890, which is the classification of the representations of the Kronecker quiver. Gabriel named quivers in 1972 and proved that a connected quiver has only finitely many indecomposable representations exactly when its graph is a Dynkin diagram of type A, D or E [@gabriel1972]. The same diagrams classify the simple Lie algebras, which A9 meets.

## Where it goes

Chapter 2 builds exact sequences of modules over any ring, and Chapter 3 uses @thm:lmod-summands-idempotents to describe projective modules as summands of free modules. Chapter 9 proves that a module of finite length is a sum of indecomposable modules in one way, and @prop:lmod-two-vertex is its first case. Chapters 10 and 11 show that $k[G]$, for $G$ finite and the characteristic of $k$ not dividing $|G|$, is a product of matrix rings over division rings, and A8 builds the theory of representations on this. Chapter 13 returns to the quaternions and to double commutants.

In Mathlib [@mathlib2026], a module over any ring is `Module R M`, the opposite ring is `MulOpposite R`, written `Rᵐᵒᵖ`, the group algebra is `MonoidAlgebra k G`, and the endomorphism ring is `Module.End R M`. @thm:lmod-end-of-r is `RingEquiv.moduleEndSelf`, and invariant basis number is the class `InvariantBasisNumber`, with an instance for every nontrivial commutative ring. Mathlib has quivers (`Quiver`) and their paths, but not yet the representations of quivers as modules over the path algebra.

## Other books

[@lam1999, Chapter 1] treats free modules and invariant basis number, with the ring of @prop:lmod-no-ibn and many more examples. [@andersonfuller1992, Chapters 1 and 2] covers left and right modules, bimodules and endomorphism rings, with the side of each action fixed with care.
