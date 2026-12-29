---
title: Valuations and Hadwiger's theorem
---

Cut a rectangle into pieces and move the pieces. You can get a square of the same area, and in the plane every polygon goes to every other polygon of the same area in this way. In space this fails. A cube and a regular tetrahedron of the same volume cannot be cut into the same pieces. The reason is a second number, the Dehn invariant: it adds up over the pieces, and it is zero for the cube but not for the tetrahedron. This was the answer of Dehn in 1901 to the third problem of Hilbert.

::: figure fig:vltn-cut {fig=g26-vltn-cut width=0.95}
The steps of @thm:vltn-bolyai-gerwien. (a) A triangle cut through the midpoints $M$, $N$ of two sides; the top piece turns by $\pi$ about $N$. (b) The parallelogram $P(x)$ is $T \cup Q$, and $P(x + r)$ is $Q \cup (T + (b, 0))$. (c) A rectangle and the parallelogram with a side of length $1$.
:::

Volume, surface area and the number of pieces of a union all have the same additive rule. The value on $K \cup L$ plus the value on $K \cap L$ is the value on $K$ plus the value on $L$. A function with this rule is a valuation. The intrinsic volumes $V_0, \dots, V_n$ of Chapter 6 are valuations. They are continuous, and they do not change when we move the body by a rigid motion. Hadwiger's theorem says that they are the only ones. Each continuous valuation on convex bodies that does not change under rigid motions is a linear combination of $V_0, \dots, V_n$.

This chapter proves Hadwiger's theorem along the route of Klain. The first step shows that a valuation which is zero on lower-dimensional bodies is a multiple of the volume. The theorem then follows by induction on the dimension. The second half uses it as a tool. Two convex bodies are put in random positions, and the mean of $V_j$ of their intersection is a sum of products of intrinsic volumes. This is the kinematic formula. From it come the formula of Crofton for the mean section by random planes, and the solution of the needle problem of Buffon.

## Goals

After this chapter you can:

- cut a polygon into pieces that make up a square, and decide when two polygons are scissors congruent;
- prove that a continuous valuation on convex bodies extends to finite unions, and compute the Euler characteristic of a union;
- compute Dehn invariants and prove that a cube and a regular tetrahedron are not scissors congruent;
- prove the volume theorem of Klain and the characterization theorem of Hadwiger;
- prove the principal kinematic formula and find its constants from balls;
- use the formula of Crofton to find mean values of random sections, such as the probability that a needle meets a line.

## Prerequisites

From Chapter 1 of this book you need convex hulls, relative interiors and the separation theorem (@prop:cvxh-combinations, @lem:cvxh-segment, @def:cvxh-relative-interior, @prop:cvxh-relative-interior). From Chapter 2 you need convex bodies, support functions, the Hausdorff distance, perimeters and smooth bodies (@def:cbod-convex-body, @prop:cbod-volume, @thm:cbod-blaschke, @def:cbod-support-function, @thm:cbod-support, @prop:cbod-metric, @prop:cbod-operations, @prop:cbod-intersection, @prop:cbod-perimeter, @thm:cbod-polytopes, @def:cbod-smooth-body, @thm:cbod-smooth-approximation, @prop:cbod-differences). From Chapter 3 you need faces and facets of polytopes and zonotopes (@def:pltp-zonotope, @prop:pltp-faces, @thm:pltp-facets, @cor:pltp-operations). From Chapter 6 you need the intrinsic volumes and the mean over rotations (@thm:mixv-rules, @def:mixv-intrinsic-volume, @prop:mixv-intrinsic, @thm:mixv-steiner, @lem:mixv-rotation-measure). From Chapter 10 you need zonoids (@sec:plbd-cases), and from Chapter 11 the cosine transform of even functions (@prop:mnkp-even-polynomials, @thm:mnkp-zonoid).

From A1 you need bases of vector spaces over a field (@thm:basis-exists, @sec:other-fields). From N1 you need the second derivative test for convexity (@prop:convex-second-derivative). From N2 you need compactness in $\mathbb{R}^n$ (@thm:bolzano-weierstrass-rn). From N6 you need the theorems of Fubini and Tonelli and dominated convergence (@thm:fub-tonelli, @thm:fub-fubini, @thm:mct-dominated).
