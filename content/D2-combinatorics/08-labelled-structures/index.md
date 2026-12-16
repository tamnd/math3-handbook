---
title: Labelled structures and the exponential formula
---

A graph on the vertices 1, 2, 3, 4 is a set of connected graphs, one on each part of a split of the labels. Of the 64 graphs on these four labels, 38 are connected, and @fig:lbl-opening draws them all. The number 38 needs no list. The exponential generating function of all graphs is easy to write, and its logarithm is the exponential generating function of the connected graphs.

::: figure fig:lbl-opening {fig=d2-lbl-opening width=1.0}
The 38 connected graphs on the labels 1 to 4, with vertex 1 at the top left and the labels in the order of the clock. They are grouped by shape, and each shape has its own colour: 12 paths, 4 stars, 3 cycles, 12 triangles with a tail, 6 cycles with a chord and 1 complete graph.
:::

This chapter builds the dictionary of Chapter 7 again for labelled objects. The product of two labelled objects shares out the labels, and its operation is the product of exponential generating functions that D1 found. The set construction becomes the exponential, and the cycle construction the logarithm, with none of the corrections that Chapter 7 needed for repeated objects. The exponential formula then says that an object made of connected parts has the series $\exp C(x)$.

With the dictionary, the permutations, set partitions, involutions, derangements, rooted labelled trees and maps of a finite set each have a series of one line. The Stirling numbers of both kinds come from one bivariate series, and Dobiński's formula for the Bell numbers, which D1 left as an exercise, follows. The chapter ends with the alternating permutations, whose series is $\sec x + \tan x$, as D. André found in 1879.

## Goals

After this chapter you can:

- describe a labelled class by the labelled product and the constructions sequence, set and cycle, and write its exponential generating function;
- use the exponential formula to pass between a class and its connected objects, and count the connected labelled graphs;
- count permutations by their cycle lengths and set partitions by their block sizes, and use the bivariate series of the Stirling numbers;
- prove Dobiński's formula for the Bell numbers;
- write the equation $T = x \exp T$ of the rooted labelled trees, and count the maps of a finite set into itself by their cycles of trees;
- count the alternating permutations by the boustrophedon, and prove André's theorem.

## Prerequisites

From D1 you need the [[exponential-generating-function|exponential generating functions]] and their product (Chapter 7), the [[stirling-second-kind|Stirling numbers]] of both kinds, the [[bell-number|Bell numbers]] and the [[cycle-decomposition|cycle decomposition]] of a permutation (Chapter 8). You also need [[connected-graph|connected graphs]] (Chapter 10) and [[rooted-tree|rooted trees]] with Cayley's formula (Chapter 11). From Chapter 7 you need the [[combinatorial-class|combinatorial classes]], the constructions and the formal exponential and logarithm of @lem:smb-exp-log.
