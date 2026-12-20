---
title: Summary
---

- The k-means problem asks for a partition into at most $k$ clusters with the least within-cluster sum of squares $W_k$ (@def:kmc-objective). The mean is the best centre of a cluster (@prop:kmc-mean), and $W(C)$ is a sum over the pairs of the cluster (@eq:kmc-pairs). The total sum of squares splits as $T = W + B$ (@eq:kmc-total).
- For given centres the Voronoi partition is best, and the least value of $\varphi$ over all centres is $W_k$ (@def:kmc-voronoi, @prop:kmc-voronoi). The problem is NP-hard in general [@dasgupta2008; @aloise2009].
- Lloyd's algorithm alternates the assignment step and the update step (@def:kmc-lloyd, @alg:kmc-lloyd). Its cost never rises, it stops after finitely many steps, and without ties it stops at a local minimum of $\varphi$ (@thm:kmc-lloyd-terminates). The local minimum can be poor, and restarts help when good runs are common.
- k-means++ chooses each new seed with a probability proportional to $D(x)^2$ (@def:kmc-plusplus, @alg:kmc-plusplus). Its expected cost is at most $8 (\ln k + 2) W_k$ (@thm:kmc-plusplus), by @lem:kmc-first-centre and @lem:kmc-uncovered-cluster. On nine groups with a known optimum it reaches the optimum in 94 of 100 runs, and uniform seeds in 4.
- Agglomerative clustering joins the two nearest clusters at each step, for a linkage criterion (@def:kmc-linkage, @alg:kmc-agglomerative). The Lance-Williams update gives the new dissimilarities (@thm:kmc-lance-williams), and a Ward merge costs $\frac{ab}{a + b} \lVert \bar a - \bar b \rVert^2$ (@prop:kmc-ward). Single linkage is the cut of the minimum spanning tree (@thm:kmc-single-mst). The dendrogram draws the merges at their heights.
- The silhouette compares the mean distance of a point to its own cluster and to the nearest other one (@def:kmc-silhouette, @alg:kmc-silhouette). The gap statistic compares $\log W_k$ with uniform reference sets (@eq:kmc-gap). For the penguins the silhouette picks 2 clusters and the gap statistic 5.
- The adjusted Rand index compares two partitions through their pairs, with the expected value 0 for random labels and the value 1 for equal partitions (@def:kmc-ari, @alg:kmc-ari). k-means with $k = 3$ finds the penguin species with the index 0.7928.
- No clustering function is scale invariant, rich and consistent (@thm:kmc-kleinberg). k-means prefers round clusters of similar spread and splits two rings into halves.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $W(\mathcal{C})$ | the within-cluster sum of squares of a partition or of one cluster | @sec:kmc-problem |
| $W_k$ | the least within-cluster sum of squares over the partitions into at most k clusters | @sec:kmc-problem |
| $V_j$ | the Voronoi cell of the centre m_j, the points with no nearer centre | @sec:kmc-problem |
| $\varphi(M)$ | the k-means cost of centres M, the sum of the squared distances of the points to their nearest centres | @sec:kmc-problem |
| $D(x)$ | the distance of a point x to the nearest centre chosen so far | @sec:kmc-plusplus |
| $d(A, B)$ | the linkage dissimilarity of two disjoint clusters A and B | @sec:kmc-hierarchical |
| $s(i)$ | the silhouette of the point x_i in a partition | @sec:kmc-validity |
| $\operatorname{Gap}(k)$ | the gap statistic, the mean log W_k of uniform reference sets minus the log W_k of the data | @sec:kmc-validity |
| $\operatorname{ARI}(\mathcal{U}, \mathcal{V})$ | the adjusted Rand index of two partitions of the same points | @sec:kmc-validity |
