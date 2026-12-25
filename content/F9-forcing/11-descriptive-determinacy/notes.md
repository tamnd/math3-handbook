---
title: Notes
---

## History

Henri Lebesgue used in 1905 that the projection of a Borel set is a Borel set, and he took this as a trivial fact [@lebesgue1905]. Ten years later Mikhail Suslin, a student of Nikolai Lusin in Moscow, found the error. In his short paper of 1917 he defined the analytic sets and stated, without a proof, that a set is Borel if it and its complement are analytic [@suslin1917]. Lusin announced their regularity in the same volume [@lusin1917]. Suslin died in 1919. In 1925 Lusin and Wacław Sierpiński introduced the projective sets, and soon it was not possible to go on. Section 11.6 explains why: Kurt Gödel saw in 1938 that $\mathbf{L}$ has a simple set that is not measurable. The absoluteness theorem is from Joseph Shoenfield [@shoenfield1961]. Richard Mansfield proved a perfect set theorem for $\boldsymbol{\Sigma}^1_2$ sets [@mansfield1970].

Stanisław Mazur invented the game of Section 11.8 before the Second World War, and Stefan Banach found the theorem about it. The first published proof of a general form is from John Oxtoby [@oxtoby1957]. David Gale and Frank Stewart proved the theorem on open games in 1953 and showed that not all games are determined [@galestewart1953]. Morton Davis solved the $\boldsymbol{\Sigma}^0_3$ games and wrote down the perfect set game [@mortondavis1964]. Jan Mycielski and Hugo Steinhaus proposed the axiom of determinacy in 1962 [@mycielskisteinhaus1962]. The measurable cardinal entered in 1970 with the theorem of Donald Martin [@martin1970], and five years later he proved Borel determinacy without it [@martin1975].

## Where it goes

The volume F17 studies the definable sets of reals, and the volume F16 studies the large cardinals of Section 11.9. The absoluteness of Section 11.5 is a tool in each part of set theory that uses forcing.

## Other books

The book [@kechris1995] is the standard text on Borel and analytic sets and their games. The book [@moschovakis2009] goes on to the projective sets and determinacy, and it tells the history in detail. For the way from large cardinals to determinacy see [@kanamori2003, Chapter 6]. Shorter treatments are [@jech2003, Chapters 11, 25 and 33]. Measure and category stand side by side in [@oxtoby1980].

Mathlib has analytic sets as `MeasureTheory.AnalyticSet`, Lusin's separation theorem as `MeasureTheory.AnalyticSet.measurablySeparable`, and Suslin's theorem as `MeasureTheory.AnalyticSet.measurableSet_of_compl` [@mathlib2026]. A set with the property of Baire is there a `BaireMeasurableSet`. The perfect set theorem is there for closed sets. Sven Manthe formalized the proof of Borel determinacy in Lean [@manthe2026].
