---
title: "Algebras, congruences and the isomorphism theorems"
---

Groups, rings and modules each have a first isomorphism theorem, and the three proofs are the same proof. This chapter finds the common object behind them. It is not the normal subgroup or the ideal, but an equivalence relation that the operations respect, a congruence. With congruences, the isomorphism theorems hold for algebras of any kind, including lattices, where one class need not fix the relation. The congruences of an algebra form an algebraic lattice. The chapter ends with Birkhoff's theorem: each algebra is a subdirect product of subdirectly irreducible algebras.

::: figure fig:alc-opening {fig=a14-alc-opening width=0.85}
One theorem in three settings. A homomorphism $h \colon A \to B$ factors through the quotient by the relation $h(a) = h(a')$. For groups, rings and modules one class fixes this relation: a normal subgroup, an ideal or a submodule.
:::

## Goals

After this chapter you can:

- describe groups, rings, modules, lattices and quasigroups as algebras, and compute subalgebras and products;
- compute the congruences of a small algebra, and principal congruences by Mal'cev's chains;
- prove the three isomorphism theorems and the correspondence theorem for all algebras;
- prove that the congruence lattice of an algebra is algebraic, and state the Grätzer-Schmidt theorem and the status of the finite lattice representation problem;
- split an algebra into a product by a pair of factor congruences;
- prove Birkhoff's subdirect representation theorem, and find the subdirectly irreducible Boolean algebras and distributive lattices.

## Prerequisites

From A3 you need [[group|groups]], [[normal-subgroup|normal subgroups]], [[quotient-group|quotient groups]] and the isomorphism theorems (@thm:hom-first-isomorphism, @thm:hom-second-isomorphism, @thm:hom-third-isomorphism). From A4 you need [[ideal|ideals]] (@def:rng-ideal), [[quotient-ring|quotient rings]] and [[module|modules]] (@def:modh-module). From F1 you need [[equivalence-relation|equivalence relations]] and [[quotient-set|quotient sets]] (@def:quotient-set). From F2 you need [[first-order-language|first-order languages]], terms and [[first-order-structure|structures]] (@def:fol-language, @def:fol-term, @def:fol-structure), and [[boolean-algebra|Boolean algebras]]. Section 8 uses [[zorn-lemma|Zorn's lemma]] (@thm:cho-zorn). From Chapter 1 you need closure systems and [[algebraic-lattice|algebraic lattices]] (@thm:ltc-algebraic-lattice). From Chapter 2 you need $N_5$, $M_3$ and the representation of distributive lattices (@thm:mdi-representation).
