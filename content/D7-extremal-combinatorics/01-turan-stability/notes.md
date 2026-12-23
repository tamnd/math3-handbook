---
title: Notes
---

## History

H. Rademacher proved @thm:tstb-rademacher in 1941 and did not publish it. P. Erdős gave a short proof and went on to graphs with a few more edges than $\frac{n^2}{4}$ [@erdos1962]. J. W. Moon and L. Moser published their inequality in 1962 [@moonmoser1962]. L. Lovász and M. Simonovits found the least number of complete subgraphs for graphs with a few edges above the number of Turán [@lovaszsimonovits1983].

The construction of @sec:tstb-majorization is due to Erdős. Erdős and Simonovits found the stability of extremal graphs around 1966, and Simonovits turned it into a method that finds exact extremal graphs [@simonovits1968]. Z. Füredi published the short proof of @sec:tstb-furedi in 2015 [@furedi2015]. B. Andrásfai, P. Erdős and V. T. Sós proved the theorem on the smallest degree in 1974 [@andrasfai1974]. The proof in @sec:tstb-minimum-degree follows S. Brandt [@brandt2003]. A. E. Brouwer found the largest number of edges of a graph with no $K_{r+1}$ that is not $r$-partite in a report on lotto numbers [@brouwer1981].

Erdős asked how far a triangle-free graph can be from a bipartite one and conjectured $\frac{n^2}{25}$. He proved the bounds of @sec:tstb-bipartite-distance with R. Faudree, J. Pach and J. Spencer in 1988 [@erdosfaudree1988]. J. Balogh, F. C. Clemen and B. Lidický proved $\frac{n^2}{23.5}$ in 2021 [@balogh2021]. The result of @exr:tstb-pentagon-map is due to R. Häggkvist [@haggkvist1982]. The bound of @exr:tstb-large-cut is due to C. S. Edwards [@edwards1973].

## Where it goes

Chapter 2 passes from complete graphs to all forbidden graphs. It shows supersaturation for every forbidden graph and hypergraph, and proves the theorem of Erdős, Stone and Simonovits. Chapter 5 deduces the stability theorem for all forbidden graphs from @thm:tstb-stability with the removal lemma. Chapter 10 has the method of flag algebras, with which the best bounds of @sec:tstb-bipartite-distance were found. Chapter 11 proves stability again with limits of graphs. Chapter 12 uses @lem:tstb-far to show that almost all triangle-free graphs are close to bipartite.

## Other books

[@bondy2008, Chapter 12] treats Turán's theorem among the results on stable sets and cliques, and [@zhao2023, Chapter 1] treats the problem of a forbidden subgraph from the start up to current research. The paper of Füredi [@furedi2015] is short and is a good first research paper to read.

Mathlib has the theorem of Turán with the case of equality, `SimpleGraph.isTuranMaximal_iff_nonempty_iso_turanGraph`, which needs $0 < r$, and the bound for the number of edges, `SimpleGraph.CliqueFree.card_edgeFinset_le` [@mathlib2026]. The Andrásfai-Erdős-Sós theorem is `SimpleGraph.colorable_of_cliqueFree_lt_minDegree`. Its proof uses the configuration of @sec:tstb-minimum-degree under the name `SimpleGraph.IsFiveWheelLike`. The theorems of Füredi and of Erdős and Simonovits on stability are not in Mathlib.
