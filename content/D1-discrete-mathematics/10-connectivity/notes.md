---
title: Notes
---

## History

Euler stated in 1736 that a connected multigraph with at most two vertices of odd degree has a trail through all edges, but he did not prove it [@euler1741]. Hierholzer gave the proof by splicing closed trails. He died in 1871, and his colleague Wiener wrote the paper in 1873 from what he remembered of a talk [@hierholzer1873].

Hamilton found the icosian calculus behind his game in 1856 and showed the Icosian game in 1857. Kirkman had asked in 1855 for such cycles on all polyhedra, a year before Hamilton's first work [@kirkman1856]. Dirac proved his degree condition in 1952 [@dirac1952], and Ore replaced it by a condition on pairs in 1960 [@ore1960]. Bondy and Chvátal found the closure in 1976 [@bondy1976], and many older conditions follow from it. Karp listed the Hamiltonian cycle problem among his first NP-complete problems in 1972.

Breadth-first search appears in the work of Moore on mazes, given as a talk in 1957 and printed in 1959 [@moore1959], and of Lee on the routing of wires in 1961 [@lee1961]. Tarry gave in 1895 a rule for walking through a maze that passes along each corridor once in each direction [@tarry1895], and depth-first search follows a special case of his rule. Hopcroft and Tarjan showed in the early 1970s how much depth-first search can find in linear time, among it the bridges of @sec:depth-first-search [@tarjan1972].

## Where it goes

Chapter 11 studies trees, the connected graphs with no cycle; the search trees of this chapter are examples. Chapter 12 uses paths that alternate between two kinds of edges to find matchings. Chapter 13 colours graphs, and a graph has a colouring with two colours exactly when it is bipartite. In A1 the powers of the adjacency matrix count walks, and P1 lets a walker move at random on a graph. Shortest paths in graphs with weights, as in Dijkstra's algorithm, belong to a later volume on algorithms, and so does the theory of NP-completeness.

## Other books

[@west2001, Sections 1.2 and 7.2] covers walks, connectivity, Eulerian circuits and Hamiltonian cycles, with many exercises. [@bondy2008, Chapters 3, 6 and 18] treats the same subjects in depth, including the closure. [@diestel2017, Chapters 1 and 10] is short and dense. [@lovasz2003, Chapter 7] is a gentler start.
