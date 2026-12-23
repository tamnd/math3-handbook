---
title: Notes
---

## History

P. Turán proved his theorem in 1941, and in the same paper he asked for the largest hypergraphs without a complete part [@turan1941]. P. Erdős and A. H. Stone proved their theorem in 1946 [@erdosstone1946], with parts whose size grows slowly with $n$. Twenty years later Erdős and M. Simonovits noticed that the theorem gives the density of every graph [@erdossimonovits1966]. They found the exact extremal graphs for the octahedron in 1971 [@erdossimonovits1971].

B. Bollobás and Erdős showed in 1973 that the parts can have size of order $\log n$ [@bollobaserdos1973]. V. Chvátal and E. Szemerédi found how the size depends on the extra density $\varepsilon$ [@chvatalszemeredi1981]. V. Nikiforov proved in 2008 that many cliques are enough [@nikiforov2008], and @lem:esst-covered uses his idea in a simple form.

Erdős proved the theorem on complete $k$-partite hypergraphs in 1964 [@erdos1964a]. The systematic study of supersaturation started with the paper of Erdős and Simonovits of 1983 [@erdossimonovits1983]. D. de Caen gave his bound for complete hypergraphs in 1983 [@decaen1983]. P. Frankl and V. Rödl showed in 1984 that hypergraphs do not jump everywhere [@franklrodl1984], which answered a question of Erdős. R. Baber and J. Talbot found jumps above $\frac{2}{9}$ in 2011 [@babertalbot2011]. A. V. Kostochka found many hypergraphs that are as good as Turán's construction [@kostochka1982].

## Where it goes

Chapter 3 studies $\operatorname{ex}(n, H)$ for bipartite graphs, where the Turán density is 0 and says nothing about the order. Chapter 5 gives a second proof of the theorem of Erdős and Stone from the regularity lemma, and it shows the removal lemma. Chapter 10 introduces flag algebras, which turn the averages of @sec:esst-density into a method for a computer. The bounds for $K_4^{(3)}$ below $0.57$ come from this method.

## Other books

The survey of P. Keevash [@keevash2011] is the standard source for Turán problems on hypergraphs, and @sec:esst-density, @sec:esst-blowup and @sec:esst-tetrahedron treat a small part of it. Y. Zhao [@zhao2023, Chapter 1] proves the theorem of Erdős and Stone by the same way, with supersaturation and the bound for $k$-partite hypergraphs. R. Diestel [@diestel2017, Chapter 7] uses the regularity lemma.

Mathlib has the Turán density of a graph and the proof that the limit exists, in the files `TuranDensity.lean` and `ErdosStoneSimonovits.lean` of `Mathlib/Combinatorics/SimpleGraph/Extremal` [@mathlib2026]. The version that we used has the theorem of Erdős and Stone with a bound for the smallest degree. @exr:esst-lean-density shows what is missing for the form with edges. The results of this chapter on hypergraphs are not in this version.
