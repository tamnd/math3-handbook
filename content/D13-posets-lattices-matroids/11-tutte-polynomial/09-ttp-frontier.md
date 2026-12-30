---
title: How hard, how strong
---

## Hard points and easy points

The sum @eq:ttp-tutte has $2^{\lvert E \rvert}$ terms, and the recursion of @thm:ttp-recursion can need as many steps. Some values are easy all the same: $T(G; 1, 1)$ is a determinant by the matrix-tree theorem, and on the hyperbola $(x - 1)(y - 1) = 1$ the polynomial is a simple product (@exr:ttp-hyperbola). Jaeger, Vertigan and Welsh proved in 1990 that for graphs these are nearly all the easy points [@jaegervertiganwelsh1990]. The value of $T(G)$ at a point $(x, y)$ is #P-hard except on this hyperbola and at the eight points
$$ (1, 1), \ (-1, -1), \ (0, -1), \ (-1, 0), \ (i, -i), \ (-i, i), \ (j, j^2), \ (j^2, j) , $$
where $i^2 = -1$ and $j = e^{2 \pi i / 3}$. Here #P-hard means that a fast method for these values would give a fast method for each counting problem of the class #P. For example, $P(G, 3) = \pm 3^{c} \, T(G; -2, 0)$ by @eq:ttp-chromatic, and $(-2, 0)$ is not an exceptional point, so counting the colorings with three colors is #P-hard. The survey [@ellismonaghanmerino2011] adds that at the exceptional points the value takes polynomial time. The point $(-1, -1)$ is the subject of @exr:ttp-bicycle.

## Knots and physics

The Jones polynomial is an invariant of knots and links in space. The same paper shows that it is #P-hard to compute for alternating links, as a special case of its results on $T$ [@jaegervertiganwelsh1990]. In physics, the Potts model gives each vertex of a graph one state from a fixed finite set. At zero temperature its antiferromagnetic form is described by the chromatic polynomial, and physicists study the complex zeros of this polynomial for that reason [@ellismonaghanmerino2011].

## In this volume and beyond

The next two chapters of this volume start from the characteristic polynomial, the value of $T$ on the line $y = 0$. Chapter 12 finds it for an arrangement of hyperplanes. Chapter 13 shows that it counts the regions of the arrangement, and for the arrangement of a graph the regions are the acyclic orientations, the value $T(G; 2, 0)$ of @prop:ttp-acyclic. D5, the volume on codes, treats weight enumerators and the MacWilliams identity in the form that coding theory uses.
