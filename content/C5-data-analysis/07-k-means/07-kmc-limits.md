---
title: What clustering cannot do
---

@sec:kmc-opening said that clustering has no right answer in general. Kleinberg turned this into a theorem [@kleinberg2002]. He asked for three properties that a good method should have, and he proved that no method has all three.

## Kleinberg's impossibility theorem

Let $S$ be a set of $n \ge 2$ points. A distance function on $S$ gives each pair $i \ne j$ a number $d(i, j) = d(j, i) > 0$, with $d(i, i) = 0$. It need not satisfy the triangle inequality. A clustering function $f$ maps each distance function $d$ on $S$ to a partition $f(d)$ of $S$. Kleinberg asked for three properties.

1. Scale invariance: $f(\alpha d) = f(d)$ for each $d$ and each $\alpha > 0$. The units of the distance do not matter.
2. Richness: each partition of $S$ is $f(d)$ for some $d$. No partition is ruled out in advance, including the number of clusters.
3. Consistency: let $\Gamma = f(d)$, and let $d'$ have $d'(i, j) \le d(i, j)$ for $i$ and $j$ in one cluster of $\Gamma$, and $d'(i, j) \ge d(i, j)$ for $i$ and $j$ in different clusters. Then $f(d') = \Gamma$. Making the clusters tighter and moving them apart does not change them.

::: theorem thm:kmc-kleinberg (Kleinberg)
For $n \ge 2$, no clustering function on a set of $n$ points is scale invariant, rich and consistent.
:::

We state the theorem without proof, and @exr:kmc-kleinberg follows the proof. Each two of the three properties can hold together. Kleinberg shows this with single linkage and three rules for when to stop merging. Stopping at $k$ clusters gives scale invariance and consistency, but not richness, since the number of clusters is fixed. Merging only pairs closer than a fixed $r$ gives richness and consistency, but not scale invariance. Merging only pairs closer than $\alpha$ times the largest distance gives scale invariance and richness, but not consistency.

So each method gives up one property. k-means with a fixed $k$ is not rich, and Kleinberg also shows that it is not consistent in general: moving the clusters apart can change the best partition. The theorem does not say that clustering is useless. It says that each method has a bias that its user should know.

## k-means wants round clusters

The bias of k-means follows from @prop:kmc-voronoi. An optimal partition is the Voronoi partition of its means, so the clusters are separated by hyperplanes, and each cluster lies in a convex cell. Clusters that wind around each other cannot come out. @fig:kmc-rings shows two rings, of 150 points each, around one centre. k-means with $k = 2$ cuts the plane by a line through the centre, and each cluster takes half of each ring. Its adjusted Rand index against the rings is $-0.0012$.

::: figure fig:kmc-rings {fig=c5-kmc-rings width=0.95}
Two rings of 150 points each, of radii 1 and 3, with normal noise of standard deviation 0.1 in the radius. Left: k-means with $k = 2$ (the best of 20 runs) splits the plane into a left and a right half, and its two centres are the large dots. The adjusted Rand index against the rings is $-0.0012$. Right: single linkage cut at two clusters finds the two rings, with the index 1.
:::

This is not a failure of the search. The two halves have $W = 1005.77$, and the two rings have a larger $W$, since the outer ring has a large spread about its mean. So the k-means problem itself prefers the halves. Single linkage finds the rings, since the longest edge of the minimum spanning tree, of length 1.4506, joins the rings, and the next longest is 0.5145. But single linkage would fail on two rings joined by a few points, by the chaining of @sec:kmc-hierarchical. The test `TestRings` checks these numbers.

The sum of squares has a second bias. It counts each point the same, so a large group with a large spread pays much more than a small, tight group. When the groups differ much in size or spread, k-means often splits the large group and joins the small group to a part of it. Elongated groups fail in the same way, as the strips of @fig:kmc-linkage showed for Ward linkage. Standardizing the data changes which groups look round, so it changes the answer as well.

Chapter 8 of this volume fits a mixture of normal distributions, in which each cluster has its own size, mean and covariance. Lloyd's algorithm is its limit when all covariances are $\sigma^2 I$ with the same small $\sigma$. Chapter 9 clusters the points by the eigenvectors of a graph of near neighbours, and it finds the rings.

::: check chk:kmc-limits
1. Show that stopping single linkage at $k$ clusters is scale invariant.
2. Can a partition from k-means have two clusters whose convex hulls overlap? Use @prop:kmc-voronoi for an optimal partition.
3. Why does a fixed $k$ make a clustering function not rich when $n \ge 2$?
:::
