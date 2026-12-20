---
title: "Link: equivalence of categories"
---

This section meets F6. It reads the groupoid model and the univalence axiom in the language of categories, and states the form that univalence takes for categories. The later chapters do not depend on it.

## Equivalent categories {#sec:idty-f6-link link=F6}

The groupoid model of Section 11.4 interprets a type as a [[groupoid|groupoid]], a category in which every morphism is an isomorphism. Its universe near $\mathrm{Bool}$ is the groupoid of the sets with two elements and the bijections. F6 gave an [[equivalence-of-categories|equivalence of categories]] between this groupoid and the category with one object whose morphisms are the two permutations of two elements (@def:eqv-equivalence, @ex:eqv-bijections). An equivalence keeps the objects up to isomorphism and the morphisms exactly, so the two loops at $\mathrm{Bool}$ in @fig:idty-groupoid-model are the two permutations.

In set theory, equivalent categories are seldom equal, and a statement about categories that changes under equivalence is considered badly formed. Univalent foundations turn this practice into a theorem. A category in homotopy type theory has a type of objects and a set of morphisms between any two objects. It is univalent when, for any two objects $a$ and $b$, the map from $\mathrm{Id}(a, b)$ to the isomorphisms from $a$ to $b$, defined by path induction as $\mathrm{idtoeqv}$ is, is an equivalence. Ahrens, Kapulkin and Shulman proved that for univalent categories $\mathcal{C}$ and $\mathcal{D}$, the map from $\mathrm{Id}(\mathcal{C}, \mathcal{D})$ to the equivalences of categories from $\mathcal{C}$ to $\mathcal{D}$ is an equivalence of types [@ahrens2015; @hottbook2013, Chapter 9]. So equivalent univalent categories are equal, and every construction on categories respects equivalence, by transport. The same paper gives each category a univalent completion, its Rezk completion, with a functor to it that is fully faithful and surjective on objects up to isomorphism.
