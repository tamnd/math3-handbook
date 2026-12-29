---
title: "Geometric lattices and lattices of flats"
---

The flats of a matroid, ordered by inclusion, form a lattice. This chapter finds the two laws that every such lattice obeys, and proves that these laws are enough: the finite lattices that are semimodular and atomistic are exactly the lattices of flats. The Möbius function of the lattice gives the characteristic polynomial of the matroid. For a graph this polynomial counts the proper colorings, and its coefficients count the sets that contain no broken circuit. Modular flats split the polynomial into factors. A permutation of the lattice gives inequalities between the numbers of flats of low rank and of high rank, and in the plane it gives at least as many lines as points. The chapter ends with two theorems on the coefficients that were proved in 2015 and in 2020, which it states without proof. @fig:glt-partitions shows the flats of the cycle matroid of $K_4$ next to the partitions of its vertices.

::: figure fig:glt-partitions {fig=d13-glt-partitions width=0.95}
The flats of $M(K_4)$ of rank 1 (bottom row) and of rank 2 (top row). Each copy of $K_4$ has the vertex 1 at the lower left, 2 at the lower right, 3 at the upper right and 4 at the upper left. It shows the edges of one flat as thick lines. Below each copy is the partition of the vertices into the components of these edges.
:::

## Goals

After this chapter you can:

- go from a matroid to its lattice of flats and back, and prove that the lattices of flats are exactly the geometric lattices;
- identify the lattices of flats of free matroids, of graphs, of vectors over $\mathbb{F}_p$ and of points of an affine space;
- compute the characteristic polynomial of a matroid from the Möbius function, from all subsets, from the sets without a broken circuit and, for a graph, from the chromatic polynomial;
- test a flat for modularity, and factor the characteristic polynomial by a modular flat or by a chain of modular flats, as for chordal graphs;
- prove $W_1 + \dots + W_k \le W_{r-k} + \dots + W_{r-1}$ for the Whitney numbers of a geometric lattice, and use it to count lines through points;
- state the log-concavity of the coefficients and the top heavy inequality, and check them on small matroids.

## Prerequisites

You need matroids from Chapter 8: rank, circuits, closure and flats (@def:mtd-circuit, @thm:mtd-rank, @thm:mtd-closure, @def:mtd-flat, @prop:mtd-flats), the cycle matroid of a graph (@eq:mtd-graph-rank) and the Fano matroid (@def:mtd-fano). From Chapter 4 you need closure systems (@def:dml-closure-system), atoms and atomistic lattices (@def:dml-complement), and semimodular and modular lattices with their rank function (@def:dml-semimodular, @thm:dml-semimodular, @cor:dml-both-sides). From D2 Chapter 9 you need the Möbius function (@def:mob-mobius), its recursion (@eq:mob-recursion) and its values on the partition lattice (@thm:mob-partition-lattice). From Chapter 6 you need the signs of the Möbius function (@thm:mfl-sign) and the crosscut theorem (@thm:mfl-crosscut). @sec:glt-characteristic and @sec:glt-modular-flats use the chromatic polynomial and chordal graphs of D3 Chapter 5 (@def:vcol-chromatic-polynomial, @thm:vcol-deletion-contraction, @def:vcol-chordal, @thm:vcol-chordal-peo).
