---
title: What is known
---

This chapter proved the structure identity principle for standard notions of structure on a univalent category. Groups, monoids, magmas, partial orders and topological spaces are cases of it. This section says how far the principle goes in the literature, and what the libraries of proofs have of it. No proof of the chapter uses a result of this section.

## Structures with higher data

A standard notion of structure puts a set $P(x)$ of data on each object. Its morphisms respect the data in a proposition $H(f)$. So it describes structures of one level: sets with operations and properties. A category itself is not such a structure, since its morphisms form sets and not propositions.

Ahrens, North, Shulman and Tsementzis proved a general form, which they call the univalence principle [@ahrensnorthshulmantsementzis2025]. The abstract of the work says that equivalent mathematical structures are indistinguishable. It says that the proof applies to all set-based, categorical and higher-categorical structures defined in a non-algebraic and space-based style. It also applies to models of higher-order theories such as topological spaces. The structures are described by signatures in the style of Makkai's first-order logic with dependent sorts. Each signature has a univalence condition, which generalizes the completeness condition of Rezk for Segal spaces. The abstract says that the work extends earlier work on the structure identity principle and on univalent categories. We state this work and do not prove it.

Rezk introduced complete Segal spaces as a model of the homotopy theory of homotopy theories [@rezk2001]. By the notes to Chapter 9 of the book, univalent categories correspond to complete Segal spaces when one reads the type theory in the model of simplicial sets [@hottbook2013]. This is the origin of the name *Rezk completion*.

## Groups as types

In @sec:sipr-rezk the completion of $\mathbf{B}G$ has a type of objects that is a $1$-type, has a point $I(\star)$, and has any two points merely equal. Its loops at $I(\star)$ correspond to the elements of $G$. By part 1 of @lem:sipr-idtoiso-laws, concatenation of loops corresponds to composition of isomorphisms in the other order, so $g \mapsto g^{-1}$ turns it into the product of $G$. So a group gives a pointed $1$-type with any two points merely equal, whose loops form a group isomorphic to $G$. Buchholtz, van Doorn and Rijke start from such types, which they call pointed connected, and define a group as the type of loops of one of them [@buchholtzvandoornrijke2018]. They also study the higher groups that come from types of higher levels.

## The libraries

On 29 December 2026 we opened two libraries of univalent mathematics.

1. UniMath is a library for the proof assistant Rocq, and its aim is to formalize mathematics from the univalent point of view [@unimath2026]. Its file `CategoryTheory/RezkCompletions/Construction.v` builds the Rezk completion as a univalent category. It proves that the functor into it is fully faithful and essentially surjective and has the universal property.
2. agda-unimath is a community library of univalent mathematics in the proof assistant Agda [@agdaunimath2026]. It has a file `foundation/structure-identity-principle.lagda.md` on the identity types of $\Sigma$-types, and a file `category-theory/categories.lagda.md` on univalent categories.

Both libraries assume the univalence axiom, as this chapter does.

## What comes next

Chapter 12 turns to Lean and its library Mathlib. In Lean a proof of $a = b$ lies in the universe of propositions, and any two proofs of it are equal. So a path between objects carries no data. Mathlib has categories, the isomorphisms in a category (`CategoryTheory.Iso`) and the isomorphisms of groups (`MulEquiv`). It cannot state @thm:sipr-principle or @cor:sipr-groups with their content. There $G = H$ is a proposition, but the isomorphisms $G \cong H$ form a set with more than one element in general. The classical theory of categories, with functors, natural transformations, adjunctions and the Yoneda lemma, is in the book F6 Category Theory.

::: check chk:sipr-known

1. Why is a precategory not a structure in the sense of @def:sipr-notion-of-structure on $\mathsf{Set}_i$?
2. Let $G := \mathbb{Z}/2$. How many loops does the point $I(\star)$ of the completion of $\mathbf{B}G$ have?
3. In Lean, why can there be no equivalence between $G = H$ and the isomorphisms of two groups with two isomorphisms between them?
:::
