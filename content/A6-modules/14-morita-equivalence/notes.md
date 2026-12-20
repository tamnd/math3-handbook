---
title: Notes
---

## History

Morita proved the theorems of this chapter in 1958 [@morita1958], in a paper on dualities of module categories for rings with a minimum condition, and for general rings. Bass gave the form with progenerators and the pair of bimodules of @exr:mrt-bass1968 in his book on algebraic K-theory [@bass1968, Chapter II]. Gabriel and Mitchell later described the abelian categories that are equivalent to module categories, as in @sec:mrt-link-f6.

## Where it goes

A8 uses basic algebras and quivers for representations of finite dimensional algebras: by a theorem of Gabriel, each basic algebra over an algebraically closed field is a quotient of a path algebra $kQ$. In algebraic K-theory, the groups $K_0(R)$ of finitely generated projective modules are Morita invariant, since an equivalence keeps these modules and direct sums. A10 studies the Brauer group through Azumaya algebras, which are the invertible objects for Morita equivalence over a commutative ring.

In Mathlib [@mathlib2026], `MoritaEquivalence R A B` is an equivalence `ModuleCat A ≌ ModuleCat B` that is linear over `R`, and `IsMoritaEquivalent R A B` says that one exists, with `refl`, `symm` and `trans`. `ModuleCat.matrixEquivalence` is the equivalence of @thm:mrt-matrix, and `IsMoritaEquivalent.matrix` gives $R \sim M_n(R)$ for a nonempty index type. A TODO in `Mathlib.RingTheory.Morita.Basic` lists progenerators, full idempotents, invertible bimodules and the invariance of simple rings as missing, and a TODO in `Mathlib.Algebra.BrauerGroup.Defs` states @prop:mrt-brauer. A search of Mathlib finds no theorem on basic rings and no proof that the center is Morita invariant.

## Other books

[@andersonfuller1992] treats Morita theory in Chapter 6, with progenerators, the Morita theorems and basic rings. [@lam1999] treats it in Chapter 7, with many examples of Morita invariant properties.
