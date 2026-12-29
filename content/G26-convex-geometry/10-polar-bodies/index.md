---
title: Polar bodies and the Blaschke-Santaló inequality
---

Each convex body $K$ with $0$ in its interior has a polar body $K^\circ$, the set of the points $y$ with $\langle x, y \rangle \le 1$ for all $x \in K$. A large body has a small polar, and the product $\operatorname{vol}(K) \operatorname{vol}(K^\circ)$ does not change under linear maps. For the regular polygons with $m$ vertices this product is $m^2 \sin^2(\pi/m)$, which grows from $6.75$ for the triangle to $\pi^2$ for the disc, as in @fig:plbd-polygons.

The product depends on the place of $0$. For each body there is exactly one point, the Santaló point, where the volume of the polar is least, and there the polar has its centroid. The product at this point is the volume product $\mathcal{P}(K)$.

The Blaschke-Santaló inequality says that $\mathcal{P}(K) \le \kappa_n^2$, the value of the ball, with equality exactly for ellipsoids. We prove it with Steiner symmetrization from Chapter 8. One symmetrization does not lower the least volume of the polar, and the proof of this step uses the inequality of Brunn and Minkowski in one dimension less. The case of equality needs more work. In the plane it comes from a differential equation for the support function, and in higher dimensions from a theorem on bodies whose sections are all centrally symmetric.

The lower bound is a famous problem of Mahler. The conjectures that carry his name say that the cube, among bodies with a centre, and the simplex, among all bodies, have the least products. We prove these bounds for bodies with the symmetries of the cube, for polygons and for zonoids. The best lower bound in general dimension is stated with its source, together with the case of dimension 3 for bodies with a centre.

::: figure fig:plbd-polygons {fig=g26-plbd-polygons width=0.9}
(a) The regular pentagon $P_5$ with its vertices on the unit circle, and its polar $P_5^\circ$, whose edges touch the circle at these vertices. (b) The products $\operatorname{vol}(P_m) \operatorname{vol}(P_m^\circ) = m^2 \sin^2(\pi/m)$ for $m = 3, \dots, 8$, below the line at $\pi^2$.
:::

## Goals

After this chapter you can:

- compute polars of polygons, discs and boxes, and use the rules for polars of images, sections and projections;
- write the volume of a polar body as an integral of $h_K^{-n}$ over the sphere;
- prove that the Santaló point exists and is unique, and find it for triangles and other bodies with symmetries;
- prove the Blaschke-Santaló inequality by Steiner symmetrization, and prove that equality holds only for ellipsoids;
- compute the volume products of cubes, simplices, cross-polytopes and Hanner polytopes;
- prove Mahler's lower bound for bodies with the symmetries of the cube, for polygons and for zonoids.

## Prerequisites

From Chapter 1 of this book you need separation (@thm:cvxh-separation), the segment lemma (@lem:cvxh-segment), closures (@prop:cvxh-closure) and Carathéodory's theorem (@thm:cvxh-caratheodory). From Chapter 2 you need convex bodies and support functions (@def:cbod-convex-body, @def:cbod-support-function, @prop:cbod-support-rules, @thm:cbod-support), the local Lipschitz property of convex functions (@thm:cbod-lipschitz), the Hausdorff metric (@prop:cbod-metric, @prop:cbod-volume) and the approximation by polytopes (@thm:cbod-polytopes). From Chapter 3 you need polars of polytopes (@def:pltp-polyhedral-cone, @thm:pltp-polar) and zonotopes with their faces (@def:pltp-zonotope, @prop:pltp-zonotope).

From Chapter 5 you need weighted means (@lem:brmk-means), the inequality of Brunn and Minkowski with its case of equality (@thm:brmk-compact, @cor:brmk-measurable, @thm:brmk-equality) and Brunn's theorem on sections (@thm:brmk-sections). From Chapter 6 you need the volume of a sum and the rules for mixed volumes (@thm:mixv-polynomial, @thm:mixv-rules), the area measures and Cauchy's formula (@thm:mixv-area-measure, @thm:mixv-cauchy), and the volume of a zonotope (@thm:mixv-zonotope). From Chapter 8 you need Steiner symmetrization (@prop:isym-steiner, @thm:isym-convergence), and from Chapter 9 the largest ellipsoid in a body and its bounds (@thm:jhne-ellipsoid, @thm:jhne-bounds).

From N6 you need polar coordinates and the change of variables (@thm:cvar-polar, @def:cvar-surface-measure, @thm:cvar-change-of-variables), and the Gaussian integral (@prop:cvar-gaussian). You need the theorems of Fatou, Lebesgue and Tonelli (@thm:mct-fatou, @thm:mct-dominated, @thm:fub-tonelli), the layer-cake formula (@prop:fub-layer-cake) and differentiation under the integral sign (@thm:mct-parameter-derivative). You also need Hölder's inequality (@thm:lsp-holder) and the uniqueness of finite measures (@thm:salg-uniqueness). From N3 you need the theorem of Stone and Weierstrass (@thm:sw-stone-weierstrass). From N2 you need that a critical point of a convex function is a global minimum (@thm:convex-critical-global). From N1 you need the intermediate value theorem (@thm:intermediate-value), the derivative of an inverse function (@thm:inverse-derivative), the gamma function (@def:gamma-function) and the solutions of $y'' + y = 0$ (@thm:sin-cos-ode).
