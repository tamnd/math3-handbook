---
title: Projective maps, the cross ratio and the fundamental theorem
---

Take a photograph of a tiled floor, as in @fig:pmap-opening. The square tiles become four-sided figures of different sizes, and no length or angle of the floor survives. Lines stay lines, though, and a point on a line stays on that line. One map of the projective plane carries the floor onto the photograph. It is fixed by the images of four corners, so four points in the photograph are enough to recover the whole floor.

::: figure fig:pmap-opening {fig=g2-pmap-opening width=0.9}
A photograph of a floor of $4 \times 3$ square tiles, and the floor itself. One projective map carries the floor onto the photograph. It is fixed by the four corners, and it maps the shaded tile onto the shaded tile.
:::

This chapter studies these maps. They come from invertible matrices, and they form the projective linear group. Four points in general position fix a map of the plane, and over the real numbers every bijection that keeps lines is such a map. Lengths and ratios of lengths are lost, but one number of four points on a line survives: the cross ratio. With it we compare points on different lines, and we build the conics from lines. The last section proves Pascal's theorem on six points of a conic, and its dual, Brianchon's theorem.

## Goals

After this chapter you can:

- find the matrix of the projective map that sends four given points to four given points;
- explain why a matrix and its nonzero multiples give the same map, and describe $\mathrm{PGL}_3(F)$;
- state and use the fundamental theorem for bijections of $\mathbb{RP}^2$ that keep lines;
- compute a cross ratio, list its six values under permutation, and build the fourth harmonic point with a ruler;
- write a projective map between two lines as a product of perspectivities;
- bring a real conic with a point to the normal form $xz = y^2$, and parametrize it by a line;
- find the polar of a point, and prove the theorems of Pascal and Brianchon;
- rectify a photographed plane by program, and test Pascal's theorem on every hexagon of a small conic.

## Prerequisites

From Chapter 8 you need the projective plane $\mathbf{P}^2(F)$, homogeneous coordinates, the join and meet by cross products (@thm:rpp-join-meet), affine charts (@def:rpp-affine-chart) and duality (@sec:rpp-duality). From Chapter 5 you need affine maps and the fundamental theorem of affine geometry (@thm:afg-fundamental). From A2 you need quadratic forms and Sylvester's law of inertia (@thm:form-sylvester). From A3 you need group actions (@def:act-action) and the first isomorphism theorem (@thm:hom-first-isomorphism).
