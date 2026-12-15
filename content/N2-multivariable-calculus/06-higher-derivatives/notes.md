---
title: Notes
---

## History

Euler and Clairaut used the equality $f_{xy} = f_{yx}$ around 1740, in their work on families of curves and on differential forms. Their arguments, and several later ones, took for granted the exchange of two limits, which is the hard part of @thm:schwarz. Hermann Amandus Schwarz gave in 1873 a proof with an explicit hypothesis, the continuity of a mixed partial derivative [@schwarz1873]. In the calculus of Genocchi of 1884, edited with many additions by Giuseppe Peano, Peano showed with an example of the kind of @ex:hder-peano-counterexample that some hypothesis is needed [@genocchi1884].

Laplace used the equation $\Delta u = 0$ for the gravitational potential in the 1780s. Gauss founded the theory of such potentials in a memoir of 1840 [@gauss1840]. He proved that the potential is the average of its values on each sphere in a region free of masses, and that it has no maximum and no minimum there. These are the mean value property of @exr:hder-mean-value-property and the maximum principle of @exr:hder-maximum-principle. The name "harmonic function" came later, in the nineteenth century.

The notation with multi-indices became common in the twentieth century, with the theory of partial differential equations. It turns Taylor's formula in $n$ variables into the formula of one variable with $\alpha$ in place of $k$.

## Where it goes

Chapter 7 uses Taylor's formula of order two to classify critical points: at a point with $\nabla f = \mathbf{0}$, the Hessian matrix decides in most cases between a minimum, a maximum and a saddle, as in @fig:hder-hessian-shapes. Chapter 8 needs maps of class $C^1$ and $C^k$ for the inverse and implicit function theorems. The Laplacian returns in Chapter 15 with the theorem of Gauss, which gives $\int \Delta u = \int \nabla u \cdot \mathbf{n}$, and in the volumes on differential equations with the heat, wave and Laplace equations. The five point formula is the start of the numerical methods for these equations.

## Other books

[@spivak1965, Chapter 2] proves the symmetry of the second derivatives with the double difference, as here. [@rudin1976, Chapter 9] states Schwarz's theorem with weaker hypotheses and gives Taylor's formula for maps of class $C^k$. [@hubbard2015, Chapter 3] treats Taylor polynomials in several variables with multi-indices and many examples. [@axler2001] is a short and readable introduction to harmonic functions, with the mean value property and the maximum principle at the start. [@evans2010, Chapter 2] proves the same results for the Laplace equation in $\mathbb{R}^n$ as part of a course on partial differential equations.
