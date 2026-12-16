---
title: "Global plane curves: the rotation index, the isoperimetric inequality and the four vertex theorem"
---

The three closed curves of @fig:gpc-opening are an ellipse, a figure eight and a limaçon with an inner loop. Run once around each of them and watch the direction of the tangent. On the ellipse it turns once, on the figure eight it turns left and then right by the same amount, and on the limaçon it turns twice. The number of turns is the rotation index of the curve. It is an integer, it does not change when the curve is deformed through regular closed curves, and for a simple closed curve it is $\pm 1$.

::: figure fig:gpc-opening {fig=g3-gpc-opening width=1.0}
An ellipse, a figure eight and the limaçon $r = \frac12 + \cos t$, each with its unit tangent at several points. Below each curve the same tangents start at one point, with lengths that grow along the curve, and a light spiral joins the tips of all its tangents. The tangent turns once on the ellipse, not at all in total on the figure eight, and twice on the limaçon.
:::

Chapter 1 looked at a curve near one point. This chapter looks at a closed plane curve as a whole. A plane curve has a signed curvature, and its integral over a closed curve counts the turns of the tangent. With it we prove Hopf's theorem of turning tangents and a test for convexity by the sign of the curvature. Then come Fenchel's bound for the total curvature of a space curve, the isoperimetric inequality and the four vertex theorem. The last section computes rotation indices and isoperimetric ratios from sampled points.

## Goals

After this chapter you can:

- compute the signed curvature of a plane curve in any parameter, and rebuild a curve from its signed curvature;
- prove that a continuous unit vector field along a curve has a continuous angle function;
- define and compute the rotation index of a closed curve, and prove that it is an integer;
- prove the theorem of turning tangents with the secant map, also for curves with corners;
- prove that a simple closed curve is convex exactly when its signed curvature does not change sign, and that the total curvature of a closed space curve is at least $2\pi$;
- prove the isoperimetric inequality $L^2 \ge 4\pi A$ and find the curves of equality;
- prove the four vertex theorem for ovals;
- compute rotation indices, areas and isoperimetric ratios from sampled points, and say when the computation fails.

## Prerequisites

From Chapter 1 you need the [[curvature|curvature]] of a curve and its formula in any parameter (@eq:scv-kappa-tau-any), rigid motions (@def:scv-rigid-motion) and the reconstruction of a curve from its curvature. From N2 you need [[regular-curve|regular curves]], [[arc-length|arc length]] and [[unit-speed|unit speed]] curves, and the signed curvature of a plane curve (@eq:cur-signed-curvature). You also need [[closed-curve|closed curves]] and [[simple-closed-curve|simple closed curves]], the [[winding-number|winding number]] (@thm:winding-integer), the [[jordan-curve-theorem|Jordan curve theorem]] (@thm:jordan-curve), [[greens-theorem|Green's theorem]] and the area as a line integral (@prop:area-line-integral), and [[convex-set|convex sets]]. From N1 you need the intermediate value theorem (@thm:intermediate-value) and [[uniform-continuity|uniform continuity]]. From A1 you need [[orthogonal-matrix|orthogonal matrices]].
