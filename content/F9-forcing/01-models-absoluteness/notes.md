---
title: Notes
---

## History

Thoralf Skolem gave a lecture on the axioms of set theory in Helsinki in 1922. From a theorem of Löwenheim he derived that the axioms of Zermelo, if they are consistent, have a countable model, and he explained why this is no contradiction [@skolem1923a]. Ernst Zermelo studied the models of his axioms with replacement and foundation in 1930 [@zermelo1930]. John von Neumann gave an early proof of relative consistency for axioms of set theory in 1929 [@vonneumann1929c]. Kurt Gödel used the method in 1938 for the axiom of choice and the generalized continuum hypothesis [@godel1938].

Ladislav Rieger proved in 1957 that the other axioms are consistent with a set that is an element of itself, if they are consistent [@rieger1957]. The reflection principle is due to Azriel Lévy [@levy1960] and Richard Montague [@montague1961]. Lévy classified the formulas of set theory by their unbounded quantifiers in 1965 [@levy1965], and the $\Delta_0$, $\Sigma_1$ and $\Pi_1$ formulas are the start of his hierarchy. The collapse carries the name of Andrzej Mostowski. Paul Cohen started forcing with a countable model of the axioms [@cohen1963].

## Where it goes

Chapter 2 builds the smallest inner model $\mathbf{L}$, and Chapter 3 shows that GCH and ◊ are true in it. Chapter 4 starts with a countable transitive model and a poset, and Chapter 5 constructs the extension $M[G]$. Section 5.8 completes the argument of Section 1.7. Countable elementary submodels come back in Chapters 7, 9 and 10.

## Other books

[@kunen2011, Chapters I and II] and [@jech2003, Chapters 12 and 13] treat the same subjects.

Mathlib has transitive sets as `ZFSet.IsTransitive`, the rank as `ZFSet.rank` and the stages as `ZFSet.vonNeumann`. The downward theorem of Löwenheim and Skolem is `FirstOrder.Language.exists_elementarySubstructure_card_eq` [@mathlib2026].
