---
title: Notes
---

## History

Partial derivatives came into use in the eighteenth century, in the work of Euler, Clairaut and d'Alembert on mechanics and on the equations of vibrating strings. For a long time they had no separate symbol. The round $\partial$ for a partial derivative, as in $\partial f / \partial x$, became standard after Jacobi used it in his paper of 1841 on the determinants of the partial derivatives of $n$ functions of $n$ variables [@jacobi1841]. These determinants are now called Jacobian determinants, and the matrices of @def:jacobian-matrix carry his name.

For most of the nineteenth century, mathematicians took the existence of the partial derivatives as the definition of differentiability for functions of several variables. Examples such as @ex:tot-bad-function showed that this definition is too weak. In 1911 Fréchet gave the definition of @def:total-derivative, with a linear map and a remainder that is small compared with $\lVert \mathbf{h} \rVert$ [@frechet1911]. The note also shows, with examples of the kind of @exr:tot-frechet-example, that directional derivatives are not enough. In England, W. H. Young had given the same definition a little earlier. His book of 1910 on the fundamental theorems of the differential calculus builds the calculus of several variables on it [@young1910]. This is why the total derivative is often called the Fréchet derivative.

## Where it goes

Chapter 5 proves the chain rule for the total derivative, $D(\mathbf{g} \circ \mathbf{f})(\mathbf{a}) = D\mathbf{g}(\mathbf{f}(\mathbf{a})) \circ D\mathbf{f}(\mathbf{a})$, and the mean value inequality. Chapter 6 takes the derivatives of the partial derivatives, and the second derivatives give Taylor's theorem in several variables. Chapter 7 uses the gradient to find the maxima and minima of functions, and in Chapter 9 the Lagrange multipliers compare the gradient of a function with the gradient of a constraint. Chapter 8 proves the inverse and implicit function theorems, where the derivative is an invertible linear map. Chapter 11 changes variables in integrals with the Jacobian determinant, as the area of @fig:tot-jacobian-grid suggests.

## Other books

[@spivak1965, Chapter 2] defines the derivative as a linear map, proves its uniqueness and @thm:c1-implies-differentiable, and gives more examples. [@rudin1976, Chapter 9] treats the same material for maps between normed spaces. In Mathlib the total derivative is `fderiv`, with the statement `HasFDerivAt`, the directional derivative is `lineDeriv`, the gradient is `gradient`, and a map of class $C^1$ satisfies `ContDiff ℝ 1` [@mathlib2026].
