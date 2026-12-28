---
title: Notes
---

## History

The selection theorem carries the name of W. Blaschke. His book [@blaschke1916] treats extremal problems for the circle and the sphere. The theorem on exposed points is named after S. Straszewicz, whose paper of 1935 is on the exposed points of closed sets [@straszewicz1935]. T. Bonnesen and W. Fenchel collected the theory of convex bodies of their time in a book of 1934 [@bonnesenfenchel1934]. The theorem of @exr:cbod-blaschke-lebesgue carries the names of W. Blaschke and H. Lebesgue, and E. M. Harrell names them as the first to prove it [@harrell2002]. His own proof studies the variational problem for the radius of curvature. It also shows that the Reuleaux triangle is the only minimizer up to rigid motions.

## Where it goes

Chapter 3 uses @thm:cbod-polytopes and the support functions of polytopes. Chapter 5 and Chapter 6 add bodies with @prop:cbod-support-rules and pass to limits with @thm:cbod-blaschke and @prop:cbod-volume. In Chapter 6 the area $1 + 4r + \pi r^2$ of @ex:cbod-square-disc becomes Steiner's formula. Chapter 7 and Chapter 11 work with bodies of class $C^\infty_+$ and with @prop:cbod-differences.

In Mathlib [@mathlib2026] a convex body is `ConvexBody`, and `ConvexBody.hausdorffDist_coe` gives its Hausdorff distance. Exposed points and exposed faces are `Set.exposedPoints` and `IsExposed`, and @thm:cbod-lipschitz is `ConvexOn.locallyLipschitzOn`. Mathlib has no support function of a convex body.

## Other books

Rockafellar treats convex functions, their directional derivatives and subgradients in Parts I, II and V [@rockafellar1970]. Hug and Weil give a first course on convex bodies, with support functions, the Hausdorff metric and the selection theorem [@hugweil2020].
