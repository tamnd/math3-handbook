---
title: Notes
---

## History

Paul Cohen announced his results in the spring of 1963 and published them in two parts [@cohen1963; @cohen1964]. A manuscript of April 1963 already had four of them. The first two are one new real, and many new reals with the failure of CH. In the third model the reals have no well-order, and in the fourth choice fails for a countable family of pairs. Cohen found the Δ-system lemma for himself and used it to show that cardinals are preserved. In June 1963 Cohen and Robert Solovay found, each on his own, that the continuum in the first model in which CH fails is exactly $\aleph_2$ [@kanamori2008]. Cohen's book gives the proofs in the form of 1966 [@cohen1966].

The Δ-system lemma for uncountable families of finite sets goes back to a note by N. A. Shanin [@shanin1946]. Erdős and Rado studied such systems for sets of all sizes, and gave the bound of Section 6.9 [@erdosrado1960]. Solovay determined which values $2^{\aleph_0}$ can have [@solovay1965]. William Easton did this for all regular cardinals at once [@easton1970].

The model of Section 6.8 is often called the basic Cohen model. The use of permutations to make choice fail is older: Fraenkel and Mostowski built models of set theory with atoms in this way. Solomon Feferman and Azriel Lévy found in 1963 a model of ZF in which the set of the reals is a countable union of countable sets [@kanamori2008]. J. D. Halpern and Lévy proved that in the basic Cohen model each Boolean algebra has a prime ideal, although choice is false [@halpernlevy1971].

## Where it goes

Chapter 7 studies the countable chain condition and its variants, and it asks which other posets preserve cardinals. Chapter 8 changes $2^{\kappa}$ for many cardinals $\kappa$ at the same time. Chapter 9 forces again and again, and gets a model in which every set of $\aleph_1$ reals has measure zero and Suslin's hypothesis is true. Chapter 12 tells how the theorem of Section 6.4 was checked by a computer.

The same theorem has a proof with sheaves: the conditions become the open sets of a site, and the names become the objects of a topos. The volume F10 on categories and toposes shows it.

## Other books

[@kunen2011, Chapters III and IV] is the closest to this chapter, with more on the combinatorics of the countable chain condition. [@jech2003, Chapters 14 and 15] uses Boolean-valued models, and it has a section on symmetric submodels with more examples. Nik Weaver explains forcing for mathematicians from other fields, with many short applications [@weaver2014]. In Lean with Mathlib, CH is the equation `Cardinal.continuum = Cardinal.aleph 1` between two cardinals of the library. Jesse Han and Floris van Doorn proved the independence in Lean 3 [@han2020].
