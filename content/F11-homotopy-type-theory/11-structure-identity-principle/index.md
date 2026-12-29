---
title: "Univalent mathematics: the structure identity principle"
---

In daily work a mathematician says "the same group" for two isomorphic groups, and then uses the one in place of the other. Set theory does not support this habit: two isomorphic groups can have different elements, and a statement about one of them need not hold for the other. With univalence the habit becomes a theorem. This chapter defines precategories, whose objects form a type and whose morphisms form sets. It calls a precategory univalent when its paths of objects are its isomorphisms. Then it proves the structure identity principle: structures of a standard kind on the objects of a univalent category form a univalent category again. Groups, monoids, partial orders and topological spaces are examples. @fig:sipr-tables shows four tables of groups with four elements, the first example of the chapter.

::: figure fig:sipr-tables {fig=f11-sipr-tables width=0.95}
Four tables of groups with four elements. The table $T_1$ is addition modulo $4$, $T_2$ is multiplication of $1, -1, i, -i$, $T_3$ is multiplication of $1, 3, 5, 7$ modulo $8$, and $T_4$ is the Klein four-group. Each color marks one entry name in its own table. The tables $T_1$ and $T_2$ are isomorphic, and so are $T_3$ and $T_4$.
:::

## Goals

After this chapter you can:

- define a precategory, its isomorphisms and the map from paths of objects to isomorphisms, and prove that to be an isomorphism is a proposition;
- decide whether a precategory is univalent, and prove that the sets of a universe form a univalent category;
- state the structure identity principle and apply it to groups, partial orders and other structures, with the univalence axioms that each case uses;
- prove that the functors into a univalent category form a univalent category, and that a fully faithful functor that is surjective on objects up to mere isomorphism is an equivalence without a choice axiom;
- build the Rezk completion of a precategory from presheaves, and say in which universe it lives.

## Prerequisites

From Chapter 5 you need propositions and sets (@prop:ntyp-prop-characterization, @lem:ntyp-logical-equivalence), [[propositional-extensionality|propositional extensionality]] (@prop:ntyp-prop-extensionality), subtypes (@prop:ntyp-subtype-paths), the closure rules (@thm:ntyp-closure), the theorem of Hedberg in the form @thm:ntyp-relation-set, and the type of sets with the type of groups (@thm:ntyp-type-of-types, @ex:ntyp-groups). From Chapter 4 you need [[univalence-axiom|univalence]] with its laws (@prop:uafe-ua-laws, @lem:uafe-transport-ua) and [[function-extensionality|function extensionality]] (@thm:uafe-funext). From Chapter 3 you need total maps (@thm:eqvt-total), the reindexing of a $\Sigma$-type (@prop:eqvt-type-formers) and homotopic maps (@lem:eqvt-homotopic-equivalence). From Chapter 2 you need the paths in a $\Sigma$-type (@thm:pths-sigma-paths) and the transport laws (@prop:pths-transport-laws). From Chapter 7 you need the [[propositional-truncation|propositional truncation]] with its recursion (@cor:trnc-recursion) and the $0$-truncation (@def:trnc-n). From A3 you need [[group|groups]], their [[group-isomorphism|isomorphisms]] (@def:grp-isomorphism) and automorphisms (@ex:hom-automorphisms), and from F1 the [[partial-order|partial orders]] (@def:partial-order). The book F6 treats categories in set theory; this chapter does not use it.
