---
title: Distributions and the Frobenius theorem
---

A vector field gives a line at each point, and Chapter 5 showed that these lines are always tangent to curves. A field of planes asks for surfaces instead. The horizontal planes $dz = 0$ of $\mathbb{R}^3$ are tangent to the planes $z = c$. The planes $\ker(dz - y \, dx)$ tilt more and more as $y$ grows, and no surface, however small, is tangent to them. @fig:frb-opening shows the two fields of planes. The theorem of Frobenius says that the Lie bracket decides between them.

::: figure fig:frb-opening {fig=g4-frb-opening width=1.0}
Two fields of planes in $\mathbb{R}^3$. (a) The horizontal planes $dz = 0$ at a grid of points, stacked into the surfaces $z = c$. (b) The planes $\ker(dz - y \, dx)$ at the same points. Each contains the direction of $\partial/\partial y$, and its slope in the direction of $x$ is $y$, so the planes turn as $y$ grows. No surface is tangent to them.
:::

Section 11.1 defines a distribution, a smooth field of $k$-planes, and gives the examples of the chapter. Section 11.2 defines integral manifolds and involutive distributions, and proves that a distribution with integral manifolds is involutive. For the kernel of a $1$-form $\theta$ it turns involutivity into the equation $\theta \wedge d\theta = 0$. Section 11.3 proves the Frobenius theorem by induction from the flow box theorem of Chapter 5, and proves that commuting independent fields are coordinate fields.

Section 11.4 glues integral manifolds into the leaves of a foliation. Its examples are the spheres about the origin, the Kronecker lines on the torus and the Reeb foliation of the solid torus. Section 11.5 applies the theorem to the total equations $u_x = f$, $u_y = g$. Section 11.6 turns to the case where the theorem fails: the planes of a car that drives and steers, and Chow's theorem that brackets let the car reach every position.

## Goals

After this chapter you can:

- decide whether a field of planes is involutive, by brackets of a local frame or by $\theta \wedge d\theta = 0$;
- prove the Frobenius theorem from the flow box theorem, and find flat charts in examples;
- straighten a family of commuting independent fields into coordinate fields;
- describe the leaves of the foliations by spheres, by Kronecker lines and of Reeb;
- solve a compatible total equation $u_x = f$, $u_y = g$, and test the compatibility condition;
- compute the sideways motion of a parking car as a bracket, and state Chow's theorem;
- test involutivity and follow plane fields by computer.

## Prerequisites

Chapter 5: flows, the Lie bracket, the gap of four flows, commuting flows and the flow box theorem. Chapter 3: immersed submanifolds, the rank theorem and the dense line on the torus. Chapter 6: subbundles. Chapter 8: the exterior derivative and its invariant formula. Chapter 10: the Poincaré lemma. From N2, closed $1$-forms and the equality of mixed partial derivatives.
