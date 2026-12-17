---
title: Notes
---

## History

Menaechmus found the conic sections about $350$ BC, and Apollonius of Perga wrote the eight books of his Conics about $200$ BC [@heath1896]. Apollonius cut one oblique circular cone by planes, and named the three curves by the property of @exr:cnq-apollonius. Pappus of Alexandria proved the focus and directrix property of all three curves about $300$ AD.

Germinal Pierre Dandelin read his memoir with the spheres of @thm:cnq-dandelin to the Brussels Academy in 1822 [@dandelin1822]. James Joseph Sylvester proved the law of inertia in 1852 [@sylvester1852]. With it, the signature pair of @sec:cnq-affine became an invariant, and the classification of conics and quadrics a part of linear algebra.

## Where it goes

Chapter 9 adds the points at infinity of Chapter 8 to the plane. Then the ellipse, the parabola and the hyperbola become one projective conic, and the polar of @sec:cnq-five-points turns each theorem about the points of a conic into one about its tangent lines, as it turns Pascal's theorem into Brianchon's. Chapter 10 builds the hyperbolic plane on one sheet of the hyperboloid $x^2 + y^2 - z^2 = -1$ of @sec:cnq-quadrics. Volume G3 studies the quadrics as surfaces, with their curvature, and meets the ruled surfaces of @thm:cnq-rulings again.

## Other books

[@brannan2012, Chapter 1] treats conics by focus and directrix, Dandelin spheres, the reflective properties and the type of a conic from its equation, and Section 2.5 applies affine maps to conics. [@glaeser2016] is a long and richly drawn book on conics in the plane and in space. [@bergerpansu1984], in the chapters Projective Quadrics, Affine Quadrics and Euclidean Conics, gives problems on this chapter with solutions.

In Mathlib a quadratic form is `QuadraticForm`, a special case of `QuadraticMap`, and two forms related by an invertible linear map are `QuadraticMap.Equivalent` [@mathlib2026]. Sylvester's law appears as `QuadraticForm.equivalent_signType_weighted_sum_squared`, which writes a real form as a sum of squares with the signs $1$, $-1$ and $0$, with the counts `QuadraticForm.sigPos` and `QuadraticForm.sigNeg`. The eigenvalues of a symmetric matrix are `Matrix.IsHermitian.eigenvalues`, with `Matrix.IsHermitian.spectral_theorem`, and `Matrix.det_fin_three` expands a $3 \times 3$ determinant. We found no statement of Dandelin's theorem or of the classification of conics or quadrics in Mathlib.
