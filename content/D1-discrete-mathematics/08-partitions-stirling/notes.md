---
title: Notes
---

## History

J. Stirling gave tables of both kinds of numbers in 1730, in his book on series and finite differences [@stirling1730]. He used them to change between powers $x^n$ and the products $x(x - 1) \cdots (x - k + 1)$, as in @eq:ptn-powers and @prop:ptn-rising-expansion. The meaning of the numbers as counts of partitions and of cycles came much later. A. L. Cauchy wrote permutations as products of cycles in the early nineteenth century, and he proved that each permutation has one cycle decomposition, as in @thm:cycle-decomposition-unique.

G. Dobiński summed the series $\sum_m m^n/m!$ for small $n$ in 1877 [@dobinski1877], and found the numbers $1, 2, 5, 15, 52$ times $e$. This is the formula of @exr:ptn-dobinski. C. S. Peirce found the triangle of @fig:ptn-bell-triangle in 1880, in his work on the algebra of logic. E. T. Bell studied the numbers $B_n$ and their exponential series in 1934 [@bell1934], and they carry his name since then. Much earlier, the Japanese parlour game genji-kō, played with five kinds of incense since about 1700, used the 52 partitions of a set of five as its patterns.

The diagrams of integer partitions go back to N. M. Ferrers, and J. J. Sylvester used them in the 1850s to prove identities by conjugation, as in @thm:conjugate-partition. P. A. MacMahon studied the partitions into a given number of parts in his Combinatory Analysis of 1915. G.-C. Rota named the table of Section 5 "the twelvefold way" in his lectures, and R. P. Stanley made it well known [@stanley2012].

## Where it goes

The Stirling numbers come back in D2 Combinatorics, with their exponential generating functions and the cycle index of a group of permutations. The cycle type of a permutation is the first step to the conjugacy classes of the symmetric group, which A3 Abstract Algebra studies. Two permutations are conjugate exactly when they have the same cycle type, as in @exr:ptn-lean. The formula of @exr:ptn-cycle-types counts the elements of each class. The integer partitions of $n$ also label the irreducible representations of this group. In P1 Probability the Bell numbers are the moments of a Poisson law, as in @exr:ptn-dobinski, and the number of cycles of a random permutation is a classic example. In the analysis of algorithms, the cycles of a permutation measure the work of sorting in place. Mathlib has `Nat.stirlingFirst`, `Nat.stirlingSecond`, `Nat.bell`, `Equiv.Perm.cycleType` and `Nat.Partition`, which the Lean exercise uses.

## Other books

[@graham1994, Section 6.1] treats both kinds of Stirling numbers with their recurrences, many identities and the conversion between powers and factorial powers. [@stanley2012, Sections 1.3 and 1.9] counts permutations by cycles and gives the twelvefold way with all twelve cells. [@knuth2011, Sections 7.2.1.4 and 7.2.1.5] generates all integer partitions and all set partitions by computer, with the history of both. [@andrews1976] is the standard text on integer partitions, with the conjugate and the partitions into $k$ parts. [@wilf2006] gives the generating functions of the Stirling and Bell numbers.
