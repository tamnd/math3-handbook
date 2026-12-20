---
title: Groups without labels
---

The penguins of Chapter 1 come from three species, Adelie, Chinstrap and Gentoo, with 151, 68 and 123 birds. Suppose that a biologist has the four measurements of each bird but has lost the species. Do the birds fall into groups, and into how many? To find groups in data without labels is the task of clustering.

## Partitions and labels

Let the data be points $x_1, \dots, x_n \in \mathbb{R}^p$, the rows of a data matrix. A clustering into $k$ clusters is a partition $\mathcal{C} = \{C_1, \dots, C_k\}$ of the indices $\{1, \dots, n\}$ into $k$ nonempty sets, the clusters. A program stores it as labels $\ell_1, \dots, \ell_n \in \{1, \dots, k\}$, with $i \in C_{\ell_i}$. The labels are fixed only up to a permutation of $1, \dots, k$. The labels $(1, 1, 2, 2)$ and $(2, 2, 1, 1)$ give the same partition.

The number of partitions of $n$ points into $k$ nonempty clusters is the Stirling number $S(n, k)$ of @def:stirling-second. For $k = 3$ it is $(3^n - 3 \cdot 2^n + 3)/6$, so the penguins have about $2.5 \cdot 10^{162}$ partitions into three clusters. No program can try them all. Each method of this chapter searches a small part of them in a clever order.

## There is no right answer

A cluster should be a group of points that lie near each other and far from the other points. This sentence is not a definition. The same points can show two groups at a coarse scale and six at a fine one. A change of the units of one variable changes all the distances, and with them the groups. A program needs a precise goal, and different goals give different clusters. So clustering has no right answer in general. @sec:kmc-limits makes this precise with a theorem of Kleinberg.

Two choices come before any method. The first is the distance. We use the Euclidean distance on the standardized data of @def:dmx-standardized, so that each measurement has the variance 1. On the raw data the body mass in grams has the variance $6.43 \cdot 10^5$, against 198 or less for the other columns, and it decides the clusters almost by itself (@exr:kmc-raw-penguins). The second choice is the number $k$ of clusters. Most methods take $k$ as given, and @sec:kmc-validity asks how to choose it.

## The species as a check

The right panel of @fig:kmc-opening shows the clusters of k-means with $k = 3$, the method of @sec:kmc-problem to @sec:kmc-plusplus. The table counts the birds of each cluster by species.

| cluster | Adelie | Chinstrap | Gentoo | size |
| --- | --- | --- | --- | --- |
| 1 | 127 | 5 | 0 | 132 |
| 2 | 24 | 63 | 0 | 87 |
| 3 | 0 | 0 | 123 | 123 |

Cluster 3 holds all the Gentoo birds and no others. Clusters 1 and 2 split the Adelie and Chinstrap birds, with 29 birds on the wrong side. To count them we match each cluster to a different species so that as many birds as possible agree with their cluster. The other birds are misplaced. Here the best matching pairs cluster 1 with Adelie and cluster 2 with Chinstrap, and $24 + 5 = 29$ birds are misplaced.

The means of the clusters in the original units show what the program found. Cluster 1 has the mean bill length 38.2 mm, bill depth 18.1 mm, flipper length 188.4 mm and body mass 3584.7 g. Cluster 2 has 47.5 mm, 18.8 mm, 196.9 mm and 3902.0 g, and cluster 3 has 47.5 mm, 15.0 mm, 217.2 mm and 5076.0 g. So the Gentoo birds are large, with long flippers and shallow bills. The Chinstrap birds have the long bills of the Gentoo birds and the bill depths of the Adelie birds. The 24 Adelie birds of cluster 2 are those with the longest bills of their species.

With $k = 2$ the same method puts all 151 Adelie and all 68 Chinstrap birds in one cluster and the 123 Gentoo birds in the other. This answer is not wrong. The Adelie and Chinstrap birds are more alike than either is like the Gentoo birds, and a coarse look sees two groups. The species are a check that this data set happens to have. They are not the truth that every clustering must find.

::: check chk:kmc-opening
1. Find the number of partitions of four points into two nonempty clusters, and list them for the points $a, b, c, d$.
2. Do the labels $(1, 1, 2, 2, 3)$ and $(3, 3, 1, 1, 2)$ give the same partition of five points?
3. With $k = 2$ the clusters hold 151 Adelie and 68 Chinstrap birds, and 123 Gentoo birds. How many birds are misplaced against the three species?
:::
