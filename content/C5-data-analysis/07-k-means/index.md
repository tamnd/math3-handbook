---
title: k-means and hierarchical clustering
---

@fig:kmc-opening shows the 342 penguins of Chapter 1 by the length and the depth of the bill, first with the species hidden and then in three groups. A program found the groups from the four standardized measurements, and it never saw the species.

::: figure fig:kmc-opening {fig=c5-kmc-opening width=0.95}
The 342 penguins by bill length and bill depth in mm. Left: the species hidden. Right: the three clusters of k-means on the four standardized measurements, each with the mark of the species it matches best: Adelie filled, Chinstrap hollow, Gentoo a cross. A ring marks each of the 29 birds whose cluster does not match its species. The clusters hold 132, 87 and 123 birds.
:::

The three groups match the three species for 313 of the 342 birds. The program did not know that there are species. It looked for three groups of points that lie near their own centre, and the species happen to form such groups. This chapter studies such programs. Clustering asks for groups in data without labels, and in general no answer is the right one. Here the species give a check that most data sets do not have.

The chapter has two families of methods. The k-means problem asks for $k$ centres that make the sum of squared distances to the nearest centre least. The problem is hard, and Lloyd's algorithm finds a local minimum fast. A good start by k-means++ comes within a factor $O(\log k)$ of the optimum in expectation. Hierarchical clustering joins the nearest clusters, two at a time, and draws the result as a tree. Single linkage turns out to be the minimum spanning tree of D1 in another form. The chapter then asks how many clusters there are and how good they are, and it ends with what no clustering method can do.

The programs are in `examples/C5/cluster/`.

## Goals

After this chapter you can:

- state the k-means problem, prove that the means and the Voronoi partition solve its two halves, and say why the full problem is hard;
- run Lloyd's algorithm, prove that it stops at a local minimum, and use restarts and k-means++ seeding;
- cluster by single, complete, average and Ward linkage with the Lance-Williams update, read a dendrogram, and get single linkage from the minimum spanning tree;
- choose the number of clusters by the elbow, the silhouette and the gap statistic, and compare a clustering with known classes by the adjusted Rand index;
- state Kleinberg's impossibility theorem, and name the shapes of clusters that k-means cannot find.

## Prerequisites

From Chapter 1 of this volume you need [[standardized-data|standardized data]] (@def:dmx-standardized) and the squared distances from the Gram matrix (@def:dmx-gram, @thm:dmx-gram-distance). From A1 you need the [[centred-data|centred data]] and the [[sample-covariance|sample covariance]] (@def:centred-data, @def:sample-covariance). From D1 you need the [[stirling-second-kind|Stirling numbers of the second kind]] (@def:stirling-second), the [[minimum-spanning-tree|minimum spanning tree]] (@def:minimum-spanning-tree) and Kruskal's algorithm (@alg:kruskal, @thm:kruskal-correct). You also need the [[euclidean-distance|Euclidean distance]] of N2, a [[local-minimum|local minimum]] (@def:local-minimum) and the [[expected-value|expected value]] of a random variable.
