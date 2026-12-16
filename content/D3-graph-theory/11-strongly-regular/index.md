---
title: Strongly regular graphs and the friendship theorem
---

At a party, every two guests have exactly one common friend. Then one guest is a friend of all the others. This is the friendship theorem of P. Erdős, A. Rényi and V. T. Sós [@erdos1966]. Its proof uses the eigenvalues of the adjacency matrix. The graphs in the proof are strongly regular: the number of common neighbours of two vertices depends only on whether the two vertices are adjacent. @fig:srg-opening shows this for the Petersen graph.

::: figure fig:srg-opening {fig=d3-srg-opening width=0.45}
The Petersen graph. The adjacent vertices $u$ and $v$ have no common neighbour. The nonadjacent vertices $x$ and $y$ have exactly one, the vertex $w$. Every pair of vertices behaves like one of these two pairs.
:::

The eigenvalues of a strongly regular graph follow from four parameters, and their multiplicities must be integers. This condition rules out many parameter sets. The chapter uses it three times: for the Paley graphs, for the Moore graphs of diameter 2, and for the friendship theorem.

## Goals

After this chapter you can:

- test whether a graph is strongly regular, and use the relation between its parameters;
- find the eigenvalues of a strongly regular graph and their multiplicities from the parameters;
- rule out parameter sets with the integrality conditions;
- build the Paley graphs and prove that they are strongly regular;
- prove the theorem of Hoffman and Singleton on the Moore graphs of diameter 2;
- prove the friendship theorem.

## Prerequisites

From F1 you need [[congruence|congruences]] modulo a [[prime]] (@def:congruence), Euclid's lemma (@thm:euclid-lemma) and inverses (@prop:inverse-mod-n). From A1 you need the [[adjacency-matrix]] with walks (@thm:walks) and the [[eigenvalue|eigenvalues]] of symmetric matrices (@thm:spectral-real). From D1 you need [[regular-graph|regular graphs]], [[complement-graph|complements]], the [[petersen-graph|Petersen graph]] (@def:graph-petersen) and [[graph-distance|distances]] (@def:graph-distance). From this volume you need the girth (@def:vcol-girth), line graphs (@def:ecol-line-graph) and Chapter 10 on spectra (@def:gmx-spectrum, @prop:gmx-perron-graph).

The letters $\lambda$ and $\mu$ keep their meaning from Chapter 10, so we write the parameters of a strongly regular graph as $(n, k, a, c)$. $J$ is the matrix with all entries 1, and $\mathbf 1$ is the vector with all entries 1.
