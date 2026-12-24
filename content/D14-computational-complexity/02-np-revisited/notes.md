---
title: Notes
---

## History

S. A. Cook [@cook1971] and L. A. Levin [@levin1973] found the first NP-complete problems independently. Levin's paper of two pages also contains the universal search. Cook wrote formulas of length $O(T \log T)$ for deterministic machines in 1988, and for nondeterministic machines in the same paper [@cook1988]. He built on earlier circuits for oblivious machines. The proof in this chapter follows [@arora2009], with care for the number of satisfying assignments.

R. V. Book compared tally sets with exponential time in 1974 [@book1974]. R. E. Ladner proved his theorem in 1975 and showed much more about the order of the sets under reductions [@ladner1975]. Our proof with the function $H$ is a later one. U. Schöning's theorem of 1982 [@schoening1982] covers many constructions of this kind.

L. Berman and J. Hartmanis stated the isomorphism conjecture in 1977 [@bermanhartmanis1977]. They also asked if a sparse set can be NP-complete. S. R. Mahaney gave the answer in 1982 [@mahaney1982]. M. Ogiwara and O. Watanabe found the proof with left sets [@ogiwarawatanabe1991], and it also works for some reductions that ask several questions.

V. R. Pratt showed in 1975 that primes have short certificates [@pratt1975]. N. Megiddo and C. H. Papadimitriou introduced $\mathrm{TFNP}$ [@megiddopapadimitriou1991], and Papadimitriou introduced $\mathrm{PPAD}$ [@papadimitriou1994a]. The theorem on equilibria is due to C. Daskalakis, P. W. Goldberg and C. H. Papadimitriou [@daskalakis2009], and for two players to X. Chen, X. Deng and S.-H. Teng [@chendengteng2009]. The algorithm for graph isomorphism is due to L. Babai [@babai2016].

## Where it goes

The short formula is used three times. Chapter 4 needs its length for a lower bound for satisfiability. Chapter 6 turns the snapshots into circuits. Chapter 7 needs that satisfying assignments and accepting paths correspond one to one, because it counts them. The theorem of Mahaney returns in Chapter 6 in a stronger form, where the sparse set can be asked several questions. Chapter 9 looks at proofs that relativize. Chapter 10 shows what would follow if graph isomorphism were NP-complete.

## Other books

[@arora2009, Chapters 2 and 3] has the Cook-Levin theorem with the length $O(T \log T)$ and Ladner's theorem. [@goldreich2008, Chapters 2 and 4] treats search problems, universal search and sets between $\mathrm{P}$ and the NP-complete sets. [@sipser2013, Chapter 7] introduces the NP-complete problems with many examples.
