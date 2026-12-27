---
title: Morley's categoricity theorem
---

Take two vector spaces over $\mathbb{Q}$ that both have $\aleph_1$ elements. A basis of each must have $\aleph_1$ members, so a bijection of the bases gives an isomorphism. There is one such space, and the same is true in each larger size. For dense orders without endpoints the count goes the other way. There is one countable order, and in each uncountable size there are as many orders as possible. @fig:mcat-opening counts the models of five theories in five sizes.

::: figure fig:mcat-opening {fig=f8-mcat-opening width=0.95}
The number of models up to isomorphism, for five complete theories in a countable language and five infinite sizes. The rows are infinite sets, vector spaces over $\mathbb{Q}$, algebraically closed fields of characteristic $0$, equivalence relations with exactly two classes, both infinite, and dense orders without endpoints. The sizes above $\aleph_\omega$ are not shown.
:::

Read each row from the second column on. If one entry is $1$, then all are $1$. No row starts with $1, 1, 1$ and has a $2$ later. In 1954 Łoś asked if this is a law, and Morley proved it in his thesis of 1962. If a complete theory in a countable language has one model in *some* uncountable size, then it has one model in *every* uncountable size.

The theorem speaks about counts, but its proof finds a reason. In each model of such a theory there is a strongly minimal set, with bases and a dimension as in Chapter 10. The whole model is built up from this set in only one way. So the dimension of one definable set decides the model. The proof in this chapter follows this path, which is due to Baldwin and Lachlan.

Section 11.1 explains the table and the four steps of the proof. Section 11.2 builds large models with few types, and Section 11.3 concludes that the theory is ω-stable. Section 11.4 builds prime models over sets. Sections 11.5 and 11.6 show that no infinite definable set can stay small while the model grows. Section 11.7 finds a strongly minimal set, and Section 11.8 puts the pieces together. Section 11.9 counts the countable models and looks at the questions that Morley's theorem has raised.

## Goals

After this chapter you can:

1. count the models of simple theories size by size;
2. build a model from an indiscernible sequence, and count the types in it;
3. build a prime model over a set in steps, and extend maps along these steps;
4. recognize a Vaughtian pair, and use one to build a large model with a countable infinite definable set;
5. find a strongly minimal formula in a theory without Vaughtian pairs;
6. prove Morley's theorem, and explain what each of its four steps contributes.

## Prerequisites

From F2 you need [[compactness-theorem|compactness]] (@thm:lsk-compactness) and the test of Tarski and Vaught (@thm:lsk-tarski-vaught). From F3 you need [[ordinal|ordinals]] with recursion (@thm:tfr-recursion) and products of infinite cardinals (@thm:crd-hessenberg). From Chapter 1 you need [[partial-elementary-map|partial elementary maps]] (@def:mstr-partial-elementary), elementary chains (@thm:mstr-elementary-chain) and elementary substructures of a given size (@thm:mstr-downward). From Chapter 2 you need [[indiscernible-sequence|indiscernible sequences]] (@thm:cpct-indiscernibles). From Chapters 7 and 8 you need [[complete-type|types]] and how to realize them (@prop:mtyp-realize), [[homogeneous-model|homogeneous models]] (@prop:mtyp-homogeneous-unique) and [[isolated-type|isolated types]] (@def:omty-isolated). From Chapter 10 you need the [[morley-rank|Morley rank]] and the degree, [[omega-stable-theory|ω-stable theories]] (@thm:morr-totally-transcendental), and the dimension of a [[strongly-minimal-set|strongly minimal set]] (@thm:morr-dimension-model).
