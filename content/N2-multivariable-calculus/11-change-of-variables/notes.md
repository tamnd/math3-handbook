---
title: Notes
---

## History

Euler changed the variables in double integrals in a paper of 1769 [@euler1769], and he found the factor for two variables. Lagrange did the same for triple integrals in 1773, when he computed the attraction of an ellipsoid in spherical coordinates [@lagrange1773]. Each of them found the factor for his own case by hand [@katz1982]. Carl Gustav Jacob Jacobi studied the determinant of the partial derivatives of $n$ functions of $n$ variables in a long paper of 1841 [@jacobi1841]. He proved its main properties, among them the product rule for two maps and the fact that the determinant is 0 when the functions depend on each other. He also wrote down the formula for the change of variables in a multiple integral. James Joseph Sylvester gave the determinant the name Jacobian in a paper of 1853 [@sylvester1853].

A proof that holds for all maps of class $C^1$ with a nonzero determinant came much later. The usual proofs in the first half of the twentieth century used induction on the dimension and a factorization of the map into simple maps, each of which changes one coordinate. Jacob Schwartz gave a short direct proof in 1954 [@schwartz1954]. He compared the image of a small cube with the parallelepiped of the derivative and used the inverse map for the reverse inequality, as in @sec:cov-theorem.

Laplace computed the value $\int e^{-x^2} \, dx = \sqrt\pi$ in a memoir of 1774 on probability [@laplace1774], and Gauss used the same integral in 1809 for his law of errors [@gauss1809]. The proof by polar coordinates in @prop:gaussian-integral-polar is often credited to Poisson. Ludwig Schläfli wrote a geometry of $n$ dimensions from 1850 to 1852, with the regular polytopes and with volumes on spheres [@schlafli1901]. Few mathematicians of his time took geometry in more than three dimensions seriously, and the work was printed only in 1901, after his death.

## Where it goes

Chapters 12 to 15 integrate over curves and surfaces, which are images of intervals and rectangles under maps. There the factor is the length of a tangent vector, or the area of the parallelogram of two tangent vectors, in place of the absolute value of a determinant. Chapter 16 writes the factor $\det J_{\boldsymbol{\Phi}} \, du_1 \cdots du_n$ as the pull back of a differential form, without the absolute value, and the sign becomes the orientation. The volume N6 Measure proves the change of variables formula for the integral of Lebesgue, where $f$ need only be integrable. In probability, the density of a random vector $\boldsymbol{\Phi}(\mathbf{X})$ comes from the density of $\mathbf{X}$ by the same formula, and the normal distribution in $n$ dimensions is the base of multivariate statistics.

## Other books

[@spivak1965, Chapter 3] proves the change of variables theorem by induction on the dimension with partitions of unity, in a few dense pages. [@munkres1991, Chapter 4] proves it by a factorization of the diffeomorphism into maps that change one coordinate at a time, with full details. [@lebl2023, Chapter 10] treats the theorem with the Jordan measurable sets of Chapter 10 and has many exercises. Mathlib states the theorem for the integral of Lebesgue and a map that is differentiable and one to one on a measurable set, as `MeasureTheory.integral_image_eq_integral_abs_det_fderiv_smul`, and polar coordinates as `integral_comp_polarCoord_symm` [@mathlib2026].
