---
title: "The local Gauss-Bonnet theorem"
---

A triangle drawn on a ball with three arcs of great circles has angles that add up to more than $\pi$. Gauss found the exact excess: it is the integral of the Gauss curvature over the triangle. Bonnet extended the result to regions bounded by any curves, with the geodesic curvature of the boundary as a third term. @fig:lgb-opening shows a geodesic triangle on the unit sphere, with its three angles.

::: figure fig:lgb-opening {fig=g3-lgb-opening width=0.6}
A geodesic triangle on the unit sphere, cut out by three great circles. Its angles at $A$, $B$ and $C$ are about $92^\circ$, $66^\circ$ and $72^\circ$. Their sum exceeds $180^\circ$ by about $50^\circ$, or $0.87$ in radians, and $0.87$ is the area of the shaded triangle.
:::

This chapter proves the local Gauss-Bonnet theorem: for a simple region $R$ of a surface, bounded by a curve with corners,
$$ \oint \kappa_g\,ds + \iint_R K\,dA + \sum \theta_i = 2\pi , $$
where the $\theta_i$ are the exterior angles at the corners. The proof takes a frame on a chart, measures the turning of the boundary against it, and uses Green's theorem to turn the twisting of the frame into the integral of $K$. The theorem then gives the angle sum of geodesic triangles, Girard's formula for the area of a spherical triangle, and the turn of a vector carried around a loop. It also gives the slow turning of Foucault's pendulum, and limits on geodesics where $K \le 0$.

## Goals

After this chapter you can:

- compute the frame of a chart, its connection functions $a$ and $b$, and the geodesic curvature of a curve from the angle of its tangent against the frame;
- recognize simple regions and curvilinear polygons, and find their exterior angles;
- state and prove the local Gauss-Bonnet theorem, and check it on caps of the sphere and on discs of the plane;
- find the angle sum of a geodesic polygon from the curvature inside it, and the area of a spherical triangle from its angles;
- compute the holonomy angle of a loop as the total curvature inside it, and explain the rate of Foucault's pendulum;
- use the theorem to rule out geodesic digons and closed geodesics that bound regions where $K \le 0$, and find $K$ at a point from the holonomy of small loops.

## Prerequisites

From Chapter 2 you need angle functions (@def:gpc-angle-function, @thm:gpc-lifting) and the theorem of turning tangents with corners (@thm:gpc-hopf-piecewise). From Chapters 3 to 6 you need positive charts with the chart normal (@eq:rsf-chart-normal), the stereographic chart (@prop:rsf-stereographic), the first fundamental form with the area of a region (@def:ffm-area) and the Gauss curvature (@def:gcv-gauss-curvature). From Chapter 8 you need the covariant derivative, parallel fields with parallel transport, the geodesic curvature and geodesics (@def:geo-covariant-derivative, @def:geo-parallel-transport, @def:geo-geodesic-curvature, @def:geo-geodesic). From N2 you need Green's theorem (@thm:green-general) and the Jordan curve theorem (@thm:jordan-curve).
