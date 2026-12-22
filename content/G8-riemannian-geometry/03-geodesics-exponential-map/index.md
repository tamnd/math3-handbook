---
title: Geodesics and the exponential map
---

A bead slides on a smooth surface. Nothing pushes it along the surface, and there is no friction. The surface holds the bead, but only with a force that is normal to the surface. So the bead keeps its speed and never turns to the left or to the right. @fig:rgeo-opening shows such a path on an ellipsoid, and next to it a curve that does turn.

::: figure fig:rgeo-opening {fig=g8-rgeo-opening width=1.0}
Two curves of constant speed on the ellipsoid with the half axes $2$, $1.5$ and $1$, with the acceleration $\gamma''$ in $\mathbb{R}^3$ at some points. (a) The path of a bead that no force pushes along the surface. Each arrow is normal to the surface. (b) A curve on which the third coordinate is constant. The arrows lie in the horizontal plane. They have a tangential part, so a force along the surface is needed.
:::

The path is a geodesic. Its equation uses only the metric, so it has a meaning on each Riemannian manifold. In this chapter we ask what the geodesics know about the metric, and whether they are the shortest curves.

Sections 3.1 and 3.2 define geodesics and combine all of them into one flow on the tangent bundle. The geodesics that start at one point $p$ give the exponential map, and with it the coordinates near $p$ that fit the metric best (Section 3.3). The lemma of Gauss shows that short geodesics are the shortest curves (Section 3.4). The first variation gives another reason, and it also treats curves with free ends (Section 3.5).

Small balls are convex, and this gives each manifold a good cover (Section 3.6). Symmetry finds geodesics without solving the equation: from Killing fields, from bi-invariant metrics and from submersions (Sections 3.7 and 3.8). When no formula exists, a program computes geodesics (Section 3.9).

## Goals

After this chapter you can:

- write the geodesic equation in a chart, and say when a curve is a geodesic;
- describe the geodesics of $\mathbb{R}^n$, $S^n$, $\mathbb{H}^n$, flat tori, compact groups and $\mathbb{CP}^n$;
- use the exponential map and normal coordinates;
- prove that two isometries which agree to the first order at one point are equal;
- prove the lemma of Gauss, and conclude that short geodesics are the shortest curves;
- compute the first variation of energy and length;
- prove that small balls are strongly convex, and construct a good cover;
- find conserved quantities of geodesics from Killing fields;
- compute a geodesic from its start, or between two points by shooting.

## Prerequisites

Chapter 2 of this book: the Levi-Civita connection, the derivative $D_t$ along a curve, and Killing fields. Chapter 1: the model spaces, quotients and Riemannian submersions. From G4: the [[flow-of-vector-field|flow]] of a vector field, the [[tangent-bundle|tangent bundle]] as a manifold, and the inverse function theorem. From G3, as the case of surfaces: geodesics, the relation of Clairaut and the first variation.
