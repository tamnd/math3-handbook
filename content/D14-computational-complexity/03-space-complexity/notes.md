---
title: Notes
---

## History

R. E. Stearns, J. Hartmanis and P. M. Lewis defined classes of memory in 1965 and proved a hierarchy theorem for them [@stearnshartmanislewis1965]. S.-Y. Kuroda studied nondeterministic machines whose memory is as long as the input [@kuroda1964]. He asked if they are stronger than deterministic ones, and if their sets are closed under complement. The second question was open for more than twenty years. N. Immerman [@immerman1988] and R. Szelepcsényi [@szelepcsenyi1988], then a student in Bratislava, answered it in 1987 with the same method. The first question is the question if $\mathrm{SPACE}(n) = \mathrm{NSPACE}(n)$, and on 24 December 2026 it was open.

A. R. Meyer and L. J. Stockmeyer showed in 1972 that expressions with squares need exponential space [@meyerstockmeyer1972]. In 1973 they proved that TQBF is complete for polynomial space [@stockmeyermeyer1973]. T. J. Schaefer used games to find more PSPACE-complete problems [@schaefer1978], and geography is one of them.

The idea of a memory that is full but still useful was made precise in 2014 by H. Buhrman and others [@buhrman2014]. It has roots in the programs with three registers of M. Ben-Or and R. Cleve [@benorcleve1992]. J. Cook and I. Mertz used it for trees in 2024 [@cookmertz2024], and R. Williams used their theorem one year later [@williams2025].

## Where it goes

Chapter 4 studies games with a fixed number of moves. Chapter 5 walks through undirected graphs in logarithmic space, and it uses @lem:spcx-primes. Chapter 9 asks which proofs still hold with an oracle. Chapter 10 gives a proof of a new kind for the truth of a quantified formula: a conversation with a verifier who has polynomial time.

## Other books

[@arora2009, Chapter 4] and [@sipser2013, Chapter 8] treat @sec:spcx-classes to @sec:spcx-games. For @sec:spcx-tree and @sec:spcx-williams, read the short paper [@goldreich2025] and then [@williams2025].
