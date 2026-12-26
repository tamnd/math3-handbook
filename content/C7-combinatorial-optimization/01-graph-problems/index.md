---
title: Graph problems and what a good algorithm is
---

@fig:gopt-opening shows eight towns and twelve roads. Which way from A to G is the shortest? Which roads connect all the towns for the least money? What is the shortest trip that visits each town once and comes home? You can start with a pencil, because each question has only finitely many candidates.

::: figure fig:gopt-opening {fig=c7-gopt-opening width=0.8}
Eight towns and twelve roads. The number at a road is its length in kilometers. The picture is on a grid, and each length is the sum of the horizontal and the vertical distance of the two ends.
:::

The number of the candidates is the difficulty. For eight towns there are 2520 round trips, and for thirty towns there are more than $10^{30}$. No computer tries them all. For some questions there is a much faster method, for others nobody knows one, and the two kinds look alike on the map.

Section 1.1 asks five questions about the map. Section 1.2 gives them a common form, and Section 1.3 says what a good algorithm is. In Section 1.4 the answer "no" gets a certificate. Section 1.5 turns the value of the best solution into the solution itself. Section 1.6 asks how near to the best an answer is when the best is unknown. Section 1.7 solves one problem with a routine for another one. Section 1.8 comes as close to the best as you want, for one problem. Section 1.9 gives the five questions to a program.

## Goals

After this chapter you can:

- write a question as a ground set, a family of feasible sets and costs, and say what its size is;
- tell polynomial from strongly polynomial algorithms, and watch the length of the numbers in a run;
- give a short certificate for the answer "no" of a bipartite matching problem and of a system of inequalities;
- find an optimal solution when a routine gives only the optimal value;
- prove that a vertex cover from a maximal matching has at most twice the smallest size;
- replace a problem by another one, and carry the solutions in both directions;
- come within a chosen percentage of the best value in the knapsack problem;
- test an algorithm against complete search on small instances.

## Prerequisites

You need shortest paths, minimum spanning trees and matchings from D1 (@alg:dijkstra, @alg:kruskal, @def:matching). From D12 you need [[polynomial-time|polynomial time]] (@def:npc-class-p), the classes NP and coNP with their [[proof-certificate|certificates]] (@def:npc-verifier, @def:npc-class-np), and the knapsack problem (@def:dyp-knapsack). Determinants and Cramer's rule come from A1 (@cor:cramer), and the lemma of Farkas comes from C4 (@cor:cvxs-farkas-inequalities).
