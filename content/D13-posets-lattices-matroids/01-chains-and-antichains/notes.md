---
title: Notes
---

## History

R. P. Dilworth published his theorem in 1950 [@dilworth1950]. D. R. Fulkerson linked it with matchings in bipartite graphs in 1956 [@fulkerson1956], and this link is the base of @sec:dlw-matchings. In 1960 T. Gallai and A. N. Milgram proved their theorem on path covers of directed graphs, and Dilworth's theorem is its case for posets [@diestel2025, Section 2.5].

In 1960 Dilworth published a paper with the title "Some combinatorial problems on partially ordered sets" [@dilworth1960]. A paper of R. Freese from 1974 has "Dilworth's lattice of maximal antichains" in its title [@freese1974]. The dual theorem, on antichain covers, came much later than Dilworth's theorem, although its proof is shorter. L. Mirsky published it in 1971 [@mirsky1971].

C. Greene and D. J. Kleitman published "The structure of Sperner $k$-families" in 1976 [@greenekleitman1976b]. M. Saks published "A short proof of the existence of $k$-saturated partitions of partially ordered sets" in 1979 [@saks1979]. With the first half of @prop:dlw-perfect, the perfect graph theorem of L. Lovász, from 1972, gives the second half [@lovasz1972b]. The induction of @sec:dlw-dilworth is due to F. Galvin, who published it in 1994 [@galvin1994]. Sperner's theorem is older than all of these; it appeared in 1928 [@sperner1928].

## Where it goes

Chapter 2 studies the linear extensions of a poset, the ways to put all its elements in one line, and proves the $1/3$-$2/3$ conjecture for posets of width $2$. Chapter 3 uses Dilworth's theorem to bound the dimension of a poset by its width. Chapter 4 defines distributive lattices, and Chapter 5 returns to the lattice $\mathfrak{A}(P)$ of @sec:dlw-maximum as one of three distributive lattices from earlier chapters. Chapter 5 also proves Dilworth's result that the down-sets of a poset of width $w$ form a lattice of dimension $w$.

Outside this volume, the volume on extremal combinatorics (D7) proves Sperner's theorem with chains of subsets. The volume on combinatorial optimization (C7) proves Dilworth's theorem again with totally unimodular matrices. The volume on olympiad combinatorics (D11) uses antichains in problems.

## Other books

[@stanley2012, Chapter 3] treats posets and lattices, with the distributive lattices of down-sets. [@diestel2025, Section 2.5] proves the theorem of Gallai and Milgram and derives Dilworth's theorem from it, as @exr:dlw-gallai-milgram does. The book of W. T. Trotter on the dimension of posets and the book of B. A. Davey and H. A. Priestley on lattices and order give other introductions.

Mathlib has the predicates `IsChain` and `IsAntichain` [@mathlib2026], and @exr:dlw-lean-easy uses them. It has Sperner's bound as `IsAntichain.sperner`, but no theorem of Dilworth or of Mirsky.
