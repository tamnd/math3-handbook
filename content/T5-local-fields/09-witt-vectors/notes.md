---
title: Notes
---

## History

Hasse and Schmidt asked in 1934 how a complete field with a discrete valuation depends on its residue field [@hasseschmidt1934]. In 1936 Teichmüller used the multiplicative representatives for this question [@teichmuller1936]. One year later Witt published the polynomials of this chapter [@witt1937b]. His paper has both applications: the complete fields of characteristic $0$ with a perfect residue field, and the cyclic extensions of degree $p^n$ in characteristic $p$. @lem:lwit-dwork is due to Dwork. It makes the proof of @thm:lwit-integral short.

In 2021 Commelin and Lewis described their formal theory of Witt vectors in Lean [@commelinlewis2021]. A formal proof cannot pass over the lift to a polynomial ring in silence, so they wrote tactics for this step. Scholze's theory of perfectoid spaces from 2012 is a modern use of the tilts in @sec:lwit-view [@scholze2012].

## Where it goes

Chapter 10 describes abelian extensions of local fields, and in characteristic $p$ the extensions of @thm:lwit-artin-schreier are among them. T14 has the theory of @sec:lwit-view: tilting, the ring $W(R)$ and its map $\theta$. There are also Witt vectors that serve all primes at once. Their ghost components belong to all natural numbers in place of the powers of $p$, and [@hazewinkel2009] treats them.

## Other books

The ring $W(A)$ and the classification of the complete rings are in a short form in [@serre1979, Chapter II, Sections 5 and 6]. The exercises of [@neukirch1999, Chapter II, Section 4] develop the theory step by step. A long survey with many other constructions is [@hazewinkel2009].

Mathlib has the ring `WittVector p R` for each commutative ring $R$ [@mathlib2026]. The theorem `wittStructureInt_existsUnique` is @thm:lwit-integral. The rules $FV = p$ and $VF = p$ are `WittVector.frobenius_verschiebung` and `WittVector.verschiebung_frobenius`, and `WittVector.equiv` is the isomorphism $W(\mathbb{F}_p) \cong \mathbb{Z}_p$. For a perfect field the discrete valuation ring is `WittVector.isDiscreteValuationRing`. The map $\theta$ is `WittVector.fontaineTheta`. @thm:lwit-mixed and @thm:lwit-artin-schreier are open tasks for the Lean text of this handbook.
