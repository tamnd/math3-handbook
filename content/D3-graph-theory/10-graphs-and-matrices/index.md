---
title: Graphs and matrices
---

How many spanning trees does the complete graph $K_4$ have? @fig:gmx-opening lists them: there are 16. For a graph with twenty vertices a list is out of the question, but a determinant of size 19 gives the number at once. G. Kirchhoff found this in 1847, when he solved the equations of an electric network [@kirchhoff1847].

::: figure fig:gmx-opening {fig=d3-gmx-opening width=0.7}
The 16 spanning trees of $K_4$. Each small square shows the four vertices of $K_4$, the three edges of one tree in color and the other three edges in light grey. Four trees are stars. Of the twelve paths, four go along three sides of the square, four use one diagonal and four use both diagonals.
:::

A1 used the matrices of a graph to count walks and to find the components. This chapter uses them in two ways. First, determinants count spanning trees and Euler circuits, and they detect perfect matchings. Second, eigenvalues bound the chromatic number, the independence number, the diameter and the connectivity.

## Goals

After this chapter you can:

- find the spectra of the standard graphs;
- prove the matrix-tree theorem with the Cauchy-Binet formula, and count spanning trees by a determinant or by eigenvalues;
- count the arborescences of a directed graph, and its Euler circuits by the BEST theorem;
- test a graph for a perfect matching with a random Tutte matrix, and bound the error with the Schwartz-Zippel lemma;
- bound the largest eigenvalue, recognize bipartite graphs by their spectra, and use interlacing;
- bound the chromatic number and the independence number by eigenvalues, and the connectivity by the algebraic connectivity.

## Prerequisites

From A1 you need [[determinant|determinants]] (@thm:det-formula), [[minor|minors]] and [[cofactor|cofactors]] (@prop:adjugate), the characteristic polynomial (@prop:eig-charpoly-coefficients), [[eigenvalue|eigenvalues]] of [[symmetric-matrix|symmetric matrices]] (@thm:spectral-real) and the [[rayleigh-quotient|Rayleigh quotient]] (@thm:rayleigh). You also need the [[adjacency-matrix]] with walks (@thm:walks). You need the [[incidence-matrix]] and the [[graph-laplacian|Laplacian matrix]] (@prop:lap-incidence, @prop:laplacian-form, @thm:laplacian-components). From D1 you need [[spanning-tree|spanning trees]] (@thm:tree-characterizations), bipartite graphs (@thm:bipartite-odd-cycle) and [[finite-probability-space|finite probability spaces]]. From this volume you need the connectivity $\kappa(G)$ (@def:kcon-connectivity), the bound of Szekeres and Wilf (@thm:vcol-szekeres-wilf), and de Bruijn graphs (@def:dig-de-bruijn-graph).

In this chapter a graph $G$ has the vertices $1, \dots, n$ and $m$ edges, and it has no loops and no multiple edges unless we say so. We write the eigenvalues of its adjacency matrix $A$ as $\lambda_1 \ge \lambda_2 \ge \dots \ge \lambda_n$, and the eigenvalues of its Laplacian matrix $L$ as $\mu_1 \le \mu_2 \le \dots \le \mu_n$. A1 wrote $\lambda$ for both; here the two letters keep them apart.
