---
title: Where to go next
---

You can now separate convex sets in a space of functions, write the dual of a problem, and say which hypothesis closes the gap. You can split a problem with resolvents, find the minimal face of a semidefinite program, and count the steps of an interior point method. These skills open several roads. Two of the volumes below start from this book. The others start elsewhere, and this book makes a part of them easier. The text says what each of them needs.

## First-Order Methods

Chapter 5 proves that the splitting methods converge, with a rate for each, and it does not ask which method is the fastest. C31 asks this question. It fixes what a method may learn in one step, proves lower bounds for all methods of this kind, and finds methods that reach them. Its milestone is the optimal rate for smooth convex functions: an accuracy of order $L \lVert x_0 - x^* \rVert^2/k^2$ after $k$ gradient steps, with the exact constant from the method of Kim and Fessler. C31 needs this book and P3 Probability Theory.

## Semidefinite Programming and Sums of Squares

Chapters 8 and 9 give the geometry and the duality of semidefinite programs. C32 uses them on polynomials. A polynomial that is a sum of squares is nonnegative, and a semidefinite program can look for the squares. The milestone of C32 is Putinar's theorem on positive polynomials, with the convergence of Lasserre's hierarchy of semidefinite programs. It also has the theta number of a graph and the rounding of a semidefinite solution to a cut of a graph. C32 needs this book, C7 Combinatorial Optimization and G7 Algebraic Varieties.

## Combinatorial Optimization and integer programs

Chapter 7 is about the size and the shape of a linear program. C7 asks when a linear program solves a problem in whole numbers. It treats paths, flows, matchings and matroids through their polyhedra. Its milestone is a tour that is at most $3/2$ times as long as the shortest one, for distances that obey the triangle inequality. C7 needs C4, D3 Graph Theory and D12 Algorithms, and not this book. C33 Integer Programming needs C7. It adds the geometry of lattices, and its milestone is the theorem of Lenstra with its improvement by Reis and Rothvoss: integer programs in a fixed dimension have polynomial algorithms.

## Convex Geometry

Chapter 1 uses the support function and the polar of a convex set, and Section 11.7 uses the volume of a convex set to build a barrier. G26 studies the volume itself. How does the volume of $sA + tB$ depend on $s, t \ge 0$? The answer is a polynomial, and its coefficients are the mixed volumes. The milestone of G26 is the inequality of Alexandrov and Fenchel between them. G26 needs N6 Measure, and not this book.

## Optimal Transport

Section 4.7 proves the duality of Kantorovich on a compact metric space, as an example of the theorem of Fenchel and Rockafellar. N21 starts from there. When the cost is the squared distance and the first measure has a density, the best plan is a map, and this map is the gradient of a convex function. The square root of the least cost is then a distance between measures. N21 studies this distance and follows gradient flows in this space of measures. N21 needs N17 Calculus of Variations, P3 Probability Theory and G8 Riemannian Geometry, and not this book.

## Calculus of Variations

The direct method takes a minimizing sequence, finds a weak limit, and uses lower semicontinuity. Chapters 2 and 5 use it for convex functions. N17 treats integrands that are convex only in the gradient, or not even in it, and asks whether the minimizers are smooth. Its milestone is the solution of Hilbert's 19th problem by De Giorgi and Nash. N17 also has optimal control and the equations of Hamilton and Jacobi. It needs N11 Elliptic Equations and C8 Classical Mechanics.

## Semigroups and evolution equations

Section 5.9 solves the equation $x' \in -Ax$ in a Hilbert space for a maximally monotone operator $A$. If $A$ is linear and self-adjoint, the solution is $e^{-tA}x_0$, and N12 Spectral Theory defines this function of $A$ by the spectral theorem for unbounded operators. N12 needs N8 Fourier Analysis. N22 Evolution Equations starts from the theorem of Hille and Yosida on semigroups in a Banach space, and goes on to equations of waves, heat and fluids. Its last chapter is on gradient flows. N22 needs N11 and N13.

## Control Theory

A problem of control minimizes a cost over the inputs of a differential equation. The unknown is a function, so the duality of Chapter 4 applies when the cost and the constraints are convex. C24 treats linear systems, feedback, the quadratic regulator and filtering. Its milestone is the maximum principle of Pontryagin, which gives the multiplier of a control problem as the solution of a second differential equation. C24 needs C4, N10 Dynamical Systems and P4 Stochastic Processes, and not this book.

## Other books

Each of these books covers a part of the ground of this one, or goes further.

- R. T. Rockafellar, *Convex Analysis*, has the theory in $\mathbb{R}^n$ with great care for relative interiors, recession and polyhedral sets.
- R. T. Rockafellar and R. J.-B. Wets, *Variational Analysis*, continues Chapter 6 in $\mathbb{R}^n$: normal cones, epi-convergence and set-valued maps, with long notes on the sources.
- H. H. Bauschke and P. L. Combettes, *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*, continues Chapter 5, with many splitting methods and their proofs.
- Yu. Nesterov, *Lectures on Convex Optimization*, has both sides of the subject, the first-order methods with their lower bounds and the self-concordant barriers of Chapter 11.
- A. Ben-Tal and A. Nemirovski, *Lectures on Modern Convex Optimization*, shows with many examples from engineering which problems are conic programs, and continues Chapter 8 with programs whose data are not known exactly.
- J. Renegar, *A Mathematical View of Interior-Point Methods in Convex Optimization*, is short and tells the story of Chapters 11 and 12 with an inner product that changes from point to point.

Reread your own notes with one question in mind. For each duality theorem, which set must be closed, and which hypothesis makes it closed?
