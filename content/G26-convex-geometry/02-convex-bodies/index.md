---
title: Convex bodies and support functions
---

A convex body is a compact convex set, such as a disc, a triangle, a cube or a segment. This chapter describes a body by one function of the direction. For each direction $u$ the body has two parallel supporting lines or planes, and the support function $h_K(u)$ tells how far the first of them is from the origin. The body is the set of points that lie behind all these planes. So the function holds the whole body.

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

You need Chapter 1 of this book: hulls and the relative interior (@prop:cvxh-relative-interior), Carathéodory's theorem (@thm:cvxh-caratheodory), the hull of a compact set (@cor:cvxh-hull-compact), separation (@thm:cvxh-separation), supporting hyperplanes (@thm:cvxh-support), closed convex sets as intersections of half-spaces (@cor:cvxh-halfspaces) and Jung's theorem (@thm:cvxh-jung). From N1 you need convex functions of one variable (@def:convex-function, @lem:mvt-three-chords). From N2 you need convex functions on $\mathbb{R}^n$ (@def:convex-function-rn), the test with the second derivative (@prop:ext-convex-hessian) and Euler's relation (@prop:euler-homogeneous). From N3 you need the Hausdorff distance (@def:cmap-hausdorff-distance), its completeness (@thm:cmap-hausdorff-complete) and the theorem of Arzelà and Ascoli (@thm:asc-arzela-ascoli). From N6 you need Lebesgue measure, Tonelli's theorem (@thm:fub-tonelli), the derivative under the integral (@thm:mct-parameter-derivative) and polar coordinates (@thm:cvar-polar).
