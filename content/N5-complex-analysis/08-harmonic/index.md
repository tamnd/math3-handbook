---
title: Harmonic functions and the Dirichlet problem in the disc
---

Heat a thin metal plate in the shape of a disc. Hold one arc of its edge at the temperature $1$ and the rest of the edge at $0$, and wait. The temperature $u$ settles to a steady state. In the steady state each point has the average temperature of the points around it, and $u$ is a [[harmonic-function]]: $\Delta u = 0$ inside the disc. The question is to find $u$ from its values on the edge. @fig:harm-opening shows the answer.

::: figure fig:harm-opening {fig=n5-harm-opening width=0.5}
The steady temperature $u$ in the unit disc when the arc $0 < \theta < 2\pi/3$ of the edge is held at $1$ and the rest of the edge at $0$. The curves are the level curves $u = 0.1, 0.2, \dots, 0.9$. Each is an arc of a circle through the two ends $1$ and $e^{2\pi i/3}$ of the hot arc. At the centre, $u(0) = 1/3$, the share of the edge that is hot.
:::

This is the Dirichlet problem: find a function that is harmonic in a region and has given values on the boundary. Complex analysis solves it for the disc. The reason is that harmonic functions in the plane are the real parts of holomorphic functions. The first section proves this on simply connected regions, and shows that it fails for $\log |z|$ on the punctured plane.

From the Cauchy integral formula we get the mean value property: the value at the centre of a disc is the mean of the values on its edge. The maximum principle follows, and with it the uniqueness of the solution. The mean value formula has a weighted form for every point of the disc. The weight is the Poisson kernel, and the formula with this weight is the Poisson integral. It gives the solution of the Dirichlet problem in the disc for each continuous function on the edge.

The last three sections draw consequences. Harnack's inequality bounds a positive harmonic function on a disc by its value at the centre. A continuous function with the mean value property is harmonic, and this leads to the reflection principle of Schwarz. The last section turns to physics: temperatures, electric potentials and the flow of a fluid around a disc.

## Goals

After this chapter you can:

- find a harmonic conjugate of a harmonic function, and say when one exists;
- use the mean value property and the maximum principle to prove uniqueness for the Dirichlet problem;
- solve the Dirichlet problem in the disc with the Poisson integral, and find a holomorphic function from its real part;
- use Harnack's inequality and the reflection principle;
- describe a plane flow by a complex potential;
- compute the Poisson integral with the trapezoid rule, and compare it with a relaxation on a grid.

## Prerequisites

From N2 you need the [[laplacian]] and harmonic functions (@def:harmonic), with the Laplacian in polar coordinates (@eq:hder-polar-laplacian). From N3 you need that a continuous periodic function is a uniform limit of trigonometric polynomials (@cor:sw-trigonometric). From Chapter 1 you need the [[cauchy-riemann-equations]] (@thm:hol-cr-sufficient, @cor:hol-harmonic-parts). From Chapter 3 you need primitives on a [[simply-connected-region]] (@thm:cint-simply-connected) and integrals over circles (@prop:cint-circle-powers). From Chapter 4 you need the [[cauchy-integral-formula]], the Taylor coefficients (@eq:cif-coefficients), integrals with a holomorphic parameter (@prop:cif-integral-holomorphic) and the [[identity-theorem]].
