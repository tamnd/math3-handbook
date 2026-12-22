---
title: "Green's functions and Poisson's formula"
---

A solid ball of radius $1$ has the upper half of its surface held at temperature $1$ and the lower half at temperature $0$. After a long time the temperature inside is steady. By symmetry it is $\frac12$ at the center. How warm is the point on the axis halfway between the center and the hot pole? It is $0.8292$, and a formula of one line gives this number. @fig:pgn-hemisphere shows the whole ball.

::: figure fig:pgn-hemisphere {fig=n9-pgn-hemisphere width=0.55}
A cut through the axis of the ball with the upper half of the surface at $1$ and the lower half at $0$. The curves join points of equal temperature. On the axis at height $\frac12$ the temperature is $0.8292$.
:::

Chapter 3 showed that the Dirichlet problem has at most one solution. It did not show that there is one. This chapter finds solutions. It starts from one function, the potential of a point charge. Sums of point charges solve $-\Delta u = f$ in the whole space. A second charge outside a region, placed with care, makes the potential vanish on the boundary. For the half-space and for the ball the place of the second charge is known exactly, and this gives an integral for the solution.

For a general region there is no formula. Perron's method then builds the solution as the largest of all subharmonic functions below the data. It uses the formula for balls and nothing else about the region. The method always gives a harmonic function, but this function need not take the given boundary values. The last part of the chapter finds out when it does.

## Goals

After this chapter you can:

- solve $-\Delta u = f$ in $\mathbb{R}^n$ with the Newtonian potential;
- write a function in terms of its Laplacian and its values and normal derivative on the boundary;
- find the Green's function of a half-space, a quarter-plane and a ball by the method of images;
- solve the Dirichlet problem in a ball for each continuous boundary function;
- compare the values of a positive harmonic function with the best constants;
- turn a problem outside a sphere into one inside it;
- prove that the Dirichlet problem has a solution on each bounded region with regular boundary points;
- give a region and data for which there is no solution;
- compute a Green's function by charges placed outside the region, with a bound for the error.

## Prerequisites

From Chapter 3 you need the mean value property, the maximum principle and Harnack's principle (@thm:plp-mean-value, @thm:plp-strong-maximum, @cor:plp-harnack-principle). @sec:pgn-perron also needs subharmonic functions and their lifts (@def:plp-subharmonic, @prop:plp-lift). From N6 you need polar coordinates, dominated convergence and the derivative of an integral with a parameter (@thm:cvar-polar, @thm:mct-dominated, @thm:mct-parameter-derivative). N4 has the Green's functions of ordinary equations (@thm:bvp-green). N5 has the Poisson integral in the disc (@thm:harm-dirichlet-disc). They serve as examples, and no proof depends on them.

$U$ is a nonempty open set in $\mathbb{R}^n$ with $n \ge 2$, $\partial U$ is its boundary, and $\nu$ is the outward unit normal. $\omega_n$ is the volume of the unit ball, so the unit sphere has the area $n\omega_n$. $M_u(x, r)$ is the mean of $u$ over the sphere $\partial B(x, r)$ (@def:plp-spherical-mean). Functions are real.
