---
title: Notes
---

## History

Volumes were computed by slices long before there was an integral. Archimedes found the volume of the ball by balancing its slices against those of a cylinder and a cone. Bonaventura Cavalieri stated the principle of @eq:mult-slices in 1635: two solids whose slices at each height have equal areas have equal volumes. Euler and Lagrange computed double integrals as iterated integrals and changed the order freely, without a proof that the order does not matter. Cauchy saw in 1814 that for some functions the two orders give different numbers, the effect of @pit:mult-fubini-unbounded.

A theory of the integral over a region needs a theory of the area of a region. Camille Jordan built it in 1892 [@jordan1892]. He covered a set with the squares of a grid, compared the squares inside the set with the squares that meet it, and called the set measurable when the two totals have the same limit. This is the condition of @def:jordan-measurable that the boundary has content zero. Jordan also proved that the double integral of a function over such a set equals the iterated integral.

Henri Lebesgue measured sets with countably many boxes in his thesis of 1902 [@lebesgue1902], and proved the criterion of @rem:mult-measure-zero. Guido Fubini proved in 1907 that a function that is integrable in the sense of Lebesgue on a product has iterated integrals in both orders, and that they are equal [@fubini1907]. Leonida Tonelli added the version for functions that are not negative in 1909.

The Monte Carlo method was named and first described in print by Nicholas Metropolis and Stanislaw Ulam in 1949 [@metropolis1949]. It came from the computations for the first nuclear weapons, where integrals in many dimensions describe the paths of neutrons. The proof of $\sum 1/n^2 = \pi^2/6$ in @exr:mult-basel is due to Frits Beukers, Eugenio Calabi and Johan Kolk [@beukers1993].

## Where it goes

Chapter 11 changes the variables in a multiple integral, with the absolute value of the Jacobian determinant as the factor, and computes integrals over discs and balls in polar and spherical coordinates. Chapters 12 and 13 integrate over curves and surfaces. The volume N6 Measure builds the integral of Lebesgue (@rem:mult-lebesgue) and proves the theorems of Fubini and Tonelli in full. Probability uses multiple integrals for random vectors with a density, where the expectation of a function of the vector is a multiple integral. The computation of integrals in high dimension is a large subject: quasi Monte Carlo uses points that are spread more evenly than random points, and sparse grids use far fewer points than a product rule.

## Other books

[@spivak1965, Chapter 3] develops the integral on boxes, content zero, Jordan measurable sets and Fubini's theorem in the same order as this chapter, briefly. [@lebl2023, Chapter 10] gives a longer treatment with many exercises, and also proves the criterion of Lebesgue. Mathlib does not define the integral of Riemann on boxes as a separate integral: it works with the integral of Lebesgue, where Fubini's theorem is `MeasureTheory.integral_prod` [@mathlib2026].
