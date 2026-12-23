---
title: Notes
---

## History

Kurt Gödel announced in 1938 that the axiom of choice and the generalized continuum hypothesis are consistent relative to the other axioms [@godel1938]. The full proofs appeared as a book in 1940 [@godel1940]. There he builds the constructible sets with finitely many operations, as in @exr:cstr-goedel-operations.

András Hajnal [@hajnal1956] and Azriel Lévy [@levy1960a] studied constructibility relative to a given set. John Myhill and Dana Scott published a paper on ordinal definability in 1971 [@myhillscott1971]. In the same year Kenneth McAloon proved consistency results on this notion [@mcaloon1971], and in 1974 he studied what happens if one forms $\mathbf{HOD}$ again and again [@mcaloon1974].

## Where it goes

Chapter 3 finds one definable well-order of $\mathbf{L}$ and proves GCH in $\mathbf{L}$. The proof of GCH uses the sentence $\sigma$ of Section 2.6. The models of forcing in Chapter 4 often start from a model of $\mathbf{V} = \mathbf{L}$. Section 6.8 uses the idea of names with ordinals from Section 2.8 for a model without choice, and Chapter 11 studies $\mathbf{L}(\mathbb{R})$. The volume F16 on large cardinals treats inner models that are larger than $\mathbf{L}$.

## Other books

[@kunen2011, Section II.6] and [@jech2003, Chapter 13] treat the constructible universe, and the chapter of Jech treats ordinal definable sets too. The book [@devlin1984, Chapter II] studies $\mathbf{L}$ in more detail, and its later chapters go much further.

Mathlib has definable sets as `Set.Definable` and `Set.Definable₁`, and the stages $V_\alpha$ as `ZFSet.vonNeumann` [@mathlib2026]. These two are what a definition of $L_\alpha$ in Lean can start from.
