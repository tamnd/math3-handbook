---
title: CW complexes and the classification of surfaces
---

Start with one point. Glue on two arcs, with all their ends at the point, and you have the figure eight. Glue a square to it along the loop $a b a^{-1} b^{-1}$, and you have the torus (@fig:cw-opening). Each step glues a disc of one more dimension along its boundary. Spheres, projective spaces, graphs and all closed surfaces are built in this way. This chapter makes the idea precise as the CW complex. It then uses words of polygons to list all closed surfaces, and proves that no two surfaces of the list are the same.

::: figure fig:cw-opening {fig=g5-cw-opening width=0.95}
The torus from its cells. (a) One point $v$, the $0$-skeleton. (b) Two edges $a$ and $b$ with their ends at $v$, the $1$-skeleton, which is the figure eight. (c) One square attached along $a b a^{-1} b^{-1}$, which gives the torus.
:::

The alternating count of the cells, here $1 - 2 + 1 = 0$, and the orientability decide which closed surface a space is.

Section 5.1 attaches cells and builds the spheres from them. Section 5.2 defines CW complexes, their skeleta and subcomplexes, and gives the cells of the real and complex projective spaces. Section 5.3 proves that a compact set meets finitely many cells, that CW pairs have the homotopy extension property, and that $S^\infty$ is contractible. Section 5.4 reads a presentation of the fundamental group from the cells. Section 5.5 turns words of polygons into closed surfaces and introduces the connected sum. Section 5.6 proves the classification of closed surfaces by cutting and pasting. Section 5.7 compares it with the genus of smooth surfaces.

## Goals

After this chapter you can:

- build spaces by attaching cells, and recognize the result by a map from the cells;
- state the definition of a CW complex, with its skeleta, characteristic maps and subcomplexes, and give cell structures on spheres, projective spaces and products;
- use the finiteness of compact sets and the homotopy extension property of CW pairs;
- write a presentation of the fundamental group of a CW complex from its cells;
- compute the Euler characteristic and the type of a word of a polygon, by hand and with the Go package `surfaces`;
- reduce a word to its normal form by cutting and pasting, and name its surface;
- decide whether two closed surfaces are homeomorphic.

## Prerequisites

From Chapter 3 you need graphs and maximal trees (@def:svk-graph, @lem:svk-maximal-tree, @thm:svk-graph-free), [[cell-attachment|attaching a cell]] and its effect on the group (@thm:svk-attach-cell, @prop:svk-higher-cells), and the groups of the surfaces with their abelianizations (@prop:svk-surfaces, @cor:svk-abelianization-distinguishes). From Chapter 2 you need homotopy invariance (@thm:fgrp-homotopy-invariance) and the groups of the circle and the spheres (@thm:fgrp-circle, @prop:fgrp-sphere). From Chapter 1 you need the homotopy extension property of the disc (@thm:htpy-disc-hep), homotopies on quotients (@lem:htpy-quotient-product) and the collapse of a contractible subspace (@thm:htpy-collapse). From G1 you need [[quotient-topology|quotient spaces]] and adjunction spaces (@thm:spq-quotient-universal, @def:spq-adjunction), the final topology (@def:tmap-final), compact sets in Hausdorff spaces (@thm:tcpt-compact-closed, @thm:tcpt-homeomorphism) and [[topological-manifold|manifolds]] (@def:ury-manifold).
