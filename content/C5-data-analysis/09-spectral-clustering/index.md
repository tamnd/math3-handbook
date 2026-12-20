---
title: Graph Laplacians and spectral clustering
---

@fig:spc-opening shows the 34 members of a university karate club and the 78 ties among them, as W. Zachary recorded them before the club split in two [@zachary1977]. The shape of each member shows the club that the member joined after the split. The colour shows the sign of one eigenvector of the Laplacian matrix of the graph.

::: figure fig:spc-opening {fig=c5-spc-opening width=0.95}
The karate club of Zachary: 34 members and 78 ties. A disc marks a member who joined the club of the instructor, member 1, and a square a member who joined the club of the officer, member 34. Accent marks a negative entry of the Fiedler vector of the Laplacian $L$, and grey a positive entry. The sign puts 32 of the 34 members on the side that they joined. The two rings mark members 3 and 9, who joined the instructor's club and have positive entries.
:::

The eigenvector never saw the clubs. It saw the ties, and the sign of its entries splits the club almost as the members did. This chapter turns that observation into a method. A graph of near neighbours replaces the points, the eigenvectors of a Laplacian replace the coordinates, and k-means of Chapter 7 finishes the work.

The method is called spectral clustering. It finds the two rings of @fig:kmc-rings, which k-means could not find, and it finds most of the ten digits in the 1797 images of Chapter 1. Its theory has three parts. The cuts of a graph relax to eigenvalue problems, perturbation theory bounds how far the eigenvectors move, and Cheeger's inequality ties the second eigenvalue to the best cut.

The programs are in `examples/C5/spectral/`.

## Goals

After this chapter you can:

- build the epsilon, nearest neighbour and Gaussian similarity graphs of a data set, and choose their parameter;
- define the Laplacian $L$, the normalized Laplacian $L_{\mathrm{sym}}$ and the random walk Laplacian $L_{\mathrm{rw}}$, prove their basic properties, and read the number of components from their spectrum;
- derive spectral clustering as a relaxation of the ratio cut and of the normalized cut;
- run the algorithm of Ng, Jordan and Weiss, prove that it finds the components of a graph exactly, and bound its error with the theorem of Davis and Kahan;
- prove both halves of Cheeger's inequality, and find a cut with the guarantee by a sweep over one eigenvector.

## Prerequisites

From A1 you need the [[graph-laplacian|Laplacian matrix]] of a graph, its quadratic form and its null space (@def:graph-laplacian, @prop:laplacian-form, @thm:laplacian-components), the [[rayleigh-quotient|Rayleigh quotient]] (@thm:rayleigh) and [[positive-semidefinite|positive semidefinite]] matrices. From D3 you need the [[algebraic-connectivity|algebraic connectivity]] and the [[fiedler-vector|Fiedler vector]] (@def:gmx-algebraic-connectivity, @thm:gmx-cheeger). From C3 you need the [[canonical-angles|canonical angles]] and the theorem of Davis and Kahan (@def:ept-canonical-angles, @thm:ept-davis-kahan), and the [[lanczos-iteration|Lanczos process]] (@alg:arn-lanczos). From Chapter 7 of this volume you need the [[k-means-problem|k-means problem]], [[lloyds-algorithm|Lloyd's algorithm]] and [[k-means-plus-plus|k-means++]] seeding (@alg:kmc-lloyd, @alg:kmc-plusplus), and the [[adjusted-rand-index|adjusted Rand index]] (@def:kmc-ari).
