---
title: Summary
---

- Lean is built on types, not on sets. A type is a sort of objects, and `Set α` is the type of predicates on `α`; the operations on sets are the operations on statements.
- Each type lives in a universe `Type u`, and `Type u : Type (u + 1)` (@def:stl-universe-level). The universes play the part of the proper classes of ZFC.
- `Cardinal.{u}` is the quotient of `Type u` by equivalence (@prop:stl-cardinal-quotient), and `Ordinal.{u}` the quotient of the well-orders by isomorphism (@prop:stl-ordinal-quotient). Both live in `Type (u + 1)`.
- The Burali-Forti paradox becomes `not_small_ordinal`: `Ordinal.{u}` is not equivalent to a type of `Type u` (@prop:stl-not-small).
- Choice is an axiom of Lean. With `propext` and `Quot.sound`, it is one of the three axioms that `#print axioms` shows for most of Mathlib, and it gives excluded middle.
- A pre-set is a tree whose children are indexed by a type (@def:stl-pre-set). Its quotient by extensional equality, `ZFSet`, is a model of ZFC, and Mathlib proves each axiom (@thm:stl-zfset-axioms).
- Mathlib proves $\kappa \cdot \kappa = \kappa$, König's theorem and $2^{\aleph_0} \ne \aleph_\omega$ (@thm:stl-milestone); the last proof takes four lines.
