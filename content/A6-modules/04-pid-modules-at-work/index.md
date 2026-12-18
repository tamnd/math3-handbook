---
title: The structure theorem at work
---

A4 proved that every finitely generated module over a principal ideal domain is a direct sum of cyclic modules, and that the Smith normal form finds the summands. This chapter uses the theorem. It puts integer and polynomial matrices into Smith normal form by hand, reads abelian groups off lists of relations, and introduces the Hermite normal form, which uses only row moves and describes a subgroup of $\mathbb{Z}^n$. It solves linear systems in integers. It attaches to every graph a finite abelian group, the critical group, whose order is the determinant of the reduced Laplacian and which a game of chips on the vertices makes concrete. It finds the rational and Jordan forms of matrices, and the solutions of linear recurrences and of linear differential equations, from the same theorem over $k[x]$. The last section shows where the theorem stops. The Go package of the chapter computes Hermite forms, integer solutions and critical groups, and its tests check the main computations of the chapter. @fig:pidm-opening shows the first computation of the chapter: six elementary moves take $\operatorname{diag}(2, 4, 6)$ to its Smith normal form.

::: figure fig:pidm-opening {fig=a6-pidm-opening width=0.95}
The six moves that take $\operatorname{diag}(2, 4, 6)$ to its Smith normal form $\operatorname{diag}(2, 2, 12)$. Each arrow is labelled by its move: a move on rows multiplies on the left, a move on columns on the right. The gcd of the $2 \times 2$ minors is $4$ before and after, and the determinant changes only in sign.
:::

## Goals

After this chapter you can:

- put an integer or a polynomial matrix into Smith normal form by hand, record $P$ and $Q$, and check the result by minors;
- find the abelian group given by generators and relations, and count the abelian groups of a given order and their elements of each order;
- compute the Hermite normal form of an integer matrix, decide whether two matrices span the same subgroup of $\mathbb{Z}^n$, and find all integer solutions of $Ax = b$;
- compute the critical group of a graph, play chip firing, and test whether a configuration is recurrent;
- read the rational and the Jordan form of a matrix from the Smith normal form of $xI - A$, and decide whether two matrices are similar;
- solve linear recurrences and linear differential equations with repeated roots;
- give modules that are not direct sums of cyclic modules.

## Prerequisites

From A4, Chapter 9 you need the [[smith-normal-form|Smith normal form]] (@thm:snf-smith, @alg:snf-smith), its check by minors (@prop:snf-minors), the structure theorem (@thm:snf-structure) and the subgroups of $\mathbb{Z}^2$ (@prop:snf-sublattice-count). From A4, Chapter 10 you need the [[module-of-operator|module of an operator]], the [[invariant-factors|invariant factors]] and the rational and Jordan forms (@thm:canf-rational, @thm:canf-jordan, @thm:canf-similarity). From A3, Chapter 8 you need finitely generated abelian groups and the index of a subgroup as a determinant (@prop:fab-index-det). From A1 you need the [[graph-laplacian|Laplacian of a graph]] (@def:graph-laplacian), linear recurrences (@prop:eig-recurrence) and the [[matrix-exponential|matrix exponential]] (@thm:linear-ode), and from A2 the primary decomposition (@thm:minp-primary-decomposition) and the functions of a Jordan block (@prop:jor-power). From Chapter 3 you need projective modules and the ideal $(2, 1 + \sqrt{-5})$ (@thm:proj-ideal-not-free).
