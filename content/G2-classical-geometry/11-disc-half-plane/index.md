---
title: The Poincaré disc and the half-plane
---

The hyperboloid of Chapter 10 holds the hyperbolic plane, but it lives in a space of three dimensions, and a drawing of it on paper bends its angles. Project it from the point $(0, 0, -1)$ to the plane $x_3 = 0$. The image is the open unit disc, and there the angles are true. The lines become arcs of circles that meet the boundary at right angles, and the tiles of @fig:pdh-opening are all congruent.

::: figure fig:pdh-opening {fig=g2-pdh-opening width=0.62}
The regular tiling $\{7, 3\}$ of the Poincaré disc: congruent heptagons, three at each vertex, out to five reflections from the central tile. Each side lies on a circle that meets the unit circle at right angles. The tiles look smaller near the edge, but each has the area $\pi / 3$.
:::

In the disc, the reflection in a line is an inversion in a circle. So we start with inversion, a map of the plane that sends circles to circles and keeps angles. The products of inversions are the maps $z \mapsto (az + b)/(cz + d)$ and their conjugates, and these maps carry the disc to a second model, the upper half-plane. There the isometries are the real matrices of determinant $1$.

With the two models we can measure lengths and areas. We prove that a line segment is the shortest curve between its ends and that the area of a triangle equals its defect, as Chapter 10 announced. Then we meet the curves that have no Euclidean cousin, the horocycles and the equidistant curves, and the regular tilings $\{p, q\}$. A Go program draws the tiling of @fig:pdh-opening by reflections and counts its tiles.

## Goals

After this chapter you can:

- invert points, lines and circles in a circle, and write each inversion as a formula in a complex variable;
- write each product of inversions and reflections as $z \mapsto (az + b)/(cz + d)$ or $z \mapsto (a\overline{z} + b)/(c\overline{z} + d)$;
- move points, lines and distances between the hyperboloid, the Poincaré disc and the half-plane;
- find the isometries of the disc and of the half-plane, and compute distances in both;
- compute lengths and areas, and prove that the area of a triangle is its defect;
- describe horocycles, equidistant curves and the regular tilings $\{p, q\}$, and build a tiling by computer.

## Prerequisites

From S23 you need the complex plane (@def:plane-complex-plane), the modulus (@def:plane-modulus), the conjugate (@def:cx-conjugate, @prop:cx-conj-rules) and circles as $|z - c| = r$ (@prop:plane-circle). From S16 you need tangents (@thm:cir-tangent-radius) and the power of a point (@def:cir-power, @prop:cir-power). From N1 you need $\cosh$ and $\sinh$ (@def:cosh, @def:sinh) and improper integrals (@def:improper-integral). From A3 you need generated subgroups (@def:cos-generated). From Chapter 2 you need similarities in complex form (@prop:ipl-complex-form), from Chapter 7 stereographic projection (@def:sph-stereographic), and from Chapter 9 the cross ratio (@def:pmap-cross-ratio). Chapter 10 is the base of the whole chapter: the hyperboloid model (@def:hyb-hyperboloid), its lines (@def:hyb-line), angles (@def:hyb-angle), isometries (@thm:hyb-isometries), ideal points (@def:hyb-ideal-point) and the defect (@def:hyb-defect).
