---
title: "The Gauss map and the second fundamental form"
---

The first fundamental form tells an ant on a surface how to measure, but it does not tell how the surface sits in space. A plane and a cylinder have the same first form, yet one is flat and the other is curved. The difference shows in the normals. On the plane they are all parallel, and on the cylinder they turn as we walk around it. @fig:gmap-opening moves the normals of a hill to the origin, where their tips mark out a region of the unit sphere.

::: figure fig:gmap-opening {fig=g3-gmap-opening width=1.0}
Left: a round hill with its unit normals at points of two circles, and the circle of steepest slope (dashed). Right: the Gauss map sends each point to the tip of its normal on the unit sphere. The image is a cap, and the circle of steepest slope goes to its rim, where the map folds back.
:::

This map from the surface to the sphere is the Gauss map. Its differential at a point, with a sign, is the shape operator, a self-adjoint linear map of the tangent plane, and its quadratic form is the second fundamental form. The second form gives the normal curvature of each curve on the surface from its tangent only, which is Meusnier's theorem. The spectral theorem of linear algebra then gives two principal curvatures in orthogonal directions, and Euler's formula gives all other normal curvatures from them. From these pieces come the lines of curvature and the asymptotic curves, the umbilics, the four kinds of points and Dupin's indicatrix. The last section computes all of it in a chart and by computer.

## Goals

After this chapter you can:

- compute the Gauss map of a surface and describe its image, and show that its differential maps each tangent plane to itself;
- prove that the shape operator is self-adjoint, and compute the coefficients $e$, $f$, $g$ of the second fundamental form in a chart;
- find the normal curvature of a curve on a surface, and prove and use Meusnier's theorem;
- find the principal curvatures and principal directions at a point, prove Euler's formula, and recognize umbilical points;
- decide whether a curve is a line of curvature or an asymptotic curve, classify points as elliptic, hyperbolic, parabolic or planar, and draw Dupin's indicatrix;
- derive the Weingarten equations, compute the principal curvatures of surfaces of revolution and of the torus, and compute them by computer for any chart.

## Prerequisites

You need the regular surfaces of Chapter 3, with the tangent plane (@def:rsf-tangent-plane), the differential of a map (@def:rsf-differential) and unit normal fields and orientation (@def:rsf-orientable). You also need the first fundamental form of Chapter 4 with its matrix $M$ (@eq:ffm-matrix). From N2 you need the [[curvature|curvature]] and the [[osculating-circle|osculating circle]] of a curve, the [[hessian-matrix|Hessian matrix]] with Taylor's formula of order two (@thm:taylor-second-order-rn), and the [[frenet-frame|Frenet frame]] as in Chapter 1. From A1 you need [[quadratic-form|quadratic forms]], the [[spectral-decomposition|spectral theorem]] for [[symmetric-matrix|symmetric matrices]] (@thm:spectral-real) and the [[rayleigh-quotient|Rayleigh quotient]] (@thm:rayleigh). From A2 you need [[self-adjoint-operator|self-adjoint operators]] (@def:cip-self-adjoint).
