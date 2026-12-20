---
title: Monads and their algebras
---

An adjunction $F \dashv G$ from $\mathcal{C}$ to $\mathcal{D}$ gives the functor $G \circ F$ on $\mathcal{C}$. For the free monoid on a set, $G(F(X))$ is the set of the words in the letters of $X$. A word of words can be flattened to a word, and a letter is a word of length one. These two maps satisfy the laws of a monoid, one level up: the flattening is associative, and the letters are units for it. A functor with two such maps is a monad. @fig:mnd-list shows the flattening map for lists, and the lists of lists that it sends to $[a, b, b]$.

::: figure fig:mnd-list {fig=f6-mnd-list width=0.9}
The multiplication of the list monad flattens a list of lists. Left: $\mu$ sends the list of lists $[[a, b], [\,], [b], [a, a, b]]$ to the list $[a, b, b, a, a, b]$. It keeps the order of the entries and forgets the brackets, and the length $6$ of the result is the sum $2 + 0 + 1 + 3$ of the lengths. Right: the $4$ lists of nonempty lists that $\mu$ sends to $[a, b, b]$, one for each set of cut points among the $2$ gaps. The program flattens each list of lists with at most $3$ members of length at most $3$ on $\{a, b\}$. It checks that the nonempty preimages of a word of length $n$ number $2^{n-1}$ for $n$ from $1$ to $5$.
:::

Monads appear without any adjunction in sight. The lists, the subsets, the values that may be missing and the actions of a group all give monads on $\mathsf{Set}$. The closure of a space is a monad on the poset of its subsets. The ultrafilters on a set give a monad, and its algebras are the compact Hausdorff spaces. A monad has algebras, and the algebras for the list monad are the monoids. So a monad describes a kind of algebraic structure without naming its operations.

Each monad comes from an adjunction, in two extreme ways. The Kleisli category keeps only the free algebras, and the Eilenberg-Moore category keeps all of them. Beck's theorem says when the category $\mathcal{D}$ of an adjunction is the category of algebras of its monad. Groups, rings and modules pass this test, and topological spaces fail it. In programming, Moggi used monads for programs with effects, and Kleisli composition is the composition of such programs.

A Go package `monad` computes with monads on finite sets given by tables. It checks the monad laws, composes Kleisli arrows, lists the algebras of a monad on a finite set and lists the ultrafilters of a finite set.

## Goals

After this chapter you can:

- define a monad and a comonad, and check the laws for the list, maybe, power set and action monads on small sets;
- show that a monad on a poset is a closure operator, and that each adjunction gives a monad and a comonad;
- define the algebras for a monad, and identify them for the list, power set, maybe and action monads and for a closure operator;
- build the Kleisli and the Eilenberg-Moore categories, prove that every monad comes from an adjunction, and find the comparison functors;
- state and prove Beck's monadicity theorem, and decide whether the forgetful functors of groups, rings, modules and spaces are monadic;
- build the ultrafilter monad and state Manes's theorem on compact Hausdorff spaces;
- write programs with effects through the list, maybe and state monads in Go and in Lean.

## Prerequisites

From Chapter 1 you need [[monoid|monoids]], [[preorder|preorders]] and [[split-epimorphism|split epimorphisms]]. From Chapter 2 you need [[functor|functors]] and [[natural-transformation|natural transformations]]. From Chapter 3 you need [[equivalence-of-categories|equivalences of categories]] and the criterion of @thm:eqv-criterion. From Chapter 5 you need [[coequalizer|coequalizers]] and [[creates-limits|creation of limits]]. From Chapter 6 you need [[adjunction|adjunctions]], their units, counits and triangle identities, and [[galois-connection|Galois connections]]. From A3 you need [[group-action|group actions]] (A3, Chapter 4). From F3 you need [[set-filter|filters]] and ultrafilters (F3, @def:club-ultrafilter). From G1 you need the [[kuratowski-closure-operator|Kuratowski closure operator]] (G1, @thm:tsp-closure-axioms) and the [[top-compact-space|compact]] [[hausdorff-space|Hausdorff spaces]] described by ultrafilters (G1, @thm:fil-compact-ultrafilters).
