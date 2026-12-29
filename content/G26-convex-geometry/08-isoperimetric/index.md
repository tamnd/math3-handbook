---
title: The isoperimetric inequality and symmetrization
---

A rope of length $L$ closes a region of area $A$ in the plane. Then $L^2 \ge 4\pi A$, and only the circle gives equality (@fig:isym-dido). In space a body of volume $V$ with surface area $S$ has $S^3 \ge 36\pi V^2$, and only the ball gives equality. These are the isoperimetric inequalities. The volume G3 proves the plane case for curves. This chapter proves the inequality in $\mathbb{R}^n$ for all convex bodies, and then for compact sets.

::: figure fig:isym-dido {fig=g26-isym-dido width=0.9}
Four closed curves of length $1$: a rectangle with the sides $0.4$ and $0.1$, a square, a regular hexagon and a circle. The numbers are the areas inside, $0.0400$, $0.0625$, $0.0722$ and $0.0796$.
:::

The surface area of a convex body is the number $S(K) = nV(K[n-1], B)$ of Chapter 6. We first show that it is the area of the boundary in three senses: the sum of the areas of the facets of a polytope, the Minkowski content, and the Hausdorff measure of the boundary. Then the inequality follows from Minkowski's first inequality in two lines. A second proof uses Steiner symmetrization. Each symmetrization keeps the volume and does not increase the surface area, and a suitable sequence of them moves each body to a ball.

The same tools give the isodiametric inequality, which compares the volume with the diameter, and Urysohn's inequality, which compares it with the mean width. In the plane, Bonnesen's inequality bounds the difference of the circumradius and the inradius by $L^2 - 4\pi A$. For polytopes with given facet normals, Lindelöf's theorem finds the best polytope: it is the one whose facets all touch a ball. The last section states the sharp result of Fusco, Maggi and Pratelli for sets near a ball.

## Goals

After this chapter you can:

- compute the surface area of polytopes, cylinders and other bodies, and connect it with the Minkowski content and the Hausdorff measure of the boundary;
- prove the isoperimetric inequality for convex bodies and for compact sets, and find its case of equality;
- compute Steiner symmetrals and prove their properties, and show that symmetrizations bring a body to a ball;
- prove the isodiametric inequality and Urysohn's inequality, and compare the bounds for triangles and tetrahedra;
- prove Bonnesen's inequality for plane convex bodies;
- find the polytope with given facet normals and least surface area for its volume;
- state the quantitative isoperimetric inequality and compute the Fraenkel asymmetry of simple sets.

## Prerequisites

From Chapter 1 you need the nearest point, the supporting hyperplanes and the hull of a compact set (@prop:cvxh-nearest, @thm:cvxh-support, @cor:cvxh-hull-compact). From Chapter 2 you need the width, the support function, the distance of bodies, the selection theorem of Blaschke, the continuity of the volume and approximation by polytopes (@def:cbod-width, @thm:cbod-support, @prop:cbod-metric, @thm:cbod-blaschke, @prop:cbod-volume, @thm:cbod-polytopes). From Chapter 3 you need facets and the theorem of Minkowski and Weyl (@thm:pltp-facets, @thm:pltp-main). From Chapter 5 you need the Minkowski content and the Brunn-Minkowski inequality with its case of equality (@def:brmk-content, @prop:brmk-content, @thm:brmk-compact, @thm:brmk-equality). From Chapter 6 you need the rules for mixed volumes, Minkowski's first inequality and Steiner's formula (@thm:mixv-rules, @lem:mixv-first-variation, @thm:mixv-first, @thm:mixv-steiner, @def:mixv-quermassintegral).

From N6 you need the Hausdorff measure (@def:haus-measure, @thm:haus-properties, @prop:haus-lipschitz), rotations of Lebesgue measure (@prop:cvar-rotation) and the theorem of Tonelli (@thm:fub-tonelli). One exercise uses the density of the trigonometric polynomials from N3 (@cor:sw-trigonometric) and Green's theorem from N2 (@thm:green-elementary).

Throughout the chapter $n \ge 2$. For $n = 1$ a convex body is a segment or a point, its boundary has at most two points, and there is nothing to compare.
