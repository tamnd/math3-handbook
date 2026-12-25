---
title: Notes
---

## History

P. Erdős, D. Kleitman and B. Rothschild counted the triangle-free graphs in 1976. D. Kleitman and K. Winston published their bound for graphs without a 4-cycle in 1982 [@kleitmanwinston1982]. P. Erdős, P. Frankl and V. Rödl proved @thm:hcon-count with the regularity lemma in 1986 [@erdosfranklrodl1986].

An early theorem on triangles in sparse random graphs is also from 1986. P. Frankl and V. Rödl used it to find graphs without $K_4$ in which each triangle-free subgraph has at most a little more than one half of the edges [@franklrodl1986]. P. Haxell, Y. Kohayakawa and T. Łuczak treated even cycles in random graphs in 1995 [@haxell1995]. Y. Kohayakawa, T. Łuczak and V. Rödl treated $K_4$ in 1997 [@kohayakawa1997]. D. Osthus, H. Prömel and A. Taraz found the density from which on almost all triangle-free graphs with a given number of edges are bipartite [@osthus2003]. The general theorem is due to D. Conlon and W. T. Gowers [@conlongowers2016] and to M. Schacht [@schacht2016]. Both papers appeared in 2016, several years after the first versions.

The container method for hypergraphs is due to J. Balogh, R. Morris and W. Samotij [@baloghmorris2015] and, independently, to D. Saxton and A. Thomason [@saxtonthomason2015]. Both papers appeared in 2015. W. Samotij wrote a survey of the method for graphs, from which one sees how much the graph case can do [@samotij2015]. Our proof of the container lemma follows the survey of 2018 [@baloghmorris2018] and the complete proof in [@morrissamotij2024], with our own constants.

P. Cameron and P. Erdős asked for the number of sum-free subsets of $[n]$. B. Green answered the question in 2004 [@green2004], and A. Sapozhenko found another proof at about the same time.

## Where it goes

D8 Additive Combinatorics continues with sets of whole numbers without solutions of an equation. D18 treats random graphs, where the density $n^{-1/m_2(H)}$ occurs again. The containers of this chapter are for forbidden patterns with a fixed number of elements. If the size of the patterns grows with $n$, one needs the later forms in @sec:hcon-computing.

## Other books

The lecture notes of Zhao on the probabilistic method have a chapter on containers [@zhao2024]. It treats the counting of triangle-free graphs and Mantel's theorem in a random graph. The survey of Balogh, Morris and Samotij is short and has many applications [@baloghmorris2018].

Mathlib has independent sets of graphs as `SimpleGraph.IsIndepSet` [@mathlib2026]. As far as we could find, it does not have the container lemma or the theorem on containers for $H$-free graphs.
