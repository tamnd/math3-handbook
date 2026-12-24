---
title: Forcing posets, dense sets and generic filters
---

You know a list of sets of natural numbers, and you want a set that is not in the list. You can build it in small pieces. Each piece is finite, and each piece makes the new set differ from one more set of the list. @fig:fpos-opening shows the first steps for a list that starts with the empty set, the set $\omega$, the even numbers, the primes and the squares.

::: figure fig:fpos-opening {fig=f9-fpos-opening width=0.95}
Finite pieces of a set $b \subseteq \omega$. The sign 1 at the place $k$ says that $k$ is in $b$, the sign 0 says that it is not, and an empty box says that nothing is decided. Each row adds what one demand needs, in colour: $b$ must differ from the set $a_n$ of the list. The ring marks the place of the difference. The last two demands are met already by the third piece.
:::

If a model $M$ of set theory is countable, then the sets of natural numbers in $M$ form such a list, seen from outside. The same method builds a set $b$ that is not in $M$. But we want more. We want to add $b$ to $M$ and get a larger model of ZFC. For this, $b$ must be as free from special properties as possible. This chapter makes the last sentence exact.

Section 4.1 asks what a set looks like that meets a countable list of demands. Section 4.2 turns the pieces into the conditions of a poset and the demands into dense sets. Section 4.3 defines generic filters. They exist for a countable model, and the model does not contain them if each condition has two incompatible extensions. Section 4.4 looks at what they give: a new real, a map from $\omega$ onto a large ordinal, or many different reals. Section 4.5 compares this with the Baire category theorem. Section 4.6 puts each poset inside a complete Boolean algebra, and Section 4.7 says when two posets do the same work. Section 4.8 treats posets with many symmetries, and Section 4.9 gives the finite case to a program.

## Goals

After this chapter you can:

- check that a set is dense, open dense or predense in a poset, and find maximal antichains;
- prove that a filter meets each set of a countable family of dense sets;
- say what a generic filter over a countable transitive model is, and prove that it is not in the model if each condition has two incompatible extensions;
- choose a poset whose generic filter gives a function that you want;
- read the Baire category theorem and Cantor's theorem on countable dense orders as statements on filters;
- find the complete Boolean algebra of a poset;
- carry generic filters along a dense embedding;
- find automorphisms that make two conditions compatible.

## Prerequisites

You need countable transitive models (@def:absm-ctm, @thm:absm-ctm) and absolute formulas (@thm:absm-delta-zero, @prop:absm-basic-notions) from Chapter 1. From F3 you need the axiom of choice with Zorn's lemma (@thm:cho-zorn) and dependent choice (@def:cho-dependent-choice). Section 4.6 uses Boolean algebras from F2 (@def:bool-algebra) and the closure and the interior of a set from G1 (@def:tsp-closure, @def:tsp-interior). Section 4.5 uses the topology of $2^\omega$ and the Baire category theorem (@thm:baire-category). Chapters 2 and 3 are not needed.
