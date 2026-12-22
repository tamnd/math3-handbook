---
title: Jacobi fields and conjugate points
---

In this chapter $R(X, Y)Z = \nabla_X \nabla_Y Z - \nabla_Y \nabla_X Z - \nabla_{[X, Y]} Z$, so the unit sphere has curvature $+1$. Two people start at the same point and walk along geodesics whose directions differ by a small angle. On a sphere they meet again after half a turn. On a plane they never meet, and the distance between them grows like the length of the way. On a hyperbolic plane it grows exponentially.

This chapter finds the equation for the distance between nearby geodesics. It is linear, and curvature is its only coefficient. So curvature decides whether the geodesics from a point come together again, how large balls are, and which metrics agree near a point.

Sections 5.1 to 5.3 derive the equation and tie it to the derivative of the exponential map. Section 5.4 studies the points where geodesics come together. Sections 5.5 and 5.6 bound lengths and volumes by curvature. Section 5.7 proves that curvature determines the metric near a point. Section 5.8 finds solutions from isometries and replaces the first point by a submanifold. Section 5.9 computes.

## Goals

After this chapter you can:

- write down and solve Jacobi's equation in spaces of constant curvature and in $\mathbb{C}P^n$;
- compute the derivative of $\exp_p$ from Jacobi fields;
- find conjugate points and their multiplicities;
- prove that there are none if $K \le 0$;
- bound the volume density in polar coordinates by the Ricci curvature;
- decide with Cartan's theorem whether two metrics are isometric near two points;
- find the focal points of a submanifold of $\mathbb{R}^n$.

## Prerequisites

Chapter 2: the covariant derivative along a curve (@thm:lcc-along-curve) and [[parallel-transport-connection|parallel transport]]. Chapter 3: the geodesic flow (@thm:rgeo-geodesic-flow), the exponential map (@def:rgeo-exp) and the lemma of Gauss (@thm:rgeo-gauss-lemma). Chapter 4: the [[riemann-curvature-tensor|curvature tensor]] with its symmetries, [[sectional-curvature|sectional curvature]] and [[ricci-curvature|Ricci curvature]]. From G3: polar coordinates on a surface (@thm:geo-jacobi-polar). From G4: flows and Killing fields.
