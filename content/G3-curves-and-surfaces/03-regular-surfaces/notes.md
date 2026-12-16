---
title: Notes
---

## History

Gauss's paper of 1827 on curved surfaces is the start of the chapter [@gauss1827]. In Article 3 he restricts the study to points where a surface has a tangent plane, and he names the vertex of a cone as a point where it fails. In Article 4 he describes a surface in three ways: by an equation $W = 0$, by the coordinates as functions of two variables $p$ and $q$, and by $z$ as a function of $x$ and $y$. These are the level sets, the charts and the graphs of this chapter. For each he finds the normal, as $\pm\nabla W/\lVert \nabla W \rVert$, from $\mathbf{x}_p \times \mathbf{x}_q$, and as $\pm(-z_x, -z_y, 1)/\sqrt{1 + z_x^2 + z_y^2}$. In Article 5 he chooses the outward normal by the sign of a determinant (@exr:rsf-gauss-tangent, @exr:rsf-gauss-orientation). Gauss works with one description at a time and does not ask how two of them fit together.

The definition of a regular surface by an atlas of charts, with the conditions of @def:rsf-regular-surface, is the form of the definition of a manifold for surfaces in space. We follow do Carmo [@docarmo2016, Section 2-2]. Hans Samelson proved in 1969 that a compact hypersurface of $\mathbb{R}^n$ is orientable [@samelson1969], so a compact regular surface in $\mathbb{R}^3$ cannot be like the Möbius band.

## Where it goes

Chapter 4 measures lengths, angles and areas on a regular surface with the first fundamental form, the inner product restricted to $T_{\mathbf{p}}S$. Chapter 5 turns the unit normal field of @sec:rsf-orientation into the Gauss map $\mathbf{N} \colon S \to S^2$, and its differential into the shape operator. Chapter 6 defines the Gauss curvature as the determinant of the shape operator, which does not depend on the choice of the normal. The global theorems of Chapter 10 need compact orientable surfaces, and Chapter 11 returns to the catenoid, the helicoid and the Enneper surface as minimal surfaces. The volume on manifolds replaces the set $S \subseteq \mathbb{R}^3$ by a space with an atlas and no surrounding space.

## Other books

[@docarmo2016, Sections 2-2 to 2-6] defines regular surfaces, proves the change of parameters, defines the tangent plane and the differential, and treats orientation. Its proof of the change of parameters also extends the inverse of a chart to a smooth map on an open set of $\mathbb{R}^3$, as in @lem:rsf-smooth-inverse. [@pressley2010, Chapters 4 and 5] defines smooth surfaces by atlases of allowable surface patches and treats ruled surfaces, surfaces of revolution and orientability with many examples. Mathlib has the inverse function theorem and the implicit function theorem, and the sphere as `Metric.sphere`. It has no regular surfaces in $\mathbb{R}^3$, but it has manifolds with atlases of charts [@mathlib2026].
