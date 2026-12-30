---
title: Where ordered groups go
---

This section states results and links without proofs.

A group is left-ordered when it has a total order kept by multiplication on the left. Clay and Rolfsen prove that an Archimedean left order is also kept on the right, a result they credit to Conrad [@clayrolfsen2015, Lemma 2.2]. So Hölder's theorem extends to left orders. They also describe Dehornoy's left order of the braid group $B_n$ [@clayrolfsen2015, Section 7.2] [@dehornoy1994]. A braid is positive when it has a word in which the generator $\sigma_i$ of least index occurs only with positive exponents.

Abelian l-groups with a strong unit are linked to MV-algebras. Caramello and Russo start from Mundici's equivalence between the categories of the two kinds of structures [@mundici1986]. They generalize it to a Morita-equivalence of the theories of the two kinds [@caramellorusso2013]. Volume F8 treats orderable groups, and the roadmap plans Volume A23 as a whole volume on them.

Mathlib has, at commit fc4f59e577f, the classes `Archimedean` and `MulArchimedean`. It has the embedding `Archimedean.exists_orderAddMonoidHom_real_injective` of an Archimedean ordered abelian group into $\mathbb{R}$, and `hahnEmbedding_isOrderedAddMonoid` for @thm:ogh-hahn. It also has `Real.nonemptyOrderRingHom` for Archimedean fields, and `oneLePart` and `leOnePart` for the parts of @eq:ogh-parts. Its lemmas `inf_mul_sup` and `CommGroup.toDistribLattice` give @thm:ogh-l-group-distributive for abelian l-groups. This book found no form of Step 1 of @thm:ogh-holder, for groups that need not be abelian, in Mathlib on 2026-12-29 [@mathlib2026].

Chapter 6 begins the second part of this volume, on algebras of any kind.

::: check chk:ogh-next

1. Which part of @thm:ogh-holder did this book not find in Mathlib?
2. Which Mathlib result covers @thm:ogh-hahn?
:::
