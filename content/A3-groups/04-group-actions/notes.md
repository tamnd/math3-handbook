---
title: Notes
---

## History

In the paper of 1854 that first defined an abstract group [@cayley1854], Cayley observed that the rows of the table of a group are permutations of its elements, and that different elements give different permutations. He did not state in so many words that this matching keeps products, and Burnside's book attributes the theorem to Jordan [@burnside1897]. The name Cayley's theorem is now standard.

Cauchy proved in 1845 that a group of permutations whose order is divisible by a prime $p$ has an element of order $p$. The short proof of @sec:act-cauchy, with tuples and a turn, appeared in a note of one page by McKay in 1959 [@mckay1959].

The count of orbits as the average number of fixed points was known to Cauchy in 1845. Frobenius used it in 1887 [@frobenius1887], and Burnside proved it in his book of 1897 [@burnside1897], with a reference to Frobenius. So the name Burnside's lemma is a misnomer, and some authors call it the Cauchy-Frobenius lemma or the lemma that is not Burnside's. Pólya made the count into a general method for counting colourings and chemical compounds in 1937 [@polya1937]; @exr:act-polya follows the start of his paper. Gustafson's note of 1973 [@gustafson1973] proved the bound $5/8$ of @exr:act-commuting-probability.

## Where it goes

Chapter 5 is this chapter applied. The Sylow theorems come from groups acting on their subsets and on their subgroups by conjugation. Every count in their proofs is a fixed-point count modulo $p$, as in @prop:act-fixed-points-mod-p. Chapter 6 finds the conjugacy classes of $S_n$ and $A_n$, proves that $A_n$ is simple for $n \geq 5$, and uses the orbit algorithm with its Schreier vector as the first step of the Schreier-Sims algorithm. Chapter 7 uses actions by automorphisms to build semidirect products. Chapter 12 uses the class equation and the action on cosets to list the groups of small order. The volume on classical geometry studies the actions of the symmetry groups of the plane and of space, and the volume on combinatorics carries Pólya's method further.

## Other books

[@dummitfoote2004, Chapter 4] treats actions, Cayley's theorem, the class equation and the Sylow theorems in one chapter. [@rotman1995, Chapter 3] treats actions as $G$-sets and counts orbits with Burnside's lemma.
