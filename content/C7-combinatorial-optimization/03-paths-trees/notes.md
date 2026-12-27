---
title: Notes
---

## History

The net of strings is from a letter of George Minty of 1957 [@minty1957]. He proposes to build the travel network from strings, with knots for the cities, to take the knot Los Angeles in one hand and the knot Boston in the other, and to pull them apart. Schrijver tells this in his history of the subject [@schrijver2005], together with the work on shortest paths by Ford, Bellman, Dijkstra and others in the same years. The paper of Dijkstra of 1959 [@dijkstra1959] has only three pages, and it treats the shortest path and the cheapest network together.

Hart, Nilsson and Raphael published the search with a guess in 1968 [@hart1968]. They called the algorithm A\*. The formula for the smallest mean of a cycle is due to Karp [@karp1978].

Kruskal proved his algorithm in 1956 [@kruskal1956]. The inequalities of the spanning tree polytope are a special case of a theorem of Edmonds on matroids. The dual solution of @sec:spst-tree-polytope is his argument from the paper on matroids and the greedy algorithm [@edmonds1971].

The algorithm for cheapest arborescences was found three times. Chu and Liu published it in 1965 [@chuliu1965], Edmonds in 1967 [@edmonds1967a] and Bock in 1971 [@bock1971]. Fulkerson proved the theorem on the packing of cuts with a root in 1974 [@fulkerson1974]. Edmonds proved the theorem on disjoint arborescences in 1973 [@edmonds1973], and the short proof of @sec:spst-disjoint is due to Lovász [@lovasz1976]. Frank studied when branchings cover all arcs of a digraph [@frank1979], as in @exr:spst-frank.

## Where it goes

Potentials are the prices of Chapter 4, where the flow of smallest cost has them as a certificate. There one also cancels cycles with the smallest mean. In Chapter 5 numbers on the vertices, and on odd sets of vertices, prove that a matching is the best one. Chapter 8 replaces the forests by the independent sets of a matroid, and @thm:spst-tree-polytope becomes a special case. The growth of components from @sec:spst-cut-relaxation returns in Chapter 10, for networks that connect given pairs. In Chapter 12 the tour gets a bound from the spanning tree polytope.

## Other books

[@schrijver2003, Chapters 6 to 8] treats shortest paths with cuts and potentials, and its Chapters 50 to 53 treat spanning trees and arborescences with their polyhedra. [@kortevygen2018, Chapter 6] has spanning trees, arborescences and their packing, and [@kortevygen2018, Chapter 7] has shortest paths and the smallest mean.

Mathlib has walks as `SimpleGraph.Walk` and trees as `SimpleGraph.IsTree` [@mathlib2026]. We did not find the theorems of this chapter there.
