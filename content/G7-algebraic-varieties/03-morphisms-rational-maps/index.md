---
title: Morphisms and rational maps
---

Fix a small lamp at the left end of a round hoop, and let the straight wall be the vertical line through the centre (@fig:mrat-opening). Every other point of the hoop has a shadow on the wall, and every point of the wall is the shadow of one point. So the circle and the line have almost the same points. The formulas in both directions use only addition, multiplication and division. Is the circle a line in disguise? And what is the shadow of the lamp?

::: figure fig:mrat-opening {fig=g7-mrat-opening width=0.62}
The circle $x^2 + y^2 = 1$ and five lines through $P = (-1, 0)$. The line of slope $t$ crosses the wall $x = 0$ at the height $t$, and it meets the circle in one more point. For $t = \tfrac12$ this is $(\tfrac35, \tfrac45)$. The vertical line at $P$ meets the circle only at $P$.
:::

To answer such questions we need maps between varieties. Chapter 1 has polynomial maps between affine varieties. They are not enough here, since the shadow is given by a fraction. A fraction has zeros in its denominator, and on a projective variety a nonconstant polynomial is not a function at all.

This chapter defines two kinds of maps. A morphism has a value at every point, but its formula may change from place to place. A rational map is given by a formula on a dense open set, and it may have no value at some points. Projective varieties stand out in both cases. The image of a projective variety under a morphism is always closed, and a function without poles on an irreducible projective variety is constant. Rational maps lead back to algebra: up to rational maps with a rational inverse, a variety is the same as its field of rational functions. So "is this curve a line in disguise?" becomes a question about fields, and for some cubic curves the answer is no.

## Goals

After this chapter you can:

- decide where a quotient of polynomials is regular, and find other formulas for the same function;
- show that a map between quasi-projective varieties is a morphism, and compute its inverse;
- use the Segre embedding for products of projective varieties, and the Veronese embedding to turn hypersurfaces into hyperplane sections;
- prove that the image of a projective variety is closed, and use this for functions and for systems of equations;
- find the domain of definition of a rational map, and translate dominant rational maps into extensions of function fields;
- show that a quadric is rational, and that $y^2 = x^3 - x$ is not.

## Prerequisites

From this volume you need Chapter 1 (coordinate rings, polynomial maps and their pullbacks, products, principal open sets) and Chapter 2 (homogeneous coordinates, the standard affine pieces, the projective Nullstellensatz, quadrics). From A4 you need unique factorization in a [[multivariate-polynomial-ring|polynomial ring]] (Chapter 5) and the [[field-of-fractions|field of fractions]] of a domain (Chapter 3). From A5 you need the [[transcendence-degree|transcendence degree]] and [[purely-transcendental-extension|purely transcendental extensions]] with Lüroth's theorem (Chapter 11), and the [[resultant]] (Chapter 2). From A7 you need the localization of a ring (Chapter 2). From A1 you need the rank of a matrix.
