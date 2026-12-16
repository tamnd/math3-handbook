---
title: Peano arithmetic and its nonstandard models
---

F1 proved that any two Peano systems are isomorphic, so the Peano axioms describe the natural numbers up to isomorphism. Chapter 8 found a structure that satisfies each true sentence about $(\mathbb{N}, 0, S, +, \cdot, <)$, but is not isomorphic to it. Both results are correct. The difference lies in the induction axiom. In F1 it speaks about all subsets of the numbers. A first-order sentence can speak only about the elements, so a first-order theory can state induction only for the sets that formulas define.

This chapter writes down the first-order Peano axioms and studies what they prove and what they leave open. A model of them with an element above all numerals is a *nonstandard model*. Its elements begin with a copy of $\mathbb{N}$, and the rest of the elements come in blocks, each ordered like $\mathbb{Z}$. When the model is countable, the blocks are ordered like $\mathbb{Q}$. @fig:pa-opening shows this order.

::: figure fig:pa-opening {fig=f2-pa-opening width=0.95}
The order of a countable nonstandard model of Peano arithmetic. It starts with the standard numbers $0, 1, 2, \dots$, a copy of $\mathbb{N}$. Above them come blocks, each a copy of $\mathbb{Z}$, around elements such as $c$, $2c$ and $c^2$. The blocks have no first and no last element, and between any two blocks lies a third, so the blocks are ordered like $\mathbb{Q}$.
:::

@sec:pa-two-kinds compares the induction axiom of F1 with its first-order form. @sec:pa-axioms gives Robinson arithmetic $\mathsf{Q}$ and Peano arithmetic $\mathsf{PA}$. @sec:pa-proves derives the laws of arithmetic in $\mathsf{PA}$, and shows that $\mathsf{Q}$ computes the truth of each sentence with bounded quantifiers. @sec:pa-nonstandard builds nonstandard models and finds their order. @sec:pa-overspill proves overspill, which says that a formula true at each standard number is true at a nonstandard number too. @sec:pa-presburger looks at the numbers with addition and without multiplication, where each sentence is decided by the axioms. @sec:pa-independent states theorems about the natural numbers that are true but that $\mathsf{PA}$ does not prove.

## Goals

After this chapter you can:

- explain why first-order induction covers only the definable sets, and why that permits nonstandard models;
- state the axioms of $\mathsf{Q}$ and $\mathsf{PA}$, and derive laws of arithmetic from them;
- show with a countermodel that $\mathsf{Q}$ does not prove a sentence;
- decide the truth of a sentence with bounded quantifiers, by hand and with a program;
- describe the order of a countable nonstandard model of $\mathsf{PA}$ and prove that it has this form;
- use overspill to find nonstandard elements with given properties;
- compute Goodstein sequences, and state what Peano arithmetic cannot prove about them.

## Prerequisites

You need Chapter 8: compactness (@thm:lsk-compactness), countable models (@cor:henk-countable-model) and the nonstandard model of @prop:lsk-nonstandard-n. From Chapter 9 you need definable sets (@def:dfn-definable), Cantor's theorem on countable dense orders (@thm:dfn-cantor) and the periodic sets of Presburger arithmetic (@prop:dfn-presburger-periodic). From Chapter 7 you need the completeness theorem in the form of @cor:henk-strong-completeness. From F1 you need Peano systems (@def:peano-system), [[proof-by-induction|proof by induction]] and division with remainder (@thm:division-algorithm).
