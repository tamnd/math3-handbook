---
title: Convex bodies and support functions
---

A convex body is a compact convex set, such as a disc, a triangle, a cube or a segment. This chapter describes a body by one function of the direction. For each direction $u$ the body has two parallel supporting lines or planes, and the support function $h_K(u)$ tells how far the first of them is from the origin. The body is the set of points that lie behind all these planes. So the function holds the whole body.

The width in a direction $u$ is the distance between the two supporting lines. A body can have the same width in all directions and still not be a disc. The Reuleaux triangle in @fig:cbod-reuleaux is such a body.

::: figure fig:cbod-reuleaux {fig=g26-cbod-reuleaux width=0.9}
The Reuleaux triangle of width $1$ in three positions, turned by $0^\circ$, $20^\circ$ and $45^\circ$. In each position it lies between the two lines $y = 0$ and $y = 1$ and touches both. One line touches a corner and the other line touches the arc about this corner.
:::

Operations on bodies become operations on functions. The sum of two bodies has the sum of the two support functions. The distance of two bodies is the largest difference of their support functions. With this distance the bodies in a ball form a compact space, and this is Blaschke's selection theorem. It gives bodies with extreme properties, such as a body of least area among all bodies of a given width.

The support function is convex, and the first part of the chapter studies convex functions on $\mathbb{R}^n$. They are Lipschitz on compact sets, they have directional derivatives, and they have a derivative at almost each point. For a support function these derivatives describe the faces of the body. At the end we study bodies of constant width. Their perimeter in the plane depends only on the width, and in each dimension they are exactly the sets that cannot grow without a larger diameter.

## Goals

After this chapter you can:

- prove that a convex function on an open set is locally Lipschitz and has a derivative almost everywhere;
- compute the support function of a polygon, a ball, an ellipsoid, a sum of bodies and a linear image of a body;
- decide whether a function on $\mathbb{R}^n$ is the support function of a body;
- compute the Hausdorff distance of two bodies from their support functions;
- use Blaschke's selection theorem to prove that a body with an extreme property exists;
- approximate a body by polytopes and by bodies with a smooth support function;
- find the faces, the normal cones and the exposed points of a body;
- compute the perimeter of a plane body from its support function, and work with bodies of constant width.

## Prerequisites

From Chapter 1 of this book you need convex combinations (@prop:cvxh-combinations), the relative interior (@prop:cvxh-relative-interior), Carathéodory's theorem (@thm:cvxh-caratheodory), its form for cones (@cor:cvxh-caratheodory-cone) and the hull of a compact set (@cor:cvxh-hull-compact). You also need separation (@thm:cvxh-separation), supporting hyperplanes (@thm:cvxh-support), closed convex sets as intersections of half-spaces (@cor:cvxh-halfspaces) and Jung's theorem (@thm:cvxh-jung).

From N1 you need convex functions of one variable (@def:convex-function, @lem:mvt-three-chords, @prop:convex-second-derivative) and the smooth functions that are $0$ on a half-line (@ex:tay-flat, @exr:tay-bump). From N2 you need the theorem of Bolzano and Weierstrass (@thm:bolzano-weierstrass-rn), the extreme value theorem (@thm:extreme-value-rn) and Schwarz's theorem (@thm:schwarz). You also need convex functions on $\mathbb{R}^n$ (@def:convex-function-rn), the test with the second derivative (@prop:ext-convex-hessian) and Euler's relation (@prop:euler-homogeneous).

From N3 you need the forms of compactness (@thm:cpt-sequential-equivalence), the Hausdorff distance (@def:cmap-hausdorff-distance, @prop:cmap-hausdorff-metric) and its completeness (@thm:cmap-hausdorff-complete). You also need families with one Lipschitz constant (@prop:asc-lipschitz-family) and the theorem of Arzelà and Ascoli (@thm:asc-arzela-ascoli).

From N6 you need Lebesgue measure, dominated convergence (@thm:mct-dominated), Tonelli's theorem (@thm:fub-tonelli) and the derivative under the integral (@thm:mct-parameter-derivative). You also need linear changes of variables (@thm:cvar-linear), polar coordinates (@thm:cvar-polar), the measure on the sphere (@def:cvar-surface-measure) and the area of the sphere (@prop:cvar-sphere-area).
