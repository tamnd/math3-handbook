---
title: Pigeonhole arguments at olympiad strength
---

Take the ten numbers 12, 23, 31, 38, 45, 57, 64, 71, 86 and 99. They have $2^{10} - 1 = 1023$ nonempty subsets, and @fig:php-opening sorts the subsets by their sums. The sums lie between 12 and 526, so 1023 subsets share at most 515 values, and many values are taken more than once. Any ten two-digit numbers have sums of subsets at most $90 + 91 + \dots + 99 = 945$. So two different subsets always have the same sum. This was Problem 1 of the olympiad of 1972, and the count is the whole proof.

::: figure fig:php-opening {fig=d11-php-opening}
The 1023 nonempty subsets of 12, 23, 31, 38, 45, 57, 64, 71, 86, 99, counted by their sums. Each bar stands at a sum, and its height is the number of subsets with that sum. Only 354 different sums occur, all at most 526, and 249 of them belong to two or more subsets.
:::

The principle itself is the one of D1 Chapter 4. If more objects than boxes go into the boxes, some box receives two objects. At olympiad strength the principle does not change. What changes is the choice of the objects and the boxes. A good choice is often hidden: the boxes are remainders, or pieces of a square, or the colours of the edges of a graph. Sometimes there are no boxes at all, only an average.

Section 1 recalls the principle and solves the subsets problem, with a program that runs the proof. Section 2 takes averages, around a circle, along a path on a board, and in a table of 21 girls and 21 boys. Section 3 cuts the plane into squares, and proves the lemma of Blichfeldt and the theorem of Minkowski on points with integer coordinates. Section 4 uses remainders, and proves the theorem of Erdős, Ginzburg and Ziv for small $n$. Section 5 colours numbers and edges, for the society of IMO 1978. Section 6 finds monotone patterns in sequences and in points of the plane.

## Goals

After this chapter you can:

- name the objects and the boxes of a pigeonhole argument, and count both;
- solve IMO 1972, Problem 1 and say why the same count fails for nine numbers;
- use averages around a circle, along a path and over the rows and columns of a table, as in IMO 2001, Problem 3;
- prove Blichfeldt's lemma and Minkowski's theorem by cutting the plane into unit squares;
- prove the Erdős-Ginzburg-Ziv theorem for $n = 2, 3, 4$, and use the same pairing for IMO 1985, Problem 4;
- solve IMO 1978, Problem 6 by colouring the edges of a complete graph;
- find cups and caps among points in the plane, and prove that five points in general position hold a convex quadrilateral.

## Prerequisites

You need the [[pigeonhole-principle|pigeonhole principle]] of F1 Chapter 10, and from D1 Chapter 4 the [[general-pigeonhole|general pigeonhole principle]] and the [[erdos-szekeres-theorem|Erdős-Szekeres theorem]]. Section 4 uses [[congruence|congruences]] and the [[residue-class|residue classes]] modulo $n$, from F1 Chapter 9. Section 5 uses the [[complete-graph|complete graph]], [[edge-coloring|edge colourings]], [[ramsey-number|Ramsey numbers]] and [[sum-free-set|sum-free sets]] from D1 Chapters 9, 13 and 14. Section 3 uses the area of a region in the plane.
