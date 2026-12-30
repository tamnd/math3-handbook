---
title: "The Tutte polynomial and deletion-contraction invariants"
---

Many numbers of a graph obey one rule: the number for $G$ comes from the numbers for $G \setminus e$ and $G / e$. The spanning trees obey it, the proper colorings obey it, and so do the acyclic orientations and the flows. This chapter finds one polynomial in two variables, the Tutte polynomial $T(M; x, y)$ of a matroid $M$, that carries all of these numbers at once. Each invariant with a rule of deletion and contraction is a value of $T$. The polynomial has three faces: a sum over all subsets, a recursion, and a sum over the bases with their activities. We use each face where it gives the shortest proof, and we end with the flows of graphs and the weights of linear codes.

::: figure fig:ttp-grid {fig=d13-ttp-grid width=0.6}
The coefficients of $T(K_4; x, y) = x^3 + 3x^2 + 2x + 4xy + 2y + 3y^2 + y^3$ in a grid. The number in the box at column $i$ and row $j$ is the coefficient of $x^i y^j$; an empty box is $0$. By @sec:ttp-activities, it counts the spanning trees of $K_4$ with $i$ internally active and $j$ externally active edges.
:::

## Goals

After this chapter you can:

- compute the Tutte polynomial of a small matroid by its sum over subsets and by deletion and contraction, and use it for duals and direct sums;
- read off from $T$ the numbers of bases, independent sets and spanning sets, the characteristic polynomial, the chromatic polynomial and the number of acyclic orientations of a graph;
- prove that every invariant with a rule of deletion and contraction is an evaluation of $T$, and use this for the reliability of a network;
- order the elements, find the internal and external activities of each base, and prove that they give the coefficients of $T$;
- count the nowhere-zero flows of a graph with values in a finite abelian group, and relate them to colorings of the faces of a plane graph;
- compute the weight enumerator of a linear code from its matroid and prove the MacWilliams identity.

## Prerequisites

From Chapter 8 you need bases, rank and closure (@prop:mtd-bases, @thm:mtd-rank, @def:mtd-closure, @thm:mtd-closure, @prop:mtd-flats), circuits and loops (@def:mtd-circuit, @def:mtd-loop), [[fundamental-circuit|fundamental circuits]] (@prop:mtd-fundamental) and [[uniform-matroid|uniform matroids]] (@def:mtd-uniform). From Chapter 9 you need the characteristic polynomial and its sum over subsets (@def:glt-characteristic, @prop:glt-subsets, @prop:glt-chromatic). From Chapter 10 you need the dual, cocircuits and coloops (@thm:mdm-dual, @def:mdm-cocircuit, @prop:mdm-cocircuits), minors (@def:mdm-minor, @prop:mdm-minors), fundamental cocircuits (@lem:mdm-fundamental-pair), the dual of a plane graph (@prop:mdm-plane-dual), matrices of duals (@prop:mdm-representable-dual) and [[direct-sum-of-matroids|direct sums]] (@def:mdm-direct-sum). From D1 you need [[multigraph|multigraphs]], [[bridge|bridges]], [[spanning-tree|spanning trees]] and the principle of [[inclusion-exclusion|inclusion and exclusion]] (@thm:inclusion-exclusion). From D3 you need the [[chromatic-polynomial|chromatic polynomial]] (@thm:vcol-deletion-contraction), Stanley's theorem on acyclic orientations (@thm:vcol-stanley) and the [[plane-dual-graph|dual graph]] (@def:kur-dual). Abelian groups, commutative rings and finite fields appear only through their definitions. Their homes are A3, A4 and A5, in this order.
