---
title: The travelling salesman problem
---

A driver brings mail to eight towns and wants to be home for dinner. She starts in A and always goes to the nearest town that she has not seen. This gives a round trip of 42 km. Her colleague plays with the map in the evening and finds one of 38 km. Both are in @fig:trsp-opening. Is there one of 37 km? She could try all 2520 round trips. For eighty towns nobody can do that.

::: figure fig:trsp-opening {fig=c7-trsp-opening width=0.98}
The road map with the eight towns A to H and the lengths of the roads in kilometers. (a) The thick line is the round trip A, B, E, D, G, F, C, H, A of 42 km. The way from C to H uses the roads CB and BH, so it goes through B a second time. (b) The round trip A, B, C, F, G, D, E, H, A of 38 km.
:::

This is the travelling salesman problem, the most famous problem of this volume. It is NP-hard, so we do not expect a fast algorithm that always finds the shortest tour. Two things are possible, and this chapter does both of them.

The first one is a promise. An algorithm of 1976 finds a tour that is never longer than one and a half times the shortest one. It uses three tools that you have: a cheapest spanning tree, a cheapest perfect matching, and an Euler circuit. For more than forty years nobody could prove a better number for all distances.

The second one is a proof for one map. We look for a number, a lower bound, and a tour whose length is this number. Then the tour is the best one, and everybody can check it. Such bounds come from a linear program with one inequality for each set of towns, or from spanning trees with prices on the towns. Both ways lead to the same bound.

The two things meet in the milestone of this volume. The tour of the algorithm of 1976 costs at most $\frac32 - \frac1n$ times the value of the linear program. The proof puts one point into two polyhedra: the polytope of the spanning trees of Chapter 3 and the polyhedron of the $T$-joins of Chapter 6.

## Goals

After this chapter you can:

- explain why no good promise is possible when a detour can be cheaper than the direct way;
- find a tour from a spanning tree, and improve it with a matching on the vertices of odd degree;
- write the linear program with the cut inequalities, and find a violated one with a smallest cut;
- prove that the tour costs at most $\frac32 - \frac1n$ times the value of this program;
- compute the bound of Held and Karp with spanning trees and prices, and show why it is the same number;
- draw examples where the program or the algorithm is as bad as we know;
- find a path between two given towns, and a tour when the costs depend on the direction;
- say what is known below $\frac32$, and prove with a computer that a tour of 40 towns is the best one.

## Prerequisites

From this volume you need ratios and relaxations (@def:gopt-ratio, @def:gopt-relaxation), closed walks and tours (@prop:gopt-metric-closure), the separation of inequalities (@def:pldy-separation-problem) and the smallest cut of a graph (@thm:fcut-stoer-wagner). The milestone uses the spanning tree polytope (@thm:spst-tree-polytope), cheapest perfect matchings and $T$-joins (@thm:wmat-edmonds-weighted, @thm:wmat-t-join) and the $T$-join polyhedron (@thm:mpol-t-join). Section 12.6 uses prices for equations (@thm:tuni-geoffrion). From D1 you need Euler's theorem (@thm:euler-trail), and from D12 [[np-hard]] problems (@thm:ckl-hamiltonian).
