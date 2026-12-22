---
title: "Quasilinear equations and the Leray-Schauder method"
---

Dip two rings into soap water, one with radius $1$ and one with radius $2$. Hold them level, one above the other, with their centers on a vertical line. Between them hangs a film. Now move the small ring up. The film becomes steeper, above all near the small ring. At the height $1.317$ it is vertical there. If you go on, no film is the graph of a function over the region between the two circles.

::: figure fig:eql-three-films {fig=n11-eql-opening width=0.95}
The film between two rings with the radii $1$ and $2$, cut by a plane through the axis. (a) The height is $0.8$. (b) The height is $\operatorname{arcosh} 2 = 1.317$, and the film is vertical at the small ring. (c) The height is $1.6$. A film still exists, but it is no longer a graph. It has a neck that is thinner than the small ring.
:::

The film is the graph of a solution of an elliptic equation, but the coefficients of this equation depend on the solution. So none of our theorems says that a solution exists, and the rings show that it can fail to exist. What decides it? The answer of this chapter is one word: the slope. If a bound for $|\nabla u|$ can be found *before* a solution is known, then the theorems of Chapters 5, 6 and 9 give all other bounds. A fixed point theorem of Leray and Schauder then turns the bounds into a solution.

Over a round disc, or over any smooth domain that is curved outward everywhere, the bound for the slope is there. So each smooth wire over the boundary of such a domain carries exactly one film that is a graph. In the ring the inner circle is curved the wrong way, and there the slope has no bound.

## Goals

After this chapter you can:

- write the minimal surface equation in two forms and solve it for a film between two rings;
- compare two solutions of a quasilinear equation;
- turn an a priori bound into a solution with the Leray-Schauder theorem;
- find the slope bound from planes at the boundary, and carry it inside with translates;
- explain how the theorem of De Giorgi, Nash and Moser gives the Hölder bound of the gradient;
- prove that the Dirichlet problem for the minimal surface equation is solvable over a uniformly convex domain;
- give two reasons why a quasilinear problem can have no solution;
- compute a film with Newton's method, and see in the numbers that no solution exists.

## Prerequisites

From N7: Schauder's fixed point theorem (@thm:fred-schauder-fixed-point). From Chapter 1: functions with boundary value zero (@prop:esb-zero-boundary). From Chapter 2: the embedding theorem (@thm:esm-embedding) and Poincaré's inequality on balls (@cor:esm-sobolev-poincare). From Chapter 4: the map that makes the boundary flat (@eq:edq-flatten). From Chapter 5: the weak and the strong maximum principle (@thm:emx-weak, @thm:emx-strong). From Chapter 6: compactness in Hölder spaces (@prop:esc-compact), Campanato's characterization (@thm:esc-campanato), solvability (@thm:esc-solvability) and higher derivatives (@thm:esc-higher). From Chapter 9: @lem:edg-caccioppoli and the De Giorgi-Nash-Moser theorem (@thm:edg-holder).

$U$ is always a bounded open subset of $\mathbb{R}^n$, and $g$ is the boundary function. We write $W = \sqrt{1 + |\nabla u|^2}$. As in Chapter 9, $G$ is an energy density, a function of the gradient. $|M|$ is the operator norm of a matrix $M$. A set is *smooth* if its boundary is of class $C^\infty$, and $C^\infty(\bar U)$ is the space of the functions whose derivatives of all orders are continuous on $\bar U$.
