---
title: The Minkowski problem
---

Take five vectors in the plane with the sum $0$. Sort them by their angles and put them one after the other, the tail of each at the head of the one before. The path closes, and it is the boundary of a convex pentagon (@fig:mnkp-edges). The lengths of the edges and the directions of their outer normals come from the vectors and from nothing else. So a convex polygon is fixed, up to a translation, by its edges as vectors.

::: figure fig:mnkp-edges {fig=g26-mnkp-edges width=0.9}
(a) Five vectors with the sum $0$, drawn from the origin. (b) The same vectors in the order of their angles, the tail of each at the head of the one before. They form the boundary of the convex pentagon of @ex:mnkp-pentagon. Each edge carries its unit outer normal.
:::

In space, a convex polytope has facets, and each facet has an area and a unit outer normal. Minkowski asked which lists of normals and areas come from a polytope, and he gave the answer [@boroczkylutwakyangzhang2013, Section 1]. The areas times the normals must add up to $0$, and the normals must not lie in a closed half of the sphere. These two conditions are also sufficient, and the polytope is unique up to a translation.

For a general convex body $K$ the list of facets becomes the surface area measure $S_K$ of Chapter 6. The Minkowski problem asks which measures on the sphere are surface area measures. This chapter gives the full answer. A finite measure $\mu$ on $S^{n-1}$ is $S_K$ for a body $K$ with interior points exactly when $\int u \, d\mu(u) = 0$ and $\mu$ is not concentrated on a great subsphere. Then $K$ is unique up to a translation.

The proofs use the tools of the earlier chapters. Uniqueness comes from Minkowski's first inequality and its case of equality. Existence for polytopes comes from a problem of maximum: among the polytopes with the given normals, take the one with the largest volume for a fixed value of a linear function of the support numbers. The method of Lagrange then gives the right areas. Existence for general measures comes from approximation by polytopes, the selection theorem of Blaschke and the weak continuity of $S_K$.

The second half of the chapter turns to central symmetry. The projection body $\Pi K$ has the support function $u \mapsto |K|u^\perp|_{n-1}$, the area of the shadow of $K$ in the direction $u$. Its support function is the cosine transform of $S_K$. We prove that the cosine transform of an even measure determines the measure, with integrals of derivatives of a Gaussian function and with no harmonic analysis. From this comes Alexandrov's theorem: a centrally symmetric body with interior points is fixed, up to a translation among the centrally symmetric bodies, by the areas of its shadows. The same result describes the zonoids. The last section computes $S_K$ for smooth bodies, where its density is the reciprocal of the Gauss curvature, and states the regularity theorem of Cheng and Yau.

## Goals

After this chapter you can:

- compute the surface area measure of polygons, polytopes and simple curved bodies, and check the two necessary conditions;
- prove that a body with interior points is fixed by its surface area measure, up to a translation;
- construct the polytope with given normals and areas by a problem of maximum, and compute it with a program;
- prove the existence theorem for general measures, form Blaschke sums and prove the inequality of Kneser and Süss;
- prove that the cosine transform of an even measure determines the measure, and decide whether a body is a zonoid;
- compute projection bodies and prove Alexandrov's projection theorem;
- compute the density of $S_K$ for smooth bodies from the support function and from the Gauss curvature.

## Prerequisites

From Chapter 2 of this book you need support functions and their rules (@thm:cbod-support, @prop:cbod-support-rules), the distance of bodies (@prop:cbod-metric) and the selection theorem of Blaschke (@thm:cbod-blaschke). You also need approximation by polytopes (@thm:cbod-polytopes), smooth bodies (@def:cbod-smooth-body) and the faces of a body and of a sum (@cor:cbod-gradient, @cor:cbod-face-sum). From Chapter 3 you need the theorem of Minkowski and Weyl (@thm:pltp-main), facets (@thm:pltp-facets) and the faces of a zonotope (@prop:pltp-zonotope). From Chapter 5 you need the Brunn-Minkowski inequality with its case of equality (@thm:brmk-compact, @thm:brmk-equality). From Chapter 6 you need mixed volumes and their rules (@thm:mixv-rules, @thm:mixv-first) and the area measures (@thm:mixv-area-measure, @def:mixv-area-measure, @prop:mixv-ball-measure, @prop:mixv-flat). You also need the facets of a polytope (@prop:mixv-closed), Cauchy's formula (@thm:mixv-cauchy), the volume of a zonotope (@thm:mixv-zonotope) and smooth bodies (@thm:mixv-smooth). From Chapter 8 you need the surface area of a body (@def:isym-surface-area), and from Chapter 10 the word zonoid (@sec:plbd-cases) and the Blaschke-Santaló inequality (@thm:plbd-blaschke-santalo).

From N2 you need the method of Lagrange (@thm:lagrange-one-constraint), the inverse function theorem (@thm:inverse-function) and the derivative of a function with continuous partial derivatives (@thm:c1-implies-differentiable). From N3 you need the theorem of Stone and Weierstrass (@thm:sw-stone-weierstrass). From N6 you need the continuity of measures (@thm:salg-continuity), the theorems of Tonelli and Fubini (@thm:fub-tonelli, @thm:fub-fubini) and dominated convergence (@thm:mct-dominated). You also need linear changes of variables (@thm:cvar-linear), polar coordinates and the Gaussian integral (@thm:cvar-polar, @prop:cvar-gaussian, @prop:cvar-sphere-area), and the theorem of Riesz with weak convergence (@thm:rmk-riesz, @thm:rmk-regular, @def:rmk-weak-convergence).
