---
title: Boundary integral equations for Laplace's equation
---

The temperature in a plate is constant in time, and we know it on the edge. What is it at a point inside? A harmonic function has to be found in a region with two dimensions. This chapter finds it from a function on the edge, which has one dimension. @fig:layr-ellipse shows an example with 32 points on the edge.

::: figure fig:layr-ellipse {fig=n24-layr-ellipse width=0.8}
An ellipse with 32 nodes on its edge, and level lines of the harmonic function $e^x \cos y$ inside. The program of @sec:layr-opening knows only the values of the function at the 32 nodes.
:::

The idea is old. A distribution of charges on a curve has a potential, and this potential is harmonic off the curve. So we look for a distribution that gives the right values on the edge. This condition is an integral equation on the curve. For a smooth curve and the right kind of distribution its kernel is continuous, and Fredholm's alternative decides if there is a solution. In this way we solve the problem with given values on the edge, inside and outside, and the problem with a given flow through the edge.

The second half of the chapter studies the operator $K$ of this equation. There is one distribution of a unit charge on the curve that gives a constant potential inside. It defines a number, the logarithmic capacity of the curve. The operator $K$ is not symmetric, but with a second scalar product it becomes symmetric. So all its eigenvalues are real, and the classical series of Carl Neumann converges. The last section goes to surfaces in $\mathbb{R}^3$ and to curves with corners.

## Goals

After this chapter you can:

- write a harmonic function as the sum of two potentials of densities on the edge;
- compute the limits of a double layer and of a single layer potential from the two sides of a curve;
- turn the Dirichlet problem and the Neumann problem, inside and outside, into equations of the second kind, and say when they have a solution;
- write a short program that solves such an equation, and know where its answer is good;
- find the equilibrium density and the logarithmic capacity of a disc and of an ellipse;
- prove that the eigenvalues of $K$ are real, compute them for an ellipse, and solve the Dirichlet problem by a convergent series;
- say which steps change on a surface in $\mathbb{R}^3$, and what goes wrong at a corner.

## Prerequisites

The main tool is Fredholm's alternative for weakly singular kernels (@thm:fdet-weak-compact, @thm:fdet-alternative). From N2 you need Green's theorem in the form with a flux (@prop:green-flux-form), the Jordan curve theorem (@thm:jordan-curve) and the inverse function theorem (@thm:inverse-function). From N5 you need the mean value theorem, the maximum principle and the uniqueness in the Dirichlet problem (@thm:harm-mean-value, @thm:harm-maximum, @cor:harm-uniqueness).

@sec:layr-neumann-poincare uses the spectrum of a compact operator and Gelfand's formula (@thm:fred-spectrum, @thm:sptr-gelfand). @sec:layr-surfaces uses Fredholm operators, the implicit function theorem and the theorem of Arzelà and Ascoli (@def:fred-operator, @prop:fred-ideal, @thm:implicit-function, @thm:asc-arzela-ascoli). From N6 you need monotone and dominated convergence, integrals with a parameter polar coordinates and the change of variables (@thm:mct-monotone, @thm:mct-dominated, @thm:mct-parameter-derivative, @thm:cvar-polar, @thm:cvar-change-of-variables).

Functions have complex values if the text does not say "real". The words of @thm:harm-maximum are about real functions, and we use them for the real and the imaginary part. A function that is called harmonic on an open set has continuous derivatives of all orders there. The symbol $\nabla$ is the gradient, and a dot is the scalar product without a complex conjugate.
