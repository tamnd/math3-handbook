---
title: Notes
---

## History

Morita proved @thm:mrt-morita, its converse and @thm:mrt-center in 1958 [@morita1958], in a paper on dualities of module categories. The passage of @thm:mrt-matrix is older. Bass gave the form with progenerators in lecture notes of 1962 [@bass1962], and the pair of bimodules of @exr:mrt-bass1968 in his book on algebraic K-theory [@bass1968, Chapter II]. Gabriel [@gabriel1962] and Mitchell [@mitchell1964] described the abelian categories that are equivalent to module categories.

## Where it goes

A8 studies modules over group algebras and other finite dimensional algebras, and there each algebra can be replaced by its basic ring. Gabriel brought quivers into the theory of algebras [@gabriel1972], and by a theorem of Gabriel each basic algebra over an algebraically closed field is a quotient of a path algebra $kQ$. A10 uses equivalences in homological algebra: an equivalence keeps projective and injective modules and exact sequences, so Morita equivalent rings have the same global dimension.

In Mathlib [@mathlib2026], `MoritaEquivalence R A B` is an `R`-linear equivalence `ModuleCat A ≌ ModuleCat B`, and `ModuleCat.matrixEquivalence` is the equivalence of @thm:mrt-matrix. Progenerators, full idempotents and @prop:mrt-brauer are still TODO items there, and there is no theorem on basic rings.

## Other books

[@andersonfuller1992] treats Morita theory in Chapter 6, with progenerators, the Morita theorems and basic rings. [@lam1999] treats it in Chapter 7, with many examples of Morita invariant properties.
