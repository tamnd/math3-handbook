---
title: Notes
---

## History

Baudisch studied these groups in 1981 under the name semifree groups [@baudisch1981]. Charney gives a survey [@charney2007]. Salvetti built complexes for the complements of hyperplanes in 1987 [@salvetti1987]. In the same year Gromov stated the condition on flag links [@gromov1987]. Sageev made cube complexes from codimension-1 subgroups in 1995 [@sageev1995]. Davis and Januszkiewicz showed in 2000 that each right-angled Artin group has finite index in a right-angled Coxeter group [@davisjanuszkiewicz2000]. Haglund and Wise introduced special cube complexes and the completion [@haglundwise2008], and Haglund studied subgroups of finite index in more general products along a graph [@haglund2008]. The theorems of Kahn and Markovic, of Bergeron and Wise and of Agol appeared from 2012 to 2013 [@kahnmarkovic2012; @bergeronwise2012; @agol2013].

## Where it goes

Volume A25 treats groups that act on cube complexes and the construction of Sageev in detail. G25 has Coxeter groups and their complexes, and G31 the geometry of $3$-manifolds.

## Other books

Chapters II.5 and III.$\Gamma$ of Bridson and Haefliger treat cube complexes and their groups [@bridsonhaefliger1999]. The book of Wise is the source for the hierarchies behind the theorem of Agol [@wise2021]. For the geometry of groups in general see [@drutukapovich2018].

Mathlib has `PresentedGroup`, with which $A_\Gamma$ can be defined, and `Group.ResiduallyFinite` [@mathlib2026]. The definition `Equiv.extendSubtype` is @thm:spcc-completion for one letter. It chooses the new arrows without any rule, so for joined letters the permutations need not commute. We found no cube complexes and no separable subgroups there.
