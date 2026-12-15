---
title: "Hamiltonian cycles beyond Dirac"
---

In 1857 Hamilton sold a puzzle, the icosian game: find a round trip along the edges of a dodecahedron that visits each corner once. The left graph of @fig:ham-opening shows a solution. The right graph also comes from a solid with nine faces, but no round trip exists. Each edge of it joins a filled dot to a hollow dot, so a round trip must alternate between the two kinds. There are five filled dots and six hollow ones, so the trip cannot close.

::: figure fig:ham-opening {fig=d3-ham-opening width=0.8}
(a) The dodecahedron with a Hamiltonian cycle. (b) The Herschel graph, with 11 vertices and 18 edges. Each edge joins one of the 5 filled vertices to one of the 6 hollow vertices, so the graph has no Hamiltonian cycle.
:::

D1 proved Dirac's theorem: a graph on $n \ge 3$ vertices with all degrees at least $n/2$ is Hamiltonian. This chapter goes further in two directions. First, we find weaker conditions that still give a Hamiltonian cycle. These are Ore's condition on pairs of degrees, the closure of Bondy and Chvátal, Chvátal's condition on the degree sequence, and the theorem of Chvátal and Erdős. Second, we find ways to show that a graph has no Hamiltonian cycle: counts of components, toughness, a full case analysis for the Petersen graph, and Grinberg's formula for plane graphs. At the end we compute Hamiltonian cycles, exactly by a dynamic program and fast by a heuristic.

## Goals

After this chapter you can:

- prove that a graph is Hamiltonian by the conditions of Ore, Chvátal and Chvátal-Erdős, and by its closure;
- turn a statement about Hamiltonian cycles into one about Hamiltonian paths, and back;
- show that a graph has no Hamiltonian cycle by toughness, by a bipartite count, by a case analysis or by Grinberg's formula;
- find a Hamiltonian cycle of a graph on 20 vertices exactly in time $2^n n^2$, and of a large random graph by rotations.

## Prerequisites

From D1 you need [[hamiltonian-cycle|Hamiltonian cycles]], Dirac's theorem (@thm:dirac) with its picture @fig:dirac-rotation, @prop:conn-hamilton-components, [[independent-set|independent sets]], [[plane-graph|plane graphs]] with their faces and Euler's formula. From Chapter 1 you need the [[k-connected-graph|connectivity]] $\kappa(G)$, the fan lemma (@lem:kcon-fan) and Dirac's theorem on cycles (@prop:kcon-dirac-cycle).
