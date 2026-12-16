---
title: Notes
---

## History

Leonhard Euler solved the linear equations of any order with constant coefficients and the right side zero in a paper printed in 1743 [@euler1743]. He reduced the problem to the roots of an algebraic equation, the characteristic equation of @sec:lsys-order-n.

Michael Deakin traces the Laplace transform from Euler, who in 1737 looked for solutions of differential equations in the form of integrals, to Gustav Doetsch, in whose work the transform took its modern shape [@deakin1981; @deakin1982]. Pierre-Simon Laplace built his Théorie analytique des probabilités of 1812 on generating functions, and transforms of this kind appear there as tools of probability [@laplace1812]. In a later paper Deakin shows that the transform of @def:lsys-laplace was first used in its modern form by Harry Bateman in 1910, and that Doetsch codified it in the 1920s. In those years the engineers still solved their initial value problems by the operational calculus of Oliver Heaviside, and the transform replaced it only later [@deakin1992].

E. J. Putzer published his method in 1966, with the title "Avoiding the Jordan canonical form in the discussion of linear systems with constant coefficients" [@putzer1966]. The title states the aim of @prop:lsys-putzer: a formula for $e^{tA}$ that needs only the eigenvalues and the Cayley-Hamilton theorem.

Cleve Moler and Charles Van Loan wrote a survey of the ways to compute the exponential of a matrix in 1978, and returned to it twenty-five years later [@molervanloan2003]. The series, the methods by eigenvectors and the Jordan form all fail for some matrices, as @exr:lsys-dubious shows for the series. Their conclusion favours scaling and squaring with Padé approximation.

## Where it goes

Chapter 3 proves existence and uniqueness for nonlinear systems by Picard iteration, of which @exr:lsys-picard-series is the linear case. Chapter 5 treats linear systems with variable coefficients, where @pit:lsys-variable-coefficients shows that the exponential no longer works and the fundamental matrix and the Wronskian take its place. Chapter 7 solves boundary value problems with Green's functions, which do for boundary conditions what the impulse response does for initial values. Chapter 9 linearizes a nonlinear system at an equilibrium, and the classification of @thm:lsys-classification then describes the portrait near the equilibrium, for the types that are not borderline. Chapter 10 studies stability with Lyapunov functions, and the stable linear systems of @sec:lsys-planar give its first examples. C1 computes $e^{tA}$ in floating point. N9 treats the heat equation as a linear system of infinite dimension, solved by an exponential of the Laplace operator.

## Other books

[@hirsch2013, Chapters 2 to 6] develop planar linear systems, their phase portraits and the trace-determinant plane, and then the higher dimensions with the Jordan form. [@teschl2012, Chapter 3] gives the matrix exponential, the linear autonomous systems and the equations of order $n$, with the Jordan form. [@molervanloan2003] compares the algorithms for $e^{tA}$. In Mathlib the exponential of a matrix is `NormedSpace.exp`. The facts used in the chapter are `Matrix.exp_diagonal`, `Matrix.exp_blockDiagonal`, `Matrix.exp_add_of_commute` and `hasDerivAt_exp_smul_const`, the derivative of $t \mapsto e^{tA}$. The product of a matrix and a vector is `Matrix.mulVec`. Mathlib has no classification of planar systems, no Putzer formula and no Laplace transform of functions on $[0, \infty)$ [@mathlib2026].
