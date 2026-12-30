---
title: "Minors, duality and representability"
---

A spanning tree of a plane graph leaves some edges out, and these edges form a spanning tree of the dual graph. This chapter shows that the same happens in every matroid: the complements of the bases are the bases of a second matroid, the dual. It then makes smaller matroids by two operations, deletion and contraction. With these tools it answers three questions. Which graphs are planar, in the language of matroids? Which matroids come from vectors over a given field? And which matroids cannot be split into two smaller ones? @fig:mdm-trees shows the first picture, and @sec:mdm-opening explains it.

::: figure fig:mdm-trees {fig=d13-mdm-trees width=0.6}
The plane graph $G$ with the edges $a = 12$, $b = 13$, $c = 23$, $d = 24$, $e = 34$ (dots, solid lines) and its dual graph $G^{*}$ (rings, dashed lines). The ring at the top is the vertex of the outer face. Each dashed edge crosses exactly one solid edge, the edge with the same name. The thick solid edges $a, c, e$ form a spanning tree of $G$. The thick dashed edges $b^{*}, d^{*}$ cross the other two edges, and they form a spanning tree of $G^{*}$.
:::

## Goals

After this chapter you can:

- compute the dual of a matroid, its cocircuits and its coloops, and find the bonds of a graph and the dual of a plane graph;
- delete and contract elements, compute the rank function of a minor, and relate the flats of $M / e$ to an interval of flats of $M$;
- prove that a graph is planar exactly when the dual of its matroid is the matroid of a graph;
- bring a matrix to the form $(I \mid D)$, write a matrix for the dual matroid, and decide by counting which uniform matroids of rank 2 come from vectors over $\mathbb{F}_p$;
- prove Tutte's theorem that a matroid is binary exactly when it has no minor isomorphic to $U_{2,4}$;
- decide over which fields the Fano matroid and the non-Fano matroid come from vectors, and use Ingleton's inequality to show that no vectors give the Vámos matroid;
- find the components of a matroid and prove that a connected matroid keeps a connected minor when one element goes.

## Prerequisites

You need Chapter 8: bases, the rank function and its laws (@prop:mtd-bases, @thm:mtd-rank), circuits and fundamental circuits (@thm:mtd-circuits, @prop:mtd-fundamental, @prop:mtd-strong-elimination), closure, flats and hyperplanes (@def:mtd-closure, @def:mtd-flat, @prop:mtd-flats), and the examples of @sec:mtd-small. From Chapter 9 you need the lattice of flats (@def:glt-lattice-of-flats) and @prop:glt-intervals. From D1 you need [[multigraph|multigraphs]], [[spanning-tree|spanning trees]] (@prop:tree-forest-edges), [[plane-graph|plane graphs]], faces, the Jordan curve theorem for polygons and Euler's formula (@def:face, @thm:col-jordan, @thm:euler-formula). From D3 you need the [[plane-dual-graph|dual graph]] (@def:kur-dual), graph minors and Wagner's theorem (@def:kur-minor, @thm:kur-wagner), and [[k-connected-graph|2-connected graphs]] (@def:kcon-k-connected). From A1 you need the null space of a matrix, row operations and the dimension of a sum of subspaces (@def:null-space, @prop:row-operation-product, @thm:dimension-of-sum, @thm:rank-nullity-maps). The dual matroid and the minors of a matroid have their home in C7, Chapter 8. This chapter does not use that volume: it defines both again and proves what it uses.
