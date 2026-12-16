---
title: The axiom of choice, Zorn's lemma and the well-ordering theorem
---

Four statements look different. Each family of nonempty sets has a function that picks a point from each set. Each set has a well-order. Each partial order in which each chain has an upper bound has a maximal element. Any two sets have sizes that compare. Over the axioms of ZF, these four statements are equivalent: from any one of them you can prove the other three. @fig:cho-opening shows the arrows that this chapter proves.

::: figure fig:cho-opening {fig=f3-cho-opening width=0.8}
The axiom of choice, the well-ordering theorem, Zorn's lemma and the comparability of sets. Each arrow is an implication over ZF, with the section that proves it. A path of arrows leads from each box to each other box, so the four statements are equivalent.
:::

Chapter 1 stated the axiom of choice with the other axioms of ZFC (@def:zfc-choice). This chapter gives its equivalent forms and its uses. Zermelo's well-ordering theorem follows from choice by a transfinite recursion, and Hartogs' theorem of Chapter 6 makes the recursion stop. Zorn's lemma follows in the same way. Zorn's lemma is the form that most of algebra uses: it gives a total order that extends a partial order, a maximal independent set in a graph, and a basis of each vector space. The last sections look at weaker forms of choice, at what they prove, and at Mathlib, where choice is an axiom of the logic.

## Goals

After this chapter you can:

- state the axiom of choice as a choice function, as a nonempty product, as a right inverse of a surjection and as a set that meets each set of a disjoint family once;
- prove the well-ordering theorem and Zorn's lemma from the axiom of choice, by transfinite recursion;
- prove that choice, well-ordering, Zorn's lemma and comparability are equivalent over ZF;
- use Zorn's lemma, Tukey's lemma and the Hausdorff maximal principle to prove that maximal objects exist;
- compute a linear extension and a maximal chain of a finite poset, with @alg:cho-linear-extension and @alg:cho-maximal-chain;
- say what countable choice and dependent choice prove, and where a proof makes infinitely many choices;
- read the Mathlib statements `Classical.choice`, `zorn_le`, `zorn_subset` and `Function.Embedding.total`.

## Prerequisites

You need partial and total orders, upper bounds and maximal elements from F1, Chapter 6 (@def:partial-order, @def:total-order, @def:upper-bound, @def:maximal-element), and right inverses from F1, Chapter 5 (@def:left-inverse). You need the axiom of choice from Chapter 1 (@def:zfc-choice), well-orders and ordinals from Chapter 3 (@def:wo-well-order, @thm:wo-ordinal-type), transfinite recursion from Chapter 4 (@thm:tfr-recursion), and Hartogs' theorem and cardinals from Chapter 6 (@thm:crd-hartogs, @def:crd-cardinal).
