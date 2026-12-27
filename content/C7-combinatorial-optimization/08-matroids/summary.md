---
title: Summary
---

- The rank function of a matroid gives the largest size of an independent subset (@def:mati-rank). Three axioms describe such functions, and the third one is submodularity (@thm:mati-rank-axioms).
- An independent set plus one element contains at most one circuit. Its elements are the ones that we can exchange (@lem:mati-unique-circuit).
- The complements of the bases are the bases of the dual matroid (@thm:mati-dual). For a connected plane graph this is the matroid of the dual graph (@prop:mati-planar-dual).
- The inequalities $x \ge 0$ and $x(S) \le r(S)$ describe the matroid polytope, and the greedy algorithm gives an integer dual solution (@thm:mati-polytope).
- For two matroids, the largest size of a common independent set is the minimum of $r_1(S) + r_2(E \setminus S)$ (@thm:mati-intersection). This decides if a tree with different colors exists (@cor:mati-rainbow).
- A shortest path in the exchange graph makes a common independent set larger. When no path exists, the last search gives the set $S$ (@alg:mati-intersection, @thm:mati-algorithm).
- The unions of independent sets of several matroids form a matroid (@thm:mati-union). This tells us how many disjoint spanning trees a graph has (@thm:mati-tree-packing) and how many forests cover it (@thm:mati-arboricity).
- The inequalities of two matroids together describe their common independent sets (@thm:mati-intersection-polytope). For three matroids this is false (@ex:mati-three-polytopes).
- A common base is a heaviest one exactly if the weights can be split so that it is a heaviest base in each matroid (@thm:mati-weight-splitting).
- For three matroids the problem is NP-complete (@prop:mati-three).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $r(S)$ | the rank of a set $S$ in a matroid; $r_1$, $r_2$ for two matroids | @sec:mati-rank |
| $S + e$, $S - e$ | the set $S$ with the element $e$ added or taken out | @sec:mati-rank |
| $c(S)$ | the number of components of the graph $(V, S)$ | @sec:mati-rank |
| $M^*$ | the dual matroid of $M$ | @sec:mati-dual |
| $r^*(S)$ | the rank of a set $S$ in the dual matroid | @sec:mati-dual |
| $M \setminus S$ | the deletion of the elements of $S$ in the matroid $M$ | @sec:mati-dual |
| $M / S$ | the contraction of the elements of $S$ in the matroid $M$ | @sec:mati-dual |
| $x(S)$ | the sum of the $x_e$ with $e \in S$ | @sec:mati-polytope |
| $M_1 \vee M_2$ | the union of two matroids | @sec:mati-union |
| $E[U]$ | the set of the edges with both ends in $U$ | @sec:mati-union |
