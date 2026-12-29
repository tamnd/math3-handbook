---
title: Where Priestley duality goes
---

This section states results and links without proofs.

The maps $L \mapsto X(L)$ and $h \mapsto h^*$ send lattices to Priestley spaces and reverse composition. The maps $X \mapsto \operatorname{ClopUp} X$ and $f \mapsto f^{-1}$ go back. By @thm:prd-recover and @thm:prd-maps each round trip returns an isomorphic object. In the language of F6, Priestley duality is a dual equivalence between the two categories.

Mathlib has the class `PriestleySpace` at commit fc4f59e577f. It assumes only a preorder, holds the separation property of @def:prd-priestley-space and leaves compactness to a separate class. The lemma `exists_isClopen_upper_of_not_le` gives the clopen up-set. Mathlib also has `SpectralSpace`, an instance that makes `PrimeSpectrum R` spectral, the class `HeytingAlgebra`, and the structure `Order.PFilter` of filters. Its categories `BddDistLat` and `HeytAlg` hold bounded distributive lattices and Heyting algebras. The structure `ContinuousOrderHom` holds the maps of @thm:prd-maps, and `EsakiaHom` those of @thm:prd-esakia (2). This book found no form of @thm:prd-recover or @thm:prd-maps in Mathlib on 2026-12-29 [@mathlib2026].

Gehrke and van Gool build duality theory for distributive lattices with extra operations. They apply it to modal and intuitionistic logics, to domain theory and to automata theory [@gehrkevangool2024, Introduction].

::: check chk:prd-next

1. Which hypothesis of @def:prd-priestley-space does the class `PriestleySpace` leave out?
2. Which result of this chapter makes $X \mapsto \operatorname{ClopUp} X$ lose no information about a Priestley space?
:::
