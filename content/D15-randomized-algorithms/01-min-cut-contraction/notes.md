---
title: Notes
---

## History

D. R. Karger presented the contraction algorithm at the ACM-SIAM Symposium on Discrete Algorithms in January 1993 [@karger1993]. The same paper bounds the number of minimum cuts and of near-minimum cuts with the events of the algorithm, and it gives a parallel version. In May 1993, Karger and C. Stein presented the recursive algorithm of Section 1.6 at the ACM Symposium on Theory of Computing. Their journal paper of 1996 combines the two conference papers [@kargerstein1996]. It reports that Lomonosov developed some of the same ideas independently, for questions of the reliability of networks.

Before contraction, the minimum cut of a graph was found with flows, as in Section 1.2, or with the method of Nagamochi and Ibaraki of 1992 [@nagamochiibaraki1992]. That method finds edges that can be contracted without a change of the minimum cut. M. Stoer and F. Wagner gave a simple deterministic algorithm of the same kind in 1997 [@stoerwagner1997]. It works in phases, and each phase orders the vertices by a search and uses no flow. Karger's algorithm of 2000 with tree packings [@karger2000] is the result of Section 1.8.

## Where it goes

Chapter 2 throws balls into bins and proves the Chernoff bounds that @exr:mcut-sampling needs. It also proves the median trick, the form of amplification for two-sided error. Later chapters of this volume use the two kinds of algorithm of Section 1.2 throughout. The volume C7 on combinatorial optimization treats the global minimum cut and the theorem of Karger in its Section 4.8, from the side of optimization.

## Other books

[@motwaniraghavan1995, Chapter 1] and [@mitzenmacherupfal2017, Chapter 1] prove @thm:mcut-karger early, as an example of the analysis of a randomized algorithm. The paper [@kargerstein1996] gives full proofs of the bound on near-minimum cuts and of the analysis of the recursion. [@karger1999] starts from the count of near-minimum cuts and samples the edges, as in @exr:mcut-sampling.

Mathlib has simple graphs, `SimpleGraph`, and multigraphs with edges of a given type, `Graph`, where loops are allowed. It has $k$-edge-connected simple graphs, `SimpleGraph.IsEdgeConnected`, with the degree bound `SimpleGraph.IsEdgeConnected.le_degree`, which is the second fact of Section 1.4. Random steps can be written with `PMF` and `PMF.bind`, and $1 + x \le e^x$ is `Real.add_one_le_exp` [@mathlib2026]. At the commit that this book uses, the graph folders of Mathlib have no contraction of an edge. @exr:mcut-lean-product proves the product of @thm:mcut-karger with `Finset.prod_Icc_succ_top`.
