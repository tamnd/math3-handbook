---
title: Notes
---

## History

Leopold Löwenheim proved in 1915 that a sentence with an infinite model has a countable model [@lowenheim1915]. In 1934 Thoralf Skolem built a structure that satisfies the same sentences as the natural numbers and is not isomorphic to them [@skolem1934]. Alfred Tarski and Robert L. Vaught introduced elementary extensions in a paper of 1957, where they are called *arithmetical extensions* [@tarski1957]. The paper has the test for them, the theorem on unions, also for directed families, and the downward and upward theorems for given sizes. A footnote says that Tarski knew a general theorem on sizes in 1928.

Jerzy Łoś published in 1954 that a theory without finite models is complete if it is categorical in one infinite size [@los1954]. Robert L. Vaught wrote on complete theories in the same year [@vaught1954]. In addition Łoś asked how the uncountable sizes are related, and Michael Morley answered in 1965 [@morley1965]. The games of the exercise on $\mathbb{Z} + \mathbb{Z}$ go back to Andrzej Ehrenfeucht [@ehrenfeucht1961].

Interpretations of one theory in another were a tool in the book of Alfred Tarski, Andrzej Mostowski and Raphael M. Robinson of 1953 [@tarski1953]. Bruno Poizat credits Saharon Shelah with the structure $\mathfrak{M}^{\mathrm{eq}}$, in a paper of 1983 on elimination of imaginaries [@poizat1983]. Shelah's book on classification [@shelah1990] first appeared in 1978.

## Where it goes

Chapter 2 builds models with the four steps of Section 1.4 and finds the sentences that unions of chains keep. Chapter 4 uses diagrams to eliminate quantifiers. In Chapter 7 the partial elementary maps extend without a change of the target. Chapter 8 counts countable models, and Chapter 11 proves the milestone. In Chapter 10 the algebraic closure gets a dimension. F9 uses countable elementary substructures in set theory.

## Other books

[@marker2002, Chapters 1 and 2] and [@tentziegler2012, Chapters 1 and 2] are graduate texts that go faster, and [@tentziegler2012, Section 8.4] treats imaginaries. [@hodges1993, Chapters 1 to 3] has many more examples. [@kirby2019] is slower.

Mathlib has the language with constants as `FirstOrder.Language.withConstants`, the elementary diagram as `FirstOrder.Language.elementaryDiagram`, the downward theorem as `FirstOrder.Language.exists_elementarySubstructure_card_eq` and Vaught's test as `Cardinal.Categorical.isComplete` [@mathlib2026].
