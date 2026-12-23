---
title: "CAT(0) spaces and the groups that act on them"
---

Three cities lie on a sphere, one at the pole and two on the equator, a quarter of the equator apart. All three distances are equal. Now go from the pole to the middle of the opposite side. On the sphere this way is longer than in a plane triangle with the same sides. In a tree it is shorter (@fig:catz-opening).

::: figure fig:catz-opening {fig=g17-catz-opening width=1.0}
Three triangles with equal sides (top), and the triangle in the plane with the same sides (bottom). The coloured line goes from a corner to the midpoint $m$ of the opposite side. In a tree with sides $2$ its length is $1$ instead of $1.732$. In the plane there is no difference. On the unit sphere with sides $\frac\pi2$ the length is $1.571$ instead of $1.360$.
:::

In this chapter a space has nonpositive curvature if no triangle in it is thicker than the plane triangle with the same sides. This condition uses only distances, so it makes sense for trees and for complexes made of polygons. A group that acts on such a space inherits a lot: finite subgroups fix points, elements of infinite order move along lines, and commuting elements produce flat planes.

## Goals

After this chapter you can:

- decide for examples whether a space is CAT(0), with one inequality for midpoints;
- find the centre of a bounded set and use it to find fixed points;
- test a complex of triangles or squares by the lengths of loops in its links;
- describe how an isometry moves the points of a CAT(0) space;
- read off flat subspaces from commuting elements;
- show that a group acts geometrically on no CAT(0) space.

## Prerequisites

From Chapter 1 you need geodesic spaces (@def:wmet-geodesic-space), word metrics, and the Heisenberg and Baumslag-Solitar groups (@prop:wmet-heisenberg-centre, @prop:wmet-bs-normal). From Chapter 2 you need geometric actions (@def:qiso-geometric-action), the Švarc-Milnor lemma (@thm:qiso-svarc-milnor) and the law of cosines of the hyperbolic plane (@prop:qiso-hyperbolic). Section 9.4 uses covering spaces (@thm:covr-universal), and Section 9.7 finitely generated abelian groups (@thm:fab-structure).

All spaces are not empty. A geodesic is an isometric map $c \colon [0, L] \to X$, and $[x, y]$ is a geodesic from $x$ to $y$, or its image. The point of $[x, y]$ at the distance $t\,d(x, y)$ from $x$ is the point at the fraction $t$, and $t = \frac12$ gives the midpoint. A geodesic line is an isometric map $c \colon \mathbb{R} \to X$. $E^n$ is $\mathbb{R}^n$ with the usual distance, and $|v|$ is the length of a vector. $B(x, r)$ is a closed ball. All group actions are actions by isometries.
