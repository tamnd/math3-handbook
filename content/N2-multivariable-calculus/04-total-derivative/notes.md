---
title: Notes
---

## History

Partial derivatives came into use in the eighteenth century, in the work of Euler, Clairaut and d'Alembert on mechanics and on the equations of vibrating strings. For a long time they had no separate symbol. The round $\partial$ for a partial derivative, as in $\partial f / \partial x$, became standard after Jacobi used it in his paper of 1841 on the determinants of the partial derivatives of $n$ functions of $n$ variables [@jacobi1841]. These determinants are now called Jacobian determinants, and the matrices of @def:jacobian-matrix carry his name.

In the nineteenth century the definition of differentiability for several variables was not settled, and many texts built the differential from the partial derivatives. In a paper of 1912, Fréchet used the function $\sqrt{|xy|}$ to show that this is not enough [@frechet1912]. This function is continuous, and its two partial derivatives at the origin are 0, but it has no total derivative there. The definition of @def:total-derivative, with a linear map and a remainder that is small compared with $\lVert \mathbf{h} \rVert$, is in the textbooks of Stolz [@stolz1893] and Pierpont [@pierpont1905]. Fréchet found it again in two notes of 1911, and at first he thought that it was new [@frechet1911]. In his paper of 1912 he wrote that W. H. Young was the first to show all its advantages, in his book of 1910 and in some papers [@young1910]. Fréchet then extended the definition to functions on spaces of functions, and this is why the total derivative is often called the Fréchet derivative.

## Where it goes

Chapter 5 proves the chain rule for the total derivative, $D(\mathbf{g} \circ \mathbf{f})(\mathbf{a}) = D\mathbf{g}(\mathbf{f}(\mathbf{a})) \circ D\mathbf{f}(\mathbf{a})$, and the mean value inequality. Chapter 6 takes the derivatives of the partial derivatives, and the second derivatives give Taylor's theorem in several variables. Chapter 7 uses the gradient to find the maxima and minima of functions, and in Chapter 9 the Lagrange multipliers compare the gradient of a function with the gradient of a constraint. Chapter 8 proves the inverse and implicit function theorems, where the derivative is an invertible linear map. Chapter 11 changes variables in integrals with the Jacobian determinant, as the area of @fig:tot-jacobian-grid suggests.

## Other books

[@spivak1965, Chapter 2] defines the derivative as a linear map, proves its uniqueness and @thm:c1-implies-differentiable, and gives more examples. [@rudin1976, Chapter 9] treats the same material for maps between normed spaces. In Mathlib the total derivative is `fderiv`, with the statement `HasFDerivAt`, the directional derivative is `lineDeriv`, the gradient is `gradient`, and a map of class $C^1$ satisfies `ContDiff ℝ 1` [@mathlib2026].
