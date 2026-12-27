---
title: Semidefinite programming and the Goemans-Williamson algorithm
---

Five people sit around a table, and each of them dislikes both neighbors. The host puts them into two rooms and wants to separate as many of the five bad pairs as possible. Four pairs are possible: go around and send the people to the rooms A, B, A, B, A. Only the last and the first person stay together. Five pairs are not possible, because the rooms would have to alternate around a circle with five places.

This small question is a hard problem in disguise. For a large graph, nobody knows a fast method that finds the largest cut. @fig:sdpr-opening shows the idea of this chapter. Give each person an arrow instead of a room, and let people who dislike each other point in directions that differ as much as possible.

::: figure fig:sdpr-opening {fig=c7-sdpr-opening width=0.98}
(a) Five people in a circle and a best split into two rooms, circles and squares. The four solid lines are separated pairs, and the dashed line is the pair that stays together. (b) The same people as unit vectors in the plane. Neighbors have an angle of 144 degrees. The thin line through the center splits the people into two groups and separates four of the five pairs.
:::

Arrows are easier than rooms. Rooms are a choice between two signs, but for arrows the best arrangement is the solution of a semidefinite program, and such programs are solved fast. Its value is an upper bound for every split. Then we must come back from arrows to rooms. For this we draw a line through the center at random. In more dimensions the line is a plane.

In 1994 Goemans and Williamson found out how little this costs. The random plane gives in the mean more than 0.878 times the upper bound, for each graph and for all weights that are not negative. Before them, no method was known with a better constant than $\frac12$, which a coin reaches too.

The same idea works for other problems. We use it for quadratic forms, for clauses with two literals, and for graphs that have a coloring with three colors which we do not know.

## Goals

After this chapter you can:

- write the largest cut of a graph as a program over vectors, and read its dual;
- compute the probability that a random plane separates two vectors;
- prove the ratio of Goemans and Williamson and compute its constant;
- find the exact value of the program for cycles and for graphs with many symmetries;
- turn an inexact answer of a solver into a correct solution and into a correct bound;
- show that some optimal solution has few dimensions;
- use the rounding for quadratic forms, for clauses and for colorings;
- run a small solver whose bound you can check with exact fractions.

## Prerequisites

From Chapter 1 you need the ratio of an algorithm (@def:gopt-ratio) and relaxations (@def:gopt-relaxation), and from Chapter 10 the problem of the satisfied clauses (@def:lpro-max-sat). From C4 you need [[semidefinite-program|semidefinite programs]] and their duality (@def:ipm-sdp, @thm:ipm-sdp-duality). From A1 you need [[positive-semidefinite]] matrices (@def:positive-semidefinite), the spectral theorem (@thm:spectral-real) and the [[graph-laplacian|Laplacian]] of a graph (@def:graph-laplacian). From D1 you need [[coloring|colorings]] (@def:coloring). From P1 you need the [[expected-value|expected value]] (@thm:linearity-expectation) and the [[standard-normal-distribution]] (@def:normal-law).
