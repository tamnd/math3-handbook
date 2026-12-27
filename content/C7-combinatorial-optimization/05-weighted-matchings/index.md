---
title: Matchings and Edmonds' algorithm
---

Eight friends live in the eight towns of our map. Each of them gets a partner, and the two partners of a pair want to meet. All pairs together shall drive as little as possible. @fig:wmat-opening shows four pairs with 18 km. Is there a better choice? A list of all pairings would answer this, and it has 105 rows. The gray shapes in the figure answer it too, and you can check them in one minute.

::: figure fig:wmat-opening {fig=c7-wmat-opening width=0.8}
The map with four pairs, drawn thick, and a circle around each town. Distances on the map are measured along the two axes, so a circle is a square that stands on a corner. The circles around A and F have the radius 3, and the six others have the radius 2. No two of them overlap, and the sum of the radii is 18.
:::

A road that joins two towns must leave both circles, so it is at least as long as the sum of the two radii. The four roads of a pairing leave all eight circles. So no pairing drives less than 18 km.

Such a proof is a solution of a dual linear program. In this chapter we look for the shortest pairing and for the circles together. We shall see that circles are sometimes not enough. Then a set of towns with an odd number of members gets a moat around it. Jack Edmonds found in 1965 that circles and moats together always give a proof, and that a fast algorithm finds them.

Section 5.1 studies the eight towns. Section 5.2 treats graphs with two sides, where each person gets a job, and prices take the place of the circles. Section 5.3 looks again at the blossom algorithm for a largest matching, and counts its steps. Section 5.4 finds the moats. Sections 5.5 and 5.6 have the algorithm of Edmonds and the proof that it works. Section 5.7 solves two related problems with it. In Section 5.8 a postman walks through all streets of a town and wants to walk as few streets twice as possible. Section 5.9 runs the programs.

## Goals

After this chapter you can:

- prove with circles, prices or moats that a perfect matching is a cheapest one;
- solve an assignment problem by hand with the Hungarian method, and say why it stops;
- count the steps of the blossom algorithm for a largest matching;
- run the algorithm of Edmonds on a small graph: grow trees, change the dual solution, shrink and expand blossoms;
- prove that the algorithm finds a cheapest perfect matching or shows that there is none;
- turn questions on heaviest matchings, edge covers, T-joins and the walk of a postman into questions on perfect matchings.

## Prerequisites

From D1 you need [[matching|matchings]] (@def:matching), [[perfect-matching|perfect matchings]] (@def:perfect-matching) and closed walks through all edges (@thm:euler-trail). From D3 you need the blossom algorithm (@alg:gmat-blossom) with its alternating trees. From D12 you need shortest paths between all pairs of vertices (@thm:gra-floyd-warshall). From Chapter 1 you need reductions (@prop:gopt-matching-transform), and from Chapter 2 the dual of a linear program (@prop:pldy-duality).
