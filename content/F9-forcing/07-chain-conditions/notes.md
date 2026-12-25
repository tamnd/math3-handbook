---
title: Notes
---

## History

Paul Cohen used the countable chain condition in his first papers on forcing [@cohen1963]. In 1963 Robert Solovay changed finitely many of the values $2^{\aleph_n}$ in the same way, and William Easton soon did this for all regular cardinals at the same time [@kanamori2008; @easton1970]. The products of Section 7.5 are the main tool in his work and in Solovay's paper on measurable sets of reals [@solovay1970]. That paper uses the collapse of all cardinals below an inaccessible one, which has its name from Azriel Lévy.

Edward Marczewski proved that products of topological spaces preserve the property named after Bronisław Knaster [@marczewski1947]. He asked the same question for the countable chain condition. Đuro Kurepa showed that the square of a Suslin line does not satisfy it. A later survey tells this story [@rinot2014]. Paul Erdős and Alfred Tarski studied the possible sizes of antichains in 1943 [@erdostarski1943]. The trees with many branches have their name from Kurepa, and Jack Silver found the model without them [@silver1971a].

James Baumgartner, Leo Harrington and Eugene Kleinberg added a club inside a stationary set in a paper of two pages [@baumgartnerharringtonkleinberg1976]. Saharon Shelah introduced proper forcing, and his book [@shelah1998] is still the main source for it. Matthew Foreman, Menachem Magidor and Shelah studied the larger class of all posets that preserve the stationary subsets of $\omega_1$ [@foremanmagidorshelah1988].

## Where it goes

Chapter 8 changes the values of $2^\kappa$ at many regular cardinals at once. It uses @thm:pcar-product to split the poset at each cardinal: a closed part above and a part with a chain condition below. Section 9.4 returns to the Knaster property under Martin's axiom, and Chapter 9 also states the proper forcing axiom. Section 11.8 uses the Lévy collapse of an inaccessible cardinal to $\omega_1$ to build a model in which each set of reals is measurable.

## Other books

The book [@kunen2011, Sections III.6, IV.7, V.1 and V.7] has the main theorems of this chapter with the same conventions. The book [@jech2003, Chapters 15 and 31] treats chain conditions, products, the Lévy collapse and proper forcing. There "$\kappa$-closed" also allows sequences of length $\kappa$. In our words, a $\kappa$-closed poset of that book is $\kappa^+$-closed.

Mathlib has the facts on unions of small sets that @thm:pcar-cc uses, for example `Set.countable_iUnion`, and it has the ordinal $\omega_1$ as `Ordinal.omega 1` [@mathlib2026]. Forcing over a model of ZFC is not there.
