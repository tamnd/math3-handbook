---
title: The matching polytope
---

Six players form three pairs for a tennis evening. The players $a, b, c$ live in one town and $d, e, f$ in another one. A pair from the same town pays 1 euro for the ride. Between the towns only the pairs $ad$, $be$ and $cf$ are possible, and each of them pays 10 euros. What do the pairs cost together? A computer program with one unknown for each pair answers 3 euros. It puts the value $\frac12$ on each of the six pairs inside the towns, as in @fig:mpol-opening. Every player then has half of one partner and half of another one. But three real pairs cost at least 12 euros.

::: figure fig:mpol-opening {fig=c7-mpol-opening width=0.8}
Two triangles, joined by three edges. Each solid edge has the value 1/2 and the cost 1. Each dotted edge has the value 0 and the cost 10. The values at each vertex have the sum 1. The dashed line is the cut between the triangles, and the values on it have the sum 0.
:::

The program knows only that each player has one partner. It does not know that three players of one town cannot form pairs among themselves. One more inequality tells it: the values on the three edges between the towns have at least the sum 1. With this inequality the answer is 12.

A graph with $n$ vertices has $2^{n-1}$ sets of vertices with an odd number of members, and each of them gives such an inequality. Jack Edmonds proved in 1965 that no other kind is missing. If the values satisfy the equations of the vertices and the inequalities of the odd sets, then they are a mixture of perfect matchings. So the problem of the cheapest perfect matching *is* a linear program. This chapter proves the theorem in two ways and shows what follows from it.

Section 6.1 studies the two triangles. In Section 6.2 the graph has two sides, and the odd sets are not needed. Section 6.3 has the theorem of Edmonds, and Section 6.4 describes matchings that may leave vertices free. Section 6.5 shows that almost none of the inequalities can be left out. Section 6.6 turns to the $T$-joins. How can a program work with so many inequalities? Section 6.7 finds a violated one with $n - 1$ computations of a flow. Section 6.8 asks if a polytope with many inequalities is the shadow of a polytope with few. Section 6.9 runs the programs and lets a random number choose one matching among many.

## Goals

After this chapter you can:

- find an odd cut that separates a given point from all perfect matchings;
- write a doubly stochastic matrix as a mixture of permutation matrices;
- prove the theorem of Edmonds by contracting the two sides of a tight odd cut;
- describe the matchings and the $T$-joins of a graph by linear inequalities;
- decide which of these inequalities are facets for a complete graph;
- find a smallest odd cut from a Gomory-Hu tree;
- turn a sum of nonnegative matrices of rank 1 into a polytope with few facets;
- compute a cheapest perfect matching with a linear program and violated cuts.

## Prerequisites

From Chapter 2 you need the polytope of a problem (@def:pldy-polytope-of-problem), duality (@prop:pldy-duality), faces and facets (@def:pldy-facet) and the loop with violated inequalities (@alg:pldy-cutting-loop). From Chapter 4 you need the Gomory-Hu tree (@thm:fcut-gomory-hu). From Chapter 5 you need the theorem on cheapest perfect matchings (@thm:wmat-edmonds-weighted) and T-joins (@def:wmat-t-join). From D1 you need [[matching|matchings]] (@def:matching) and [[vertex-cover|vertex covers]] (@def:vertex-cover), and from D3 the Tutte-Berge formula (@thm:gmat-tutte-berge). From C4 you need the [[extreme-point|extreme points]] of a polyhedron, which we call corners (@prop:cvxs-extreme-active).
