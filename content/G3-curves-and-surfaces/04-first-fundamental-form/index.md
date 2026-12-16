---
title: "The first fundamental form: lengths, angles and area"
---

An ant on a surface can measure the lengths of curves, the angles at which curves meet and the areas of regions, without leaving the surface. All these measurements come from one object, the inner product of $\mathbb{R}^3$ restricted to each tangent plane. In a chart it is a symmetric $2 \times 2$ matrix of functions with the entries $E$, $F$, $G$, the first fundamental form. @fig:ffm-opening shows the grid of meridians and parallels on the sphere and its image on Mercator's chart, which keeps all angles but not lengths.

::: figure fig:ffm-opening {fig=g3-ffm-opening width=1.0}
Left: meridians and parallels every $15^\circ$ on the sphere, and a loxodrome, a path of fixed compass course. Right: their images on Mercator's chart, where the loxodrome is a straight line and the grid cells grow toward the poles.
:::

The chapter computes the first fundamental form of the plane, the cylinder, the sphere, surfaces of revolution, the catenoid and the helicoid. With it we measure lengths and angles, follow the loxodromes of navigators, and compute areas that do not depend on the chart. Maps that keep the first fundamental form are isometries. The plane rolls onto the cylinder, and the catenoid bends into the helicoid through a family of surfaces with the same form. Maps that keep angles are conformal, and maps that keep areas are equiareal. Stereographic projection and Mercator's chart are conformal, and the projection of Archimedes onto a cylinder keeps area. A map with both properties keeps lengths, so each map of the Earth gives something up. The singular values of the differential, drawn as Tissot's ellipses, measure what it gives up.

## Goals

After this chapter you can:

- compute the coefficients $E$, $F$, $G$ of the first fundamental form in a chart, and use them to find lengths of curves, angles between curves and areas of regions;
- prove that the area of a region does not depend on the chart;
- state and use the criterion for local isometries in charts, and show that the plane and the cylinder, and the catenoid and the helicoid, are locally isometric;
- prove that stereographic projection and Mercator's projection are conformal and that the projection of Archimedes keeps area, and prove that a map with both properties is a local isometry;
- find the singular values of the differential of a map in charts, and read off from them whether the map keeps angles, areas or lengths;
- compute coefficients, lengths and areas by computer, and compare the midpoint rule with a mesh.

## Prerequisites

You need the regular surfaces of Chapter 3, with charts, the tangent plane (@def:rsf-tangent-plane), the differential and the inverse function theorem on surfaces (@thm:rsf-inverse-function). From N2 you need the [[arc-length|arc length]] of a curve, the [[jacobian-matrix|Jacobian matrix]], the change of variables theorem (@thm:change-of-variables) and the [[surface-area|surface area]] of a patch (@def:surface-area). From A1 you need the [[inner-product|inner product]], [[orthogonal-matrix|orthogonal matrices]], [[positive-definite|positive definite]] matrices and the [[singular-value|singular values]] of a matrix with the image of the unit circle (@prop:ellipse).
