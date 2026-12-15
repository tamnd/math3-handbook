---
title: Curves
---

A satellite moves along its orbit, a pen moves across a page, and a particle in a field moves through space. At each time $t$ the moving point has a place $\boldsymbol{\gamma}(t)$ in $\mathbb{R}^2$ or $\mathbb{R}^3$. The map $t \mapsto \boldsymbol{\gamma}(t)$ is a curve, and its derivative is the velocity of the point. From the velocity we get the length of the path, and from the change of the direction we get how much the path bends. @fig:cur-curve-velocity shows a curve with its velocity at a few times.

::: figure fig:cur-curve-velocity {fig=n2-curve-velocity width=0.7}
The curve $\boldsymbol{\gamma}(t) = (t^2, t^3 - t)$ for $-1.4 \le t \le 1.4$, with its velocity $\boldsymbol{\gamma}'(t) = (2t, 3t^2 - 1)$ drawn as an arrow at five times. The curve passes through the point $(1, 0)$ twice, at $t = -1$ and at $t = 1$, with two different velocities.
:::

This chapter is about functions of one variable with values in $\mathbb{R}^n$. Most of the work is done coordinate by coordinate with the calculus of N1, and the norm of Chapter 1 joins the coordinates together. We define the length of a curve as the supremum of the lengths of the polygons inscribed in it. For a curve with a continuous derivative, we prove that the length is the integral of the speed. Then we measure the bending of a curve by its curvature, and the twisting of a space curve by its torsion. The last section closes a loop with N1. The parameter $t$ of the point $(\cos t, \sin t)$ is the length of the arc from $(1, 0)$, so the number $\pi$ of N1 is half the circumference of the unit circle.

## Goals

After this chapter you can:

- compute the velocity, the speed and the tangent line of a parametrized curve, and decide whether it is regular;
- compute the length of a curve with the integral of its speed, and explain why the definition by inscribed polygons gives this integral;
- reparametrize a regular curve by arc length;
- compute the curvature of plane and space curves, the osculating circle, the Frenet frame and the torsion.

## Prerequisites

From N1 you need the derivative and the chain rule (@def:derivative, @thm:chain-rule), the derivative of an inverse function (@thm:inverse-derivative), the Riemann integral and its sums (@def:riemann-integral, @thm:riemann-sums-converge), and the fundamental theorem of calculus (@thm:ftc-first, @thm:ftc-second). The last section uses the sine, the cosine and the number $\pi$ of N1 (@def:sin, @def:cos, @def:pi).

From A1 you need the cross product (@def:cross-product). From Chapter 1 you need the norm and the Cauchy-Schwarz inequality (@def:euclidean-norm, @eq:rn-cauchy-schwarz), and from Chapter 2 the uniform continuity of continuous functions on a closed interval (@thm:uniform-continuity-rn).
