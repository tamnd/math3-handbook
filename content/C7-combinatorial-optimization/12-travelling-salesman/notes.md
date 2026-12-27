---
title: Notes
---

## History

Around 1930 in Vienna, Karl Menger spoke about the problem of a messenger who must visit given points, and Merrill Flood made it known in the United States in the 1940s [@schrijver2005]. In 1954 Dantzig, Fulkerson and Johnson solved it for 49 cities with a linear program, and they added only the inequalities that they needed [@dantzigfulkersonjohnson1954]. This paper is the start of the method of cutting planes. The bound with one-trees is from Held and Karp [@heldkarp1970; @heldkarp1971], and Held, Wolfe and Crowder tested rules for the steps [@heldwolfecrowder1974].

Christofides wrote his report in 1976. It was printed again in a journal in 2022 [@christofides1976]. Van Bevern and Slugina looked at the history: Christofides presented the algorithm in 1976, and Serdyukov published it independently in the Soviet Union in 1978 [@vanbevernslugina2020; @serdyukov1978]. For this reason the algorithm has both names. The analysis of simple rules is from Rosenkrantz, Stearns and Lewis [@rosenkrantzstearnslewis1977].

Wolsey compared the algorithm with the subtour relaxation in 1980 [@wolsey1980]. Shmoys and Williamson gave another proof with the bound of Held and Karp in 1990 [@shmoyswilliamson1990]. The proof in Section 12.5 follows the form that is usual now, with the two polyhedra [@williamsonshmoys2011, Chapter 11]. The step below $\frac32$ is from Karlin, Klein and Oveis Gharan [@karlinkleinoveisgharan2021].

## Where it goes

The volume C33 studies integer programs, and branch and cut is one of its main methods. D14 has the theory of the limits of approximation, and D15 studies algorithms that use chance, as the ones of Section 12.9. The question about the integrality gap is still open. Cook, Hougardy and Petrich claim its exact values for up to 16 towns in a preprint of 2026 [@cookhougardypetrich2026]. We looked at its record on December 27, 2026. It had no referee, and nothing in this chapter uses it.

## Other books

[@traubvygen2024] is a whole book on approximation algorithms for this problem and its variants. It has the proofs of most results that we only state, also of the constant ratio for costs with a direction. [@williamsonshmoys2011] has the algorithms with the ratios 2 and $\frac32$ in Chapter 2 and the relaxation in Chapter 11. [@applegate2006] tells how one solves instances with thousands of towns, with much history. [@schrijver2003] has the polyhedral theory of the tours.

Mathlib has tours in a graph as `SimpleGraph.Walk.IsHamiltonianCycle` and Euler walks as `SimpleGraph.Walk.IsEulerian` [@mathlib2026]. As far as we found, it has no cheapest spanning trees or matchings with costs, and none of the ratios of this chapter. @exr:trsp-lean-shortcut proves the step with the shortcuts.
