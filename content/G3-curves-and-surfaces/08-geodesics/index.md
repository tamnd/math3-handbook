---
title: "Geodesics"
---

On a plane the straight lines are the shortest paths, and a car that keeps its steering wheel straight follows one. On a curved surface there are no straight lines, but the second description still makes sense. A curve whose acceleration has no part along the surface does not turn as seen from the surface. Such a curve is a geodesic. The great circles of a sphere are geodesics, and so are the helices of a cylinder. @fig:geo-opening shows geodesics of a torus, all starting at one point.

::: figure fig:geo-opening {fig=g3-geo-opening width=1.0}
Twelve geodesics of the torus with $A = 2$ and $R = 0.8$, of length $4.5$, from the point $\mathbf{p} = \mathbf{x}(0, 0.6)$ in directions at equal angles. Some run over the top of the tube, some round the outside and some through the hole. The computer found them from the geodesic equations, as in @sec:geo-numeric.
:::

The tangent part of the derivative of a vector field along a curve is the covariant derivative. Its formula needs only the Christoffel symbols of Chapter 7, so it is intrinsic. With it we carry a tangent vector along a curve without turning it, and we find that a vector carried around a closed curve need not come back to itself. Geodesics are the curves whose velocity is carried in this way. They solve a system of two differential equations of order two, so through each point there is exactly one geodesic in each direction. On a surface of revolution Clairaut's relation gives a first integral of the system. The geodesics from one point give the exponential map and the geodesic polar coordinates, in which $E = 1$ and $F = 0$. With them we prove that geodesics are the shortest curves between points that are near each other, that the Gauss curvature measures how much shorter a small geodesic circle is than a circle of the plane, and that a surface with $K = 0$ is locally isometric to the plane.

## Goals

After this chapter you can:

- compute the covariant derivative of a tangent field along a curve with the Christoffel symbols, and transport a vector along a curve;
- split the curvature of a curve on a surface into the geodesic and the normal curvature, and compute the geodesic curvature with Liouville's formula;
- write the geodesic equations in a chart, prove that geodesics exist and are unique, and find the geodesics of the plane, the sphere and the cylinder;
- use Clairaut's relation to describe the geodesics of a surface of revolution;
- define the exponential map and geodesic polar coordinates, and prove the lemma of Gauss;
- prove that geodesics are locally the shortest curves, and that shortest curves are geodesics;
- relate the Gauss curvature to the length and the area of small geodesic circles, and prove that $K = 0$ makes a surface locally isometric to the plane;
- compute geodesics, shoot for a geodesic between two points, and transport vectors with the Runge-Kutta method.

## Prerequisites

You need the first fundamental form, lengths of curves and local isometries (@def:ffm-first-fundamental-form, @def:ffm-length, @thm:ffm-isometry-criterion) from Chapter 4, and the normal curvature (@def:gmap-normal-curvature) from Chapter 5. From Chapter 7 you need the Christoffel symbols (@def:egr-christoffel, @prop:egr-christoffel-formulas), the curvature in orthogonal coordinates (@thm:egr-orthogonal) and abstract surfaces (@def:egr-abstract-metric). From Chapter 1 you need the theorem of Picard and Lindelöf for systems (@thm:scv-picard-lindelof) and linear systems (@thm:scv-linear-ode), and from Chapter 3 the inverse function theorem on surfaces (@thm:rsf-inverse-function). From N2 you need [[surface-of-revolution|surfaces of revolution]], [[arc-length|arc length]] and the [[frenet-frame|Frenet frame]], and from N1 [[newton-method|Newton's method]].
