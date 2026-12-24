---
title: Dirichlet's approximation theorem
---

The fractions $\frac{58}{41}$ and $\frac{71}{41}$ are near $\sqrt2$ and $\sqrt3$, and they have the same denominator. Can we do better with a denominator below $1000$? @fig:dgeo-two-numbers shows the multiples of $(\sqrt2, \sqrt3)$ without their integer parts. A good common denominator is a multiple near a corner of the square. No $q$ below $1183$ comes closer than $41$.

::: figure fig:dgeo-two-numbers {fig=t8-dgeo-two-numbers width=0.62}
The points $q(\sqrt2, \sqrt3)$ modulo $1$ for $q = 1, \dots, 300$. The large dots are $q = 1, 3, 7, 22, 34, 41$. Each of them is nearer to a corner than all the points before it, if the distance is the larger of the two errors.
:::

The continued fraction of one number finds all its best approximations. Several numbers have no such rule. Instead, the denominators with their errors form a lattice, and a good denominator is a short vector of it. Minkowski's theorem says how short a vector must exist. His second theorem and the dual lattice compare the approximations of $n$ numbers with the small values of a linear form. The LLL algorithm finds the vectors.

## Goals

After this chapter you can:

- prove Dirichlet's theorem for a system of linear forms;
- show with a norm that some numbers are badly approximable;
- compute successive minima, and prove Minkowski's second theorem for ellipsoids;
- pass between one common denominator and small values of a linear form;
- decide which points the multiples of a point approach modulo $1$;
- run the LLL algorithm, and use it to find a common denominator or an integer relation.

## Prerequisites

From T2 you need lattices, their covolumes and Minkowski's convex body theorem (Chapter 5). You also need embeddings and norms of a number field (Chapters 1 and 2). From T1 you need continued fractions (Chapter 7). From N2 you need the extreme value theorem (Chapter 2) and volumes (Chapter 11). From A1 you need determinants and the Gram-Schmidt process. One proof uses stacked bases from A4. The end of @sec:dgeo-opening fixes the letters of the volume.
