---
title: Notes
---

## History

S. A. Cook [@cook1971] and L. A. Levin [@levin1973] found the first NP-complete problems independently. Levin's paper also contains the universal search. Cook's short formulas for nondeterministic machines are from 1988 [@cook1988]. The proof in this chapter follows [@arora2009], with care for the number of satisfying assignments.

R. V. Book compared tally sets with exponential time in 1974 [@book1974]. R. E. Ladner proved his theorem in 1975 [@ladner1975]. Our proof with the function $H$ is a later one. U. Schöning's theorem of 1982 [@schoening1982] covers many such constructions.

L. Berman and J. Hartmanis stated the isomorphism conjecture in 1977 [@bermanhartmanis1977]. They also asked if a sparse set can be NP-complete. S. R. Mahaney gave the answer in 1982 [@mahaney1982]. M. Ogiwara and O. Watanabe found the proof with left sets [@ogiwarawatanabe1991], and it also works for some reductions that ask several questions.

V. R. Pratt showed in 1975 that primes have short certificates [@pratt1975]. N. Megiddo and C. H. Papadimitriou introduced $\mathrm{TFNP}$ [@megiddopapadimitriou1991], and Papadimitriou introduced $\mathrm{PPAD}$ [@papadimitriou1994a]. The theorem on equilibria is due to C. Daskalakis, P. W. Goldberg and C. H. Papadimitriou [@daskalakis2009], and for two players to X. Chen, X. Deng and S.-H. Teng [@chendengteng2009].

## Where it goes

The short formula gives a lower bound for satisfiability in Chapter 4, circuits in Chapter 6 and the count of accepting paths in Chapter 7. Mahaney's theorem returns in Chapter 6 with circuits.

## Other books

[@arora2009, Chapters 2 and 3] has the Cook-Levin theorem with the length $O(T \log T)$ and Ladner's theorem. [@goldreich2008, Chapters 2 and 4] treats search problems, universal search and sets between $\mathrm{P}$ and the NP-complete sets. [@sipser2013, Chapter 7] introduces the NP-complete problems with many examples.
