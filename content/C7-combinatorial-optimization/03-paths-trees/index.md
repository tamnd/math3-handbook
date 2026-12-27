---
title: Shortest paths and spanning trees
---

Build the map of the eight towns from string. Each town is a knot, and each road is a piece of string with the length of the road, in centimeters. Hold the knot A in one hand and the knot G in the other, and pull until the net does not give any more. How far apart are your hands? @fig:spst-opening shows the answer: 15 centimeters, the length of a shortest way from A to G. The strings that are tight show the way itself.

::: figure fig:spst-opening {fig=c7-spst-opening width=0.95}
The map as a net of strings. The vertical position of a knot is its depth in centimeters, and the horizontal position has no meaning. The thick solid strings are tight, and the thin dashed ones are slack. Left: the knot A is fixed, and all other knots hang down from it. Right: A and G are pulled apart to the difference 15, and each other knot sits as high as its strings allow. The strings AC, CD and DG are tight in both pictures.
:::

The net solves two problems at once. The tight strings are a shortest way. The depths of the knots prove that no way is shorter, since each string can bridge only its own length. This is linear programming duality in your hands. The chapter finds such a second problem for paths, cycles, trees and trees with a direction. Each time an algorithm gives the solution and the proof together.

Section 3.1 makes the argument with the strings exact. Section 3.2 turns the depths into potentials. They prove that a path is shortest, and they guide a search. Section 3.3 reads the same number as a packing of cuts. Section 3.4 finds a cycle with the smallest mean cost. Section 3.5 finds the inequalities of the spanning tree polytope, and the dual solution comes from the run of Kruskal's algorithm. Section 3.6 studies a weaker relaxation and measures how much it loses. Sections 3.7 and 3.8 give the edges a direction: a cheapest arborescence, and several of them without a common arc. Section 3.9 checks all certificates by separate programs.

## Goals

After this chapter you can:

- prove with a feasible potential, or with a packing of cuts, that a path is shortest;
- guide the search of Dijkstra with a guess of the remaining distance, and say which vertices it saves;
- find a cycle with the smallest mean cost with the formula of Karp;
- write down the spanning tree polytope, and read a dual solution from Kruskal's algorithm;
- compare the relaxation with cuts and the relaxation with partitions, and use the factor $2(1 - 1/n)$;
- find a cheapest arborescence by contraction, together with a packing of cuts that proves it;
- decide with a count of arcs if a digraph has $k$ arborescences without a common arc.

## Prerequisites

From D1 you need the algorithms of Dijkstra (@alg:dijkstra) and Kruskal (@alg:kruskal) and facts on [[spanning-tree|spanning trees]]. From D12 you need [[directed-graph|directed graphs]] with weights, the algorithm of Bellman and Ford (@thm:gra-bellman-ford) and the change of the weights by Johnson (@prop:gra-johnson). From Chapter 2 you need incidence vectors (@def:pldy-incidence-vector), duality for all forms (@prop:pldy-duality) and complementary slackness (@prop:pldy-slackness).
