---
title: Notes
---

## History

L. Lovász and B. Szegedy introduced graphons as limits of graphs whose densities converge, and showed that each graphon is such a limit [@lovaszszegedy2006]. The compactness of the space, with its links to regularity lemmas, is the subject of their next paper [@lovaszszegedy2007]. C. Borgs, J. Chayes, L. Lovász, V. Sós and K. Vesztergombi developed the cut distance and proved that convergence of densities and convergence in this distance agree, with explicit bounds [@borgs2008]. The cut norm itself comes from the work of A. Frieze and R. Kannan on matrices [@friezekannan1999]. Quasirandom graphs were the first case of the theory: their limits are the constants [@chunggrahamwilson1989].

A. Sidorenko studied his inequality for bipartite graphs in the language of integrals [@sidorenko1993]. Later results are in @sec:glim-status. The first proof of @thm:glim-cfs was a different argument, with random choices in a finite graph [@conlonfoxsudakov2010]. The proof with logarithms is one of several that use entropy or Jensen's inequality.

## Where it goes

The volume P5 Random Structures studies random graphs, and P8 Concentration and High Dimensions studies exchangeable arrays. Chapter 10 of this volume treats densities as the values of a positive homomorphism on an algebra, and lets a computer find the inequalities between them. Graphs with few edges, for example with $n^{3/2}$ edges, all have the limit 0 here. They need other limits.

## Other books

Lovász wrote the standard book on the subject [@lovasz2012]. Its Chapters 7 to 11 contain graphons, the cut distance, sampling and convergence, with more general statements and explicit constants. Zhao gives a short introduction and more on Sidorenko's conjecture [@zhao2023, Chapters 4 and 5]. The survey on removal lemmas by Conlon and Fox compares the proofs of the removal lemma [@conlonfox2013].

Mathlib has the convergence of martingales that @sec:glim-compactness needs: `MeasureTheory.Submartingale.ae_tendsto_limitProcess` gives the limit almost everywhere for a submartingale that is bounded in $L^1$ [@mathlib2026]. Graphons, the cut norm and the compactness theorem are not in Mathlib, as far as we could find.
