---
title: "Mal'cev conditions and congruence permutable varieties"
---

In a group, two congruences commute: a path that takes a step in one and then a step in the other can take its steps in the other order. In a lattice this can fail. This chapter finds the cause. A variety has commuting congruences in all its algebras exactly when it has a term $p(x, y, z)$ with $p(x, x, y) \approx y$ and $p(x, y, y) \approx x$. This is Mal'cev's theorem, and its proof reads the term off a free algebra on three generators. The same method turns other properties of congruence lattices into the existence of terms with identities. These statements are Mal'cev conditions. @fig:mlc-opening shows two congruences of a lattice that do not commute.

::: figure fig:mlc-opening {fig=a14-mlc-opening width=0.85}
Two congruences $\theta$ and $\varphi$ of the chain $\mathbf{3}$, drawn as partitions. The path $0 \mathrel{\theta} 1 \mathrel{\varphi} 2$ takes a $\theta$-step and then a $\varphi$-step. No path from $0$ to $2$ takes a $\varphi$-step first, since $\{0\}$ is a class of $\varphi$.
:::

## Goals

After this chapter you can:

- compute relational products of congruences, and use permuting congruences to compute joins and to prove modularity;
- prove Mal'cev's theorem, and find Mal'cev terms for groups, rings, quasigroups and Boolean algebras;
- prove the theorem of Hagemann and Mitschke on $n$-permutable varieties;
- state a Mal'cev condition, and test a strong one on the free algebra of a variety or on a finite algebra;
- state Day's theorem, prove the shifting lemma, and test the term condition for abelian algebras.

## Prerequisites

From A3 you need [[group|groups]] and [[normal-subgroup|normal subgroups]] (@def:hom-normal). From A4 you need [[ring|rings]], [[ideal|ideals]] (@def:rng-ideal) and [[module|modules]]. From F1 you need [[equivalence-relation|equivalence relations]]. From F2 you need [[boolean-algebra|Boolean algebras]] (@def:bool-algebra, @prop:bool-laws). From Chapter 2 you need modular lattices (@def:mdi-modular). From Chapter 6 you need [[algebra-congruence|congruences]], [[congruence-lattice|congruence lattices]] and [[unary-polynomial|unary polynomials]] (@thm:alc-con-algebraic, @prop:alc-principal). From Chapter 7 you need [[variety-of-algebras|varieties]], [[term-operation|term operations]], [[identity-of-algebras|identities]] and [[relatively-free-algebra|free algebras]] (@thm:hsp-free-universal, @prop:hsp-free-identities).
