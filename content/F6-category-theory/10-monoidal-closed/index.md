---
title: Monoidal and cartesian closed categories
---

The product of sets behaves like the product of numbers. The sets $(A \times B) \times C$ and $A \times (B \times C)$ are not equal, but $((a, b), c) \mapsto (a, (b, c))$ is a bijection between them, and a one-point set is a unit up to a bijection. A monoidal category has a product of objects that is associative and has a unit up to given isomorphisms, which satisfy the pentagon and the triangle. The powers of numbers also have a match: a map $f \colon X \times Y \to Z$ is the same as a map $\hat{f} \colon X \to Z^Y$ whose values are maps (@fig:mcc-curry).

::: figure fig:mcc-curry {fig=f6-mcc-curry width=0.9}
A map of two variables and its curried form, as two tables, for $X = \{0, 1\}$, $Y = \{0, 1\}$ and $Z = \{0, 1, 2\}$. Left: the table of a map $f \colon X \times Y \to Z$, with one row for each of the four pairs $(x, y)$. Right: the table of the curried map $\hat{f} \colon X \to Z^Y$, with one row for each $x$. Each entry is a map $Y \to Z$, written as the pair of its values at $0$ and $1$. The program checks that currying is a bijection from the $3^4 = 81$ maps $X \times Y \to Z$ to the $9^2 = 81$ maps $X \to Z^Y$, and that uncurrying is its inverse.
:::

A category with finite products in which each functor $- \times A$ has a right adjoint is cartesian closed. Sets, small categories and presheaves are cartesian closed, and topological spaces are not. A closed monoidal category asks the same of $- \otimes A$, and vector spaces with the tensor product are the main instance.

The chapter defines monoidal categories and states the coherence theorem of Mac Lane: every diagram built from the associators and the unitors commutes. Braidings add a natural isomorphism $A \otimes B \to B \otimes A$. A monoid object is a monoid inside a monoidal category, and the monads of Chapter 8 are monoid objects. The chapter ends with the simply typed $\lambda$-calculus, whose terms are the morphisms of cartesian closed categories.

A Go package `monoidal` computes Kronecker products, checks the pentagon and the hexagons with signed permutation matrices, and curries maps of finite sets.

## Goals

After this chapter you can:

- define monoidal categories, and give their structure for sets, vector spaces, endofunctors and monoids;
- state the coherence theorem, and define lax and strong monoidal functors;
- define braided and symmetric monoidal categories, and give the sign rule on graded vector spaces;
- define monoid objects, and identify them in five monoidal categories;
- define closed monoidal and cartesian closed categories, and prove that vector spaces, sets and presheaves are closed;
- prove that topological spaces are not cartesian closed;
- read a typed $\lambda$-term as a morphism of a cartesian closed category.

## Prerequisites

The chapter uses [[functor-category|functor categories]] and horizontal composition (@def:fnt-functor-category, @def:fnt-horizontal), [[natural-isomorphism|natural isomorphisms]] (@def:fnt-natural-iso), [[categorical-product|products]] (@def:lim-product) and [[adjunction|adjunctions]] (@def:adj-adjunction) with their exponential instance (@prop:adj-exponential). It uses the [[yoneda-lemma|Yoneda lemma]] (@thm:yon-lemma) and [[monad|monads]] (@def:mnd-monad). The instances come from the [[tensor-product|tensor product]] of A2 (@thm:tp-universal) and the [[evaluation-map|evaluation map]] of G1 (@thm:fsp-exponential-law).
