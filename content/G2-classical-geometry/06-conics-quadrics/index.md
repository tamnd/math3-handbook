---
title: Conics and quadrics through quadratic forms
---

Hold a torch against a wall. The light fills a cone, and the wall cuts the cone in a curve. If you point the torch straight at the wall, the curve is a circle. Tip the torch and the circle becomes an ellipse. Tip it further and the ellipse opens up into a parabola, and then into one branch of a hyperbola. @fig:cnq-opening shows the four cuts.

::: figure fig:cnq-opening {fig=g2-cnq-opening width=0.95}
A double cone cut by four planes. (a) A plane at right angles to the axis gives a circle. (b) A tilted plane gives an ellipse. (c) A plane parallel to a line of the cone gives a parabola. (d) A steep plane cuts both halves of the cone and gives the two branches of a hyperbola.
:::

The Greeks studied these curves as sections of a cone. In coordinates each of them is the zero set of a polynomial of degree $2$ in $x$ and $y$. Such a polynomial is a quadratic form in $(x, y, 1)$, and so it has a symmetric $3 \times 3$ matrix. The linear algebra of A1 and A2 then does the work: the spectral theorem finds the axes, and the signature finds the type. In space the same method gives seventeen types of quadric surface.

## Goals

After this chapter you can:

- find the focus, the directrix and the eccentricity of a conic, and prove with Dandelin spheres that a plane cuts a cone in a conic;
- write the matrix of a conic, and decide from its determinant whether the conic is a pair of lines;
- move a conic by an isometry to a normal form, and find its axes from the invariants;
- classify conics and quadrics up to affine maps by the signatures of two matrices;
- find the two families of lines on a hyperboloid of one sheet and on a saddle;
- compute the conic through five points, and the pencil of conics through four points.

## Prerequisites

From A1 you need quadratic forms, the spectral theorem and the principal axes of @sec:principal-axes (@def:quadratic-form, @thm:spectral-real, @cor:principal-axes). From A2 you need congruent matrices, the [[signature]] and Sylvester's law of inertia (@def:form-congruent, @def:form-signature, @thm:form-sylvester). From Chapter 5 you need affine maps (@def:afg-affine-map). From school you know the [[ellipse]], the [[hyperbola]] and the [[parabola]] with a [[focus-of-conic|focus]] and a [[directrix]], as S24 teaches them.
