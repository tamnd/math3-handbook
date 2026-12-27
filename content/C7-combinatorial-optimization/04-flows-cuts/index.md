---
title: Flows and cuts
---

On the map of the eight towns each road now carries a number of trucks per minute. How many trucks per minute can leave A and arrive at F? Nine trucks fit onto the roads at A, and five fit onto the roads at F. But only three arrive. @fig:fcut-opening shows why: every way from A to F uses one of the roads CD, CF and DE, and each of them carries one truck.

::: figure fig:fcut-opening {fig=c7-fcut-opening width=0.8}
The map with capacities. The number on a road is the number of trucks per minute that it carries in each direction. The dashed curve goes around the towns D, F and G. It crosses only the three thick roads CD, CF and DE, and together they carry 3 trucks. So no more than 3 trucks per minute can enter the three towns.
:::

A flow and a cut are two sides of one linear program. D12 showed how to find them. This chapter asks for more: faster algorithms, flows of the smallest cost, and the smallest cuts between all pairs of towns at once. Each answer comes with a certificate that a separate program can check.

Section 4.1 finds the smallest cuts of the map by hand, and sees that a tree can store them. Section 4.2 writes the flow as a linear program, reads its dual as a cut with fractions, and splits a flow into paths and cycles. Section 4.3 gives the algorithm of push and relabel, which works without paths. Section 4.4 adds costs and finds the prices that prove a flow to be cheapest. Sections 4.5 and 4.6 give two algorithms for such flows. The first one uses shortest paths, and the second one uses cycles with the smallest mean. Section 4.7 builds the tree of all smallest cuts. Section 4.8 finds the smallest cut of all, once without any flow and once with random choices. Section 4.9 counts the steps of the programs.

## Goals

After this chapter you can:

- write the flow problem and its dual, and turn a fractional cut into a cut that is not more expensive;
- split a flow into at most $m$ paths and cycles;
- run push and relabel by hand, and prove the bound $O(n^2 m)$;
- prove with prices that a flow has the smallest cost, or improve it along a negative cycle;
- find cheapest flows with successive shortest paths and with minimum mean cycles, and say which bound holds for each;
- build a tree with $n - 1$ flow computations that shows a smallest cut between each two vertices;
- find the smallest cut of a graph without a flow, and bound the number of the smallest cuts.

## Prerequisites

From D12 you need [[flow-network|flow networks]], the [[residual-network|residual network]] (@def:flw-residual), the theorem on the largest flow and the smallest cut (@thm:flw-max-flow-min-cut) and integral flows (@thm:flw-integrality). From Chapter 2 you need duality for all forms (@prop:pldy-duality). From Chapter 3 you need feasible potentials and reduced costs (@def:spst-potential), and the smallest mean of a cycle (@def:spst-mean-cycle). From D1 you need the algorithm of Dijkstra (@alg:dijkstra).
