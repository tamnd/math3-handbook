---
title: Tangent spaces and smoothness
---

A smooth surface in space has a tangent plane at every point. The cone $xz = y^2$ has one at every point except the vertex. There infinitely many lines of the cone cross, and their directions span the whole space (@fig:tspc-opening). In calculus we would explain this with derivatives and limits. But our field $k$ can be the algebraic closure of $\mathbb{F}_2$, where nothing has a limit. What is a tangent plane then, and how do we find the points that have none?

::: figure fig:tspc-opening {fig=g7-tspc-opening width=0.62}
The cone $xz = y^2$ with its tangent plane at a point $p$. The plane contains the whole line of the cone through $p$. At the vertex $o$ no plane fits.
:::

The answer is linear algebra. Every polynomial has a linear part at every point, and no limit is needed to find it. The linear parts of the equations of a variety $X$ at $p$ cut out a vector space $T_pX$. Its dimension is never smaller than the dimension of $X$ at $p$. The points where the two numbers are equal are the smooth points. A7 did the algebra of this comparison in the local ring of the point. Here it becomes geometry.

The count gives the main result of the chapter, the theorem of Bertini: a general hyperplane cuts a smooth projective variety in a smooth variety. The proof works in every characteristic. A second theorem of this kind, about general fibres of a map, holds only in characteristic $0$. We shall see where it breaks.

## Goals

After this chapter you can:

- find the tangent space of a variety at a point from its equations, and explain why it does not depend on the coordinates;
- compute the differential of a morphism;
- find the singular points of a variety in every characteristic;
- use local parameters, power series and transversal intersections at a smooth point;
- prove that a general hyperplane section, and a general hypersurface, is smooth;
- find the dual of a conic, and say when general fibres of a map are smooth.

## Prerequisites

From this book you need the first four chapters.

- Chapter 1: coordinate rings, pullbacks, products.
- Chapter 2: projective space, homogeneous ideals, projective closures, quadrics.
- Chapter 3: quasi-projective varieties, morphisms, the closed image of a projective variety, the local ring of a point.
- Chapter 4: dimension, intersections, the dimension of fibres, the hypersurface model of a variety.

From A7 you need Chapter 11, with the [[zariski-cotangent-space|cotangent space]] $\mathfrak{m}/\mathfrak{m}^2$, [[regular-local-ring|regular local rings]] and the [[jacobian-criterion|Jacobian criterion]]. From A2 you need the [[dual-space|dual space]]. The proofs also use transcendence bases (A5), Nakayama's lemma (A6), and from A7 localization, integral extensions and Krull's intersection theorem.
