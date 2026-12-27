---
title: Notes
---

## History

T. Baker, J. Gill and R. Solovay published the two oracles for $\mathrm{P}$ and $\mathrm{NP}$ in 1975 [@baker1975]. J. Hartmanis and J. E. Hopcroft showed in 1976 that some relativized versions of $\mathrm{P} = \mathrm{NP}$ cannot be answered in formalized set theory [@hartmanis1976].

C. H. Bennett and Gill studied the random oracle in 1981 [@bennettgill1981]. They proved for a random $A$ that each of the classes for logarithmic space, $\mathrm{P}^A$, $\mathrm{NP}^A$, $\mathrm{PP}^A$ and $\mathrm{PSPACE}^A$ is properly contained in the next, with probability $1$. They also conjectured that a statement on such classes is true without an oracle if it is true with probability $1$ for a random oracle. @pit:barr-random-oracle shows why the kind of statement must be restricted.

H. Buhrman, L. Fortnow and T. Thierauf proved in 1998 that a class above $\mathrm{NEXP}$ with random bits is not in $\mathrm{P/poly}$ [@buhrmanfortnowthierauf1998]. With a certain oracle this is false, so the proof does not relativize. Aaronson and Wigderson show that the theorem algebrizes [@aaronsonwigderson2009]. They introduced the term "algebrization" and most of @sec:barr-algebrization. Their paper also explains why the set $L_A$ of our proof of Part 1 of @thm:barr-algebrization is easy with a multilinear extension, with an observation of A. Juma, V. Kabanets, C. Rackoff and A. Shpilka.

## Where it goes

Chapter 10 proves a theorem that does not hold with every oracle and that algebrizes. The volume on circuits and proofs (D24) proves lower bounds for weak circuits, and it uses @sec:barr-natural to @sec:barr-ways-around.

## Other books

[@arora2009, Chapter 3] is about diagonalization and oracles. [@arora2009, Chapter 23] treats natural proofs.
