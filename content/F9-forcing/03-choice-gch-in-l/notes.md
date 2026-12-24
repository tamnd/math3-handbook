---
title: Notes
---

## History

Kurt Gödel announced the consistency of AC and GCH in 1938 [@godel1938], and his book of 1940 has the full proofs [@godel1940]. Ronald Jensen studied $\mathbf{L}$ much more closely. The paper [@jensen1972] contains the diamond principle and the Suslin tree in $\mathbf{L}$.

Michail Suslin's question is Problem 3 in the first volume of Fundamenta Mathematicae [@suslin1920]. Đuro Kurepa turned it into a question about trees in his work on ramified sets [@kurepa1935]. This work also contains the tree of Nachman Aronszajn. Stanley Tennenbaum [@tennenbaum1968] and Thomas Jech [@jech1967] showed with forcing that ZFC does not refute the existence of a Suslin line. Robert Solovay and Tennenbaum showed that ZFC does not prove it [@solovaytennenbaum1971].

## Where it goes

Chapters 6 and 8 often start from a model of GCH, and @thm:gchl-consistency gives it at no cost. Section 7.6 uses Suslin trees as posets, and Sections 9.4 and 9.7 give a model without them. Chapter 10 uses the condensation lemma for the measurable cardinals. Section 11.6 looks at the reals of $\mathbf{L}$ and their well-order.

## Other books

The books [@kunen2011, Sections II.6, III.5 and III.7] and [@jech2003, Chapters 9, 13 and 15] treat all subjects of this chapter. The book [@devlin1984] is about $\mathbf{L}$ from the first page to the last.

Mathlib has clubs as `IsClub` and stationary sets as `IsStationary`, and the cardinals $\mathfrak{c}$ and $\aleph_1$ as `Cardinal.continuum` and `Cardinal.aleph 1` [@mathlib2026]. GCH can be stated there in one line. The class $\mathbf{L}$ and Suslin trees are not there yet.
