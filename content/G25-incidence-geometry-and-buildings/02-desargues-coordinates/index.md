---
title: Desargues, Pappus and coordinates from a division ring
---

Take a ruler and a sheet of paper, and mark two points on a line as $0$ and $1$. With straight lines and parallels you can add and multiply the points of the line. The drawing uses a helping point, and on paper the result does not depend on it. In Moulton's plane it does, as @fig:dsrg-sum shows. So what must a plane satisfy, if its points are to behave like numbers?

::: figure fig:dsrg-sum {fig=g25-dsrg-sum width=0.95}
The sum of $A$ and $B$ on the $y$-axis with two helping points $P$ and $P'$. Left: on paper both give the same point $S$. Right: in Moulton's plane the lines from $P'$ bend at the $x$-axis, and $P'$ gives another point $S'$.
:::

The answer is the figure of Desargues. If it always closes, then the numbers are there, and the plane is the plane over a division ring. If the figure of Pappus always closes, then these numbers also commute. This chapter proves both statements from the axioms, and it proves that Pappus gives Desargues. G2 stated these theorems and used them. Here you see why they hold.

The tool is the central collineation of Chapter 1. A figure of Desargues that closes and a map with a centre and an axis are two views of one thing. So we can replace drawings by groups of maps, and these groups contain the numbers.

## Goals

After this chapter you can:

- join points and intersect lines in the plane over a division ring, with each scalar on its correct side;
- prove that a plane has all possible central collineations for one centre and one axis exactly when the figures of Desargues for them close;
- build a division ring from the translations of a plane, and prove that the plane is $\mathbf{P}^2(D)$;
- add and multiply two points of a line by drawing, and read the laws of the ring from the figures;
- prove that each Pappian plane is Desarguesian, with all special positions of the triangles;
- translate between figures and laws: Pappus and $ab = ba$, Fano's axiom and $2 \ne 0$, duality and the opposite ring.

## Prerequisites

From Chapter 1 the chapter uses central collineations (@def:plax-central, @prop:plax-determined), the axis and the centre (@thm:plax-axis-centre), and the group of the [[elation|elations]] with one axis (@thm:plax-elation-group). From G2 it uses the statements on Desargues and Pappus in @sec:rpp-desargues-pappus. From A6 it uses modules and bases over a [[division-ring|division ring]] (@thm:lmod-ibn-division), and the theorem that a finite division ring is a field (@thm:csa-little-wedderburn). The quaternions $\mathbb{H}$ are the main example of a ring that is not commutative. You need only $i^2 = j^2 = k^2 = -1$ and $ij = k = -ji$.
