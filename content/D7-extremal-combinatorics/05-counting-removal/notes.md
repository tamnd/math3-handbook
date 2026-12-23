---
title: Notes
---

## History

I. Z. Ruzsa and E. Szemerédi proved the theorem on six points and three triples in a paper of 1978 [@ruzsaszemeredi1978]. The question came from W. G. Brown, P. Erdős and V. T. Sós, who asked for the function $f(n; v, e)$ in general. The removal lemma for triangles is contained in this work, and it was stated in its own right later. In 1986 P. Erdős, P. Frankl and V. Rödl proved that a graph on $n$ vertices without $H$ loses all copies of $K_r$, with $r = \chi(H)$, after the deletion of $o(n^2)$ edges [@erdosfranklrodl1986]. The survey of D. Conlon and J. Fox dates the first statement for each graph $H$ to 1994 [@conlonfox2013]. Z. Füredi used the theorem to find the largest minimal graphs of diameter 2 [@furedi1992].

K. F. Roth proved his theorem on three terms in progression in 1953 [@roth1953]. M. Ajtai and Szemerédi found the corners theorem in 1974, with a proof that uses Szemerédi's theorem. J. Solymosi gave the short proof of @sec:rmvl-corners [@solymosi2003]. F. A. Behrend's large sets without progressions are from 1946 [@behrend1946].

M. Simonovits proved the theorem on critical edges, with the method of the smallest degree that we use, in his work on extremal graphs from 1968 on [@simonovits1968; @simonovits1974].

## Where it goes

Chapter 11 studies sequences of dense graphs and their limits. There a counting lemma says that graphs near each other have nearly the same densities of small subgraphs. D8 Additive Combinatorics continues with progressions: it has the proof of Roth's theorem with Fourier analysis, Behrend's sets and longer progressions.

## Other books

The book of Y. Zhao [@zhao2023, Chapter 2] treats the regularity lemma with its applications in the same order: triangles, corners, graph removal, property testing. R. Diestel [@diestel2017, Chapter 7] proves the theorem of Erdős and Stone from the regularity lemma. The survey of D. Conlon and J. Fox [@conlonfox2013] is the best place to read about bounds and about the many forms of the removal lemma.

Mathlib has the counting lemma and the removal lemma for triangles, as `SimpleGraph.triangle_counting` and `SimpleGraph.triangle_removal` [@mathlib2026]. It also has the corners theorem for finite abelian groups and for the grid, with the names `corners_theorem` and `corners_theorem_nat`, and it deduces Roth's theorem `roth_3ap_theorem_nat` as we do. The lower bound of @prop:rmvl-lower corresponds to the theorem `rothNumberNat_le_ruzsaSzemerediNumberNat`. The version that we used does not have the removal lemma for general graphs or the theorem on critical edges.
