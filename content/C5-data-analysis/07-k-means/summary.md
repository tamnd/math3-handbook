---
title: Summary
---

- The k-means problem asks for the least within-cluster sum of squares $W_k$ over the partitions into at most $k$ clusters (@def:kmc-objective). The mean is the best centre (@prop:kmc-mean), and $T = W + B$ (@eq:kmc-total).
- For given centres the Voronoi partition is best, and $\min_M \varphi(M) = W_k$ (@prop:kmc-voronoi). The problem is NP-hard.
- Lloyd's algorithm never raises the cost, and it stops. Without ties it stops at a local minimum of $\varphi$ (@alg:kmc-lloyd, @thm:kmc-lloyd-terminates). The local minimum can be poor.
- k-means++ seeds by $D^2$ sampling, with $E \, \varphi(M) \le 8 (\ln k + 2) W_k$ (@alg:kmc-plusplus, @thm:kmc-plusplus).
- Agglomerative clustering joins the two nearest clusters for a linkage criterion, with the Lance-Williams update (@def:kmc-linkage, @thm:kmc-lance-williams, @prop:kmc-ward). Single linkage is the cut of the minimum spanning tree (@thm:kmc-single-mst).
- The silhouette and the gap statistic choose $k$, and the adjusted Rand index compares two partitions (@def:kmc-silhouette, @eq:kmc-gap, @def:kmc-ari). For the penguins they pick 2 and 5 clusters, and k-means with $k = 3$ finds the species with the index 0.7928.
- No clustering function is scale invariant, rich and consistent (@thm:kmc-kleinberg). k-means prefers round clusters of similar spread.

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
