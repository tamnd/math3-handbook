---
title: Conics and quadrics through quadratic forms
---

Cut a double cone with a plane. A plane at right angles to the axis gives a circle. Tilt the plane a little and you get a closed oval, the ellipse. Tilt it until it is parallel to a line of the cone and the curve opens, as a parabola. Tilt it more and the plane cuts both halves of the cone, in the two branches of a hyperbola. @fig:cnq-opening shows the four cases.

::: figure fig:cnq-opening {fig=g2-cnq-opening width=1.0}
A double cone with half angle $30^\circ$, cut by planes at four angles. The plane at right angles to the axis cuts a circle. A plane that is less steep than the lines of the cone cuts an ellipse, a plane parallel to a line of the cone cuts a parabola, and a steeper plane cuts a hyperbola.
:::

The Greeks studied these curves as sections of a cone. Since the seventeenth century we also see them as the zero sets of polynomials of degree two in $x$ and $y$. This chapter joins three descriptions of the conics: by a focus and a directrix, as sections of a cone, and by a symmetric $3$ by $3$ matrix. The matrix description is the most useful one, because the linear algebra of A1 and A2 applies to it. The spectral theorem moves each conic by an isometry to a normal form. Sylvester's law of inertia finds all conics up to affine maps: there are nine classes, and two signatures tell them apart. The same method in space gives seventeen classes of quadric surfaces, and among them are two surfaces that contain two families of lines. The chapter ends with the conic through five points, the pencils of conics through four points, and programs for these computations with exact rational numbers.

## Goals

After this chapter you can:

- find the focus, the directrix and the eccentricity of an ellipse, a parabola or a hyperbola, and prove the two-focus property;
- prove with Dandelin's spheres that the plane sections of a cone are conics;
- write the matrix of a conic, and decide from its determinant whether the conic is a pair of lines;
- move a conic by a rotation and a translation to its normal form, and compute its invariants;
- classify conics up to affine maps with the signatures of two matrices, and quadrics in space in the same way;
- find the lines on a hyperboloid of one sheet and on a saddle surface;
- find the conic through five points and the tangent line at a point, by hand and by a program.

## Prerequisites

From A1 you need the spectral theorem for real symmetric matrices (@thm:spectral-real) and the [[quadratic-form]] of a symmetric matrix (@def:quadratic-form). From A2 you need congruent matrices (@def:form-congruent), the [[signature]] of a form (@def:form-signature) and Sylvester's law of inertia (@thm:form-sylvester). An affine map of the plane is a map $x \mapsto Px + t$ with $P$ an invertible matrix, as in Chapter 5. From calculus you need the gradient of a function of two variables, and the fact that the gradient at a point of a level curve is normal to the curve.
