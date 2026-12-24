---
title: Notes
---

## History

A. W. Goodman counted the triangles with one color in 1959 [@goodman1959]. The relation between the numbers of edges and of triangles was studied for decades, with the polygon of Bollobás as one step [@bollobas1976].

Razborov introduced flag algebras in 2007 [@razborov2007]. In 2008 he used them to find the least density of triangles [@razborov2008], and in 2010 he turned to 3-graphs and semidefinite programs [@razborov2010]. Nikiforov and Reiher settled the larger cliques with other methods [@nikiforov2011; @reiher2016]. The computer search then became a standard tool. Baber and Talbot used it to ask which densities a hypergraph can jump over [@babertalbot2011]. Falgas-Ravry and Vaughan published a program that anyone can use [@falgasravry2013].

The theorem on pentagons has two independent proofs, by A. Grzesik [@grzesik2012] and by H. Hatami, J. Hladký, D. Král, S. Norine and Razborov [@hatami2013]. The Turán density of long tight cycles was found in 2024 [@kamcev2024].

## Where it goes

Chapter 11 of this volume describes limits of dense graphs as functions of two variables. There a positive homomorphism on $\mathcal{A}^\emptyset$ becomes a concrete object, and random samples from it are again graphs. C4 explains why semidefinite programs can be solved, and how a dual problem shows that a bound is the best one for its $m$.

## Other books

L. Lovász treats flag algebras next to graph limits in Chapter 16 of [@lovasz2012]. The survey of P. Keevash [@keevash2011] shows the method among the other methods for Turán problems on hypergraphs. The first paper [@razborov2007] is more general than this chapter. It works with structures of any kind, not only with graphs.

Mathlib has Mantel's theorem as the case $r = 2$ of `SimpleGraph.CliqueFree.card_edgeFinset_le`, the theorem of Turán [@mathlib2026]. We did not find flag algebras in Mathlib in December 2026. A useful first step would be @lem:flga-chain for finite graphs.
