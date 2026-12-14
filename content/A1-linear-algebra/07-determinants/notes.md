---
title: Notes
---

## History

Determinants are older than matrices by more than 150 years. They came from the solution of systems of equations, long before anyone wrote the coefficients as a table. In Japan, Seki Takakazu described determinants of small sizes in 1683, as a tool to eliminate unknowns from systems of polynomial equations [@oconnor1996]. In Europe, Gottfried Leibniz wrote to Guillaume de l'Hôpital in 1693 about three linear equations in two unknowns. He numbered the coefficients with two indices, as we do, and he gave the condition for a solution, which is a $3 \times 3$ determinant equal to 0. The letter was published only in the nineteenth century, so it had no effect at the time.

Gabriel Cramer published his rule in 1750, in a book on algebraic curves, to find the curve of a given degree through given points. He described the terms of the numerators and denominators and their signs by a count of inversions, which is @def:permutation-sign. Alexandre-Théophile Vandermonde was the first to study determinants as functions in their own right, in a paper of 1771. Pierre-Simon Laplace gave the expansion by minors in 1772, in a more general form than @prop:cofactor-expansion. In 1773 Joseph-Louis Lagrange computed the volume of a tetrahedron with $3 \times 3$ determinants, the first link between determinants and volume.

Carl Friedrich Gauss used the word determinant in 1801, for a number that decides the properties of a quadratic form; it was not our determinant in general. Augustin-Louis Cauchy gave the word its present meaning in 1812. In the same memoir he wrote the entries in a square table with two indices, studied the sign of a permutation, and proved the product rule @thm:det-product. Jacques Binet found the product rule at the same time. Carl Gustav Jacobi wrote on the determinants of functions in 1841, the determinants that change variables in integrals. In the same year Arthur Cayley put a determinant between two vertical bars, the notation with bars of this chapter. Charles Dodgson, better known as the author Lewis Carroll, published his condensation method in 1867 [@dodgson1867], the method of @exr:dodgson-condensation.

The nineteenth century wrote thousands of papers on special determinants. Thomas Muir collected them in a history in four volumes, from the beginnings to 1900 [@muir1906]. In the twentieth century the order of the subject turned around. Matrices and linear maps came first, and the determinant became one property of a square matrix, the number of @thm:det-unique.

## Where it goes

@thm:change-of-basis shows that the matrices $A$ and $S^{-1}AS$ describe the same linear map in two bases. They have the same determinant, by the product rule, so a linear map from a space to itself has a determinant that does not depend on the basis. Chapter 8 looks for the numbers $\lambda$ for which $A - \lambda I$ is singular. By @thm:det-invertible these are the roots of $\det(A - \lambda I)$, a polynomial in $\lambda$ of degree $n$, and @eq:det-formula is the way to see that it is a polynomial. Chapter 11 measures a parallelogram in $\mathbb{R}^3$ or any $k$-dimensional parallelepiped in $\mathbb{R}^n$ with $\sqrt{\det(A^{\mathsf T}A)}$, as @pit:volume-not-dimension says.

In calculus of several variables, the change of variables in a double or triple integral multiplies by the absolute value of a determinant, the Jacobian determinant of the change. The reason is @thm:det-volume applied to the best linear approximation of the change on each small cell. In numerical work a determinant is rarely the right tool. A matrix with a small determinant can be far from singular, and Chapter 13 measures the distance to the singular matrices with the condition number instead. In combinatorics, determinants count families of paths that do not meet, as in @exr:lindstrom-gessel-viennot, and spanning trees of graphs.

## Other books

[@axler2024, Chapter 9] defines the determinant of an operator with alternating multilinear forms, as @thm:det-unique does with rows, and proves the product rule from that definition; read it after Chapter 6 of this volume. [@strang2023, Chapter 5] starts from the same three rules and gives many examples of the cofactor formula, of Cramer's rule and of volumes. [@hoffmankunze1971, Chapter 5] treats determinants over a commutative ring, with the uniqueness theorem and the permutation formula in full detail. [@higham2002, Chapter 1] compares Cramer's rule with elimination when the computer rounds.
