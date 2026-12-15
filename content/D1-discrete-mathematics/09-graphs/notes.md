---
title: Notes
---

## History

Graph theory starts with Euler's paper on the bridges of Königsberg, which he presented in 1736 and which appeared in 1741 [@euler1741]. Euler did not draw a graph. He named the land areas by letters and wrote each walk as a word. [@biggs1986] reprints the paper in English with many other early texts, and it is the best place to read the history of the first two hundred years.

The word "graph" comes from chemistry. In 1878 Sylvester compared the formulas of chemists, which draw atoms as letters and bonds as lines, with the invariants of algebra, and he called such a drawing a graph [@sylvester1878]. The Petersen graph appears in a paper of Kempe of 1886. Petersen used it in 1898 as an example of a cubic graph with no partition of its edges into three perfect matchings, which Chapter 12 explains. The first book on graphs was written by Kőnig in 1936.

The test of @thm:graph-havel-hakimi was found twice: by Havel in 1955 [@havel1955] and by Hakimi in 1962 [@hakimi1962]. Erdős and Gallai gave the inequalities of @exr:graph-erdos-gallai in 1960. Many short proofs of their theorem are known, and one of them uses the step of Havel and Hakimi, as the hint to the exercise does.

Graph isomorphism is one of the few natural problems in the class NP that are not known to be in P and not known to be NP-complete. Babai's algorithm of 2016 [@babai2016] runs in quasipolynomial time.

## Where it goes

Chapter 10 studies walks, paths and connected graphs, and proves Euler's theorem for the bridges. Chapter 11 studies trees, the graphs that are connected with the fewest edges, and uses the graph type of @alg:graph-type to find cheap networks. Chapter 12 studies matchings in bipartite graphs, the job problem of @sec:graphs-as-models. Chapter 13 colours the vertices of a graph, as in the exam problem, and draws graphs in the plane. Chapter 14 proves that every graph on 6 vertices has a triangle in it or in its complement, and much more. A1 uses the adjacency matrix to count walks, and P1 lets a walker move at random on a graph. D3 Graph Theory takes all these subjects further.

## Other books

[@west2001, Chapter 1] covers the material of this chapter with more exercises, many of them harder. [@bondy2008, Chapter 1] and [@diestel2017, Chapter 1] are graduate texts; Diestel's first chapter is short and dense. [@lovasz2003, Chapter 7] is a gentler start with puzzles. [@levin2019, Chapter 4] is free online and treats graphs within discrete mathematics, as this volume does.
