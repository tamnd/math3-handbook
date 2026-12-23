---
title: Notes
---

## History

Hilbert introduced the inertia group and the chain of the ramification groups for number fields in 1894, in his theory of Galois extensions [@hilbert1894a]. The question for quotient groups stayed open for a long time. Herbrand answered it in 1931 with the function that now has his name [@herbrand1931]. He died in the same year in an accident in the mountains, at the age of $23$.

Hasse studied the breaks of abelian extensions in 1930 to describe the conductor in class field theory, and found that the upper breaks are whole numbers [@hasse1930]. Arf removed the hypothesis of a finite residue field in his thesis, published in 1940 [@arf1940]. His proof looks at the values that a certain ring of power series can take, and such rings are now called Arf rings.

If the residue extension is not separable, then one generator can be missing, and the lower numbering breaks down. Abbes and Saito defined an upper numbering in this case in 2002, with methods from geometry [@abbessaito2002].

## Where it goes

Chapter 8 computes the different of $L/K$ as the sum of the numbers $\lvert G_i \rvert - 1$. Chapter 10 has local fields of characteristic $p$, in which the breaks of extensions of degree $p$ are not bounded. Chapter 11 uses the solvable structure to study the whole absolute Galois group. In T6 the reciprocity map sends the unit group $U_K^{(m)}$ to the group with the upper number $m$. This explains @thm:lrmg-hasse-arf for local fields, because the filtration of the units has only whole numbers. In T12 the ramification groups measure how wild a representation of a Galois group is.

Mathlib has the decomposition group and the inertia group of a valuation ring (`ValuationSubring.decompositionSubgroup`, `ValuationSubring.inertiaSubgroup`). In the version of 16 November 2026 its file on ramification groups names the higher groups as open work [@mathlib2026].

## Other books

[@serre1979, Chapters III to V] is the standard text for this chapter, and it proves the theorem of Hasse and Arf. [@neukirch1999, Chapter II, Sections 9 and 10] has the ramification groups with a slightly different way to Herbrand's theorem.
