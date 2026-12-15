---
title: Compactness and the Löwenheim-Skolem theorems
---

Chapter 7 proved that each consistent theory has a model. This chapter asks what the models of a theory look like, and the answers show what first-order logic can say and what it cannot say. Two tools give most of the answers. The compactness theorem says that a set of sentences has a model as soon as each finite part of it has one. The theorems of Löwenheim and Skolem say that a theory with an infinite model has models of many infinite sizes.

The first example shows the method. Take all sentences that are true in the natural numbers, add a new constant $c$, and add the sentences $c > 0$, $c > 1$, $c > 2$ and so on. Each finite part of this set has a model: the natural numbers, with $c$ a number larger than the finitely many numbers that the part names. By compactness the whole set has a model. In that model $c$ is larger than each of the numbers $0, 1, 2, \dots$, so the model is not the natural numbers. But it satisfies each sentence that the natural numbers satisfy. @fig:lsk-opening shows the picture.

::: figure fig:lsk-opening {fig=f2-lsk-opening width=0.95}
A model of all sentences true in $\mathbb{N}$, with one more element. The values of the numerals $\bar{0}, \bar{1}, \bar{2}, \dots$ form a copy of $\mathbb{N}$ on the left. The element $c$ lies above all of them. Each finite part of the theory, such as $\{\bar{0} < c, \bar{1} < c, \bar{2} < c\}$, has a model in $\mathbb{N}$ with $c = 3$, and compactness gives a model of all the parts at once.
:::

@sec:lsk-compactness proves compactness from the completeness theorem, and @sec:lsk-uses applies it. @sec:lsk-ultraproducts gives a second proof, which does not use derivations: it builds a model of the whole set from models of its finite parts, with an ultrafilter of Chapter 2 to decide which sentences hold. @sec:lsk-elementary compares two structures by the formulas that they satisfy. @sec:lsk-downward and @sec:lsk-upward prove the two theorems of Löwenheim and Skolem, and @sec:lsk-limits lists what first-order logic cannot say.

## Goals

After this chapter you can:

- state the compactness theorem and prove it from the completeness theorem;
- use compactness to build infinite models, models of characteristic $0$ from models of large characteristic, and models of arithmetic with an infinite element;
- define an ultraproduct, prove Łoś's theorem, and use it to prove compactness a second time;
- define elementary equivalence, elementary substructures and elementary embeddings, and apply the Tarski-Vaught test;
- prove the downward Löwenheim-Skolem theorem with Skolem functions, and explain Skolem's paradox;
- prove the upward Löwenheim-Skolem theorem with new constants and compactness;
- show that finiteness, well-ordering and the structure of the natural numbers cannot be said by first-order sentences.

## Prerequisites

You need Chapter 7: the model existence theorem and the completeness theorem (@thm:henk-model-existence, @thm:henk-completeness, @cor:henk-countable-model), and for languages of any size @prop:henk-any-language. From Chapter 6 you need @cor:fnd-consistent-if-model. From Chapter 5 you need structures, satisfaction and models (@def:fol-structure, @def:fol-satisfaction, @thm:fol-coincidence, @def:fol-model, @prop:fol-at-least-n), substructures and isomorphisms (@def:fol-substructure, @prop:fol-substructure-qf, @def:fol-isomorphism, @thm:fol-isomorphism-invariance). From Chapter 2 you need filters and ultrafilters (@def:bool-filter, @def:bool-ultrafilter, @prop:bool-ultrafilter-char) and the ultrafilter lemma (@thm:bool-ultrafilter-lemma). From F1 you need [[countable-set|countable sets]] and their unions (@prop:card-product-countable, @prop:card-countable-union) and the comparison of sizes (@def:card-at-most).
