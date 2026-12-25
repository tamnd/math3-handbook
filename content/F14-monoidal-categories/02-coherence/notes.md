---
title: Notes
---

## History

Stasheff studied spaces with a product that is associative up to a path, and then up to paths between paths. In 1963 he described the polyhedra of all bracketings [@stasheff1963]. In the same year Mac Lane proved the coherence theorem, by rewriting of words [@maclane1963natural]. His list of axioms was longer than the one of today, and Chapter 1 tells how Kelly shortened it.

Epstein proved a coherence theorem for functors in 1966 [@epstein1966b]. The proof of @thm:mlch-strictification by module endofunctors is in the paper of Joyal and Street on braided categories [@joyalstreet1993] and in the book of Etingof, Gelaki, Nikshych and Ostrik [@etingof2015, Chapter 2]. We followed that book for the four steps.

## Where it goes

From here on this volume writes tensor products without brackets, by the convention of @sec:mlch-coherence. Chapter 3 draws morphisms as string diagrams. A diagram shows neither brackets nor units, and this is safe because of @thm:mlch-coherence. Chapter 5 adds exchange maps to the formal morphisms. The two exchange maps $A \otimes B \to B \otimes A$ of a braided category can differ, and the plain word no longer decides if two morphisms are equal. One needs the braid that they draw.

@prop:mlch-skeletal is the start of a classification: a cocycle $\omega$ is what remains of the associator when all isomorphic objects are made equal. The associahedra lead to algebras and categories in which a product is associative up to a chain of higher and higher corrections. The volumes on algebraic topology and on higher categories study them.

## Mathlib

The free monoidal category is `FreeMonoidalCategory C` in Mathlib [@mathlib2026], for a type `C` of letters. The functor $\operatorname{ev}_X$ of @prop:mlch-free is `FreeMonoidalCategory.project`. The theorem that there is at most one formal morphism is the instance `FreeMonoidalCategory.subsingleton_hom`. It is deduced from `FreeMonoidalCategory.fullNormalizeIso`, the isomorphism between a word and its normal form. The normal form there has the brackets on the left and starts with the unit, as in @eq:mlch-normalize. The file says that the proof follows a paper of Beylin and Dybjer from 1996, who wrote it in a proof assistant.

The tactics are `monoidal`, `monoidal_nf` and `monoidal_coherence`. The monoidal structure on functors $\mathcal{C} \to \mathcal{C}$ is `endofunctorMonoidalCategory`. We did not find the category $\mathcal{E}(\mathcal{C})$, a strictification theorem or Isbell's example in Mathlib.

## Other books

[@maclane1998, Chapter VII] proves the theorem in one variable first and then for functors in several variables, and it has Isbell's example. [@etingof2015, Chapter 2] deduces the coherence theorem from strictification with a picture of a prism. The recursion for the maps $\varphi_v$ in our proof says the same with formulas. The same chapter has a strict model of graded spaces with a cocycle that uses a larger group.
