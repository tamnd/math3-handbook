---
title: "Correlation inequalities: Harris, FKG and the four functions theorem"
---

Draw $G(6, 1/2)$. It holds a triangle with probability about $0.823$. Now suppose you learn that the graph is connected. Is a triangle more likely, less likely, or neither? Both properties stay true when edges are added. This chapter proves that such properties help each other: the triangle has probability about $0.866$ given connectivity. For every $p$ in $(0, 1)$, connectivity makes a triangle at least as likely, and the same is true for every pair of properties of this kind.

::: figure fig:corr-opening {fig=d4-corr-opening width=1}
The eight subsets of $\{1, 2, 3\}$, ordered by inclusion; the set $\{1, 3\}$ is written $13$. (a) The up-set $\mathcal{U}$ of the sets that contain $1$ or contain both $2$ and $3$. (b) The down-set $\mathcal{D}$ of the sets with at most one element. Under the uniform measure $\mu(\mathcal{U}) = 5/8$ and $\mu(\mathcal{D}) = 1/2$, but $\mu(\mathcal{U} \cap \mathcal{D}) = 1/8$, less than the product $5/16$.
:::

The setting is the family of the subsets of a finite set, ordered by inclusion. An event that is closed under taking larger sets is an up-set. T. E. Harris proved in 1960 that two up-sets are positively correlated under a product measure [@harris1960]. R. Ahlswede and D. E. Daykin found in 1978 one inequality behind this fact and its extensions, the four functions theorem [@ahlswede1978].

The chapter proves these results and uses them for random graphs, intersecting families and percolation. The last two sections turn to negative correlation: disjoint occurrence and the uniform spanning tree.

## Goals

After this chapter you can:

- decide whether a family of sets or a property of graphs is an up-set or a down-set;
- prove Harris's inequality by induction on the number of points, and use it for intersections of increasing events;
- prove the four functions theorem and derive from it the inequalities of Daykin, FKG and Holley;
- check whether a measure is log-supermodular, and find a measure that is not;
- bound the probability of the disjoint occurrence of two increasing events by the inequality of van den Berg and Kesten;
- compute exact means over all subsets of a small set, and test each inequality by a program.

## Prerequisites

From F1: [[partial-order|partial orders]] (@def:partial-order) and [[power-set|power sets]] (@def:power-set). From N6: [[product-measure|product measures]] (@def:fub-product-measure). From P1: [[covariance|covariance]] (@def:covariance). From P3: the crossings of a box in percolation (@ex:indep-percolation). From D1: [[spanning-tree|spanning trees]] (@def:spanning-tree), [[perfect-matching|perfect matchings]] (@def:perfect-matching) and [[planar-graph|planar graphs]] (@def:plane-graph). From Chapter 4: [[binomial-random-graph|binomial]] and [[uniform-random-graph|uniform random graphs]] (@def:gnp-model), [[monotone-graph-property|monotone graph properties]] (@def:gnp-monotone) and @prop:gnp-monotone-coupling. From Chapter 5: @thm:lll-general.
