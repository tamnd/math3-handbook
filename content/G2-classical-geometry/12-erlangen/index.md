---
title: Klein's Erlangen program and the three reflections theorem
---

This volume has studied several planes: the Euclidean plane of Chapter 2, the affine plane of Chapter 5, the projective plane of Chapters 8 and 9, the sphere of Chapter 7 and the hyperbolic plane of Chapter 10. Each came with its own group of motions. @fig:erl-opening moves one triangle by three of these groups. The Euclidean group keeps its sides, the affine group keeps only the ratios on each side, and the projective group keeps only the lines.

::: figure fig:erl-opening {fig=g2-erl-opening width=0.9}
One triangle $T$ and its images under three groups. Left: Euclidean motions keep the lengths and the angles. Middle: affine maps keep parallel lines and the midpoints of the sides. Right: projective maps keep lines, but a midpoint can move off the middle.
:::

In 1872 Felix Klein proposed to define a geometry by its group. A property is geometric when the group keeps it, and two geometries compare as their groups compare. This chapter makes the idea precise and uses it in three ways. First, a theorem proved for a larger group holds for each smaller group, and a proof can move a figure to a simple position before it starts. Second, the hyperbolic plane and the elliptic plane both live in the projective plane: each is the geometry of the projective maps that keep a conic, and the distance comes from a cross ratio. Third, one proof of the three reflections theorem works on the sphere, in the hyperbolic plane and, through the affine chart, in the Euclidean plane. It extends to the theorem of Cartan and Dieudonné in each dimension.

## Goals

After this chapter you can:

- describe a geometry as a set with a group, and find the invariants of a group;
- place the Euclidean, similarity, affine and projective groups in one chain, and move a proof down the chain;
- identify a homogeneous space $X$ with $G / G_x$, for $\mathrm{E}^2$, $S^2$ and $\mathbf{H}^2$;
- compute distances in the Klein model as half the logarithm of a cross ratio, and explain how the elliptic plane and the Euclidean plane fit the same scheme;
- prove that each element of $\mathrm{O}(B)$, for a form $B$ of signature $(3, 0)$ or $(2, 1)$, is a product of at most three reflections of $B$, and prove the theorem of Cartan and Dieudonné;
- write one program that decomposes an isometry of $\mathrm{E}^2$, $S^2$ or $\mathbf{H}^2$ into reflections.

## Prerequisites

From A3 you need group actions, orbits and stabilizers (@def:act-action, @def:act-stabilizer, @thm:act-orbit-stabilizer). From A2 you need symmetric bilinear forms and Sylvester's law (@def:form-bilinear, @def:form-nondegenerate, @thm:form-sylvester). This chapter uses most of the volume: the isometries of the plane from Chapter 2 (@thm:ipl-three-reflections), the affine group from Chapter 5 (@def:afg-affine-group) and the sphere from Chapter 7 (@thm:sph-three-reflections). It also uses projective maps and the cross ratio from Chapter 9 (@def:pmap-cross-ratio), and the hyperboloid model from Chapter 10 (@thm:hyb-three-reflections). Chapter 11 is used only in remarks.
