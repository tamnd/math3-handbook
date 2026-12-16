---
title: First-order equations and their solution methods
---

An equation of first order $y' = f(t, y)$ gives the slope of the unknown curve at each point of the plane. N1 solved two classes of such equations by a formula, the separable and the linear ones, and drew the field of slopes for the rest. Most equations have no formula for their solutions. Even then, the field of slopes says much about them. In @fig:foe-opening the field of $y' = y^2 - t$ sorts the solutions into two kinds. The solutions of the first kind turn down and then follow the lower half of the parabola $t = y^2$ for all time. The solutions of the second kind turn up and leave the picture in finite time. One solution, in the accent colour, separates the two kinds.

::: figure fig:foe-opening {fig=n4-foe-opening width=0.8}
The direction field of $y' = y^2 - t$, the parabola $t = y^2$ where the slope is $0$ (dashed), and seven solutions. The solutions below the accent curve fall into the region along $y = -\sqrt{t}$ and stay there. The solutions above it go to infinity in finite time. The accent curve starts at $y(0) = 0.7290$ and follows $y = \sqrt{t}$.
:::

This chapter collects the methods for equations of first order. Some of them give formulas. An exact equation is the condition that a function is constant along the solution, so its solutions are the level curves of a potential, as in N2. A substitution turns a homogeneous equation into a separable one, and a Bernoulli equation into a linear one. A Riccati equation such as $y' = y^2 - t$ becomes a linear equation of second order. This explains the separating solution of @fig:foe-opening, which comes from the Airy function.

Other methods give a picture in place of a formula. The isoclines organize the direction field. For an autonomous equation $y' = f(y)$ the whole behaviour of the solutions sits on one line, the phase line, with the equilibria as its marked points. When $f$ depends on a parameter, the equilibria can appear, merge and vanish. These are the bifurcations, and they explain why a fishery can collapse when the catch grows a little. The last section solves equations by a program, with the classical Runge-Kutta method. The later chapters use this method for all their computed pictures.

## Goals

After this chapter you can:

- set up an equation of first order from a model of cooling, mixing, falling or growth, and tell the general solution from a particular one;
- sketch the solutions from the isoclines, and trap solutions between fences;
- test an equation for exactness, find its potential, and find an integrating factor that depends on one variable;
- solve homogeneous, Bernoulli and Riccati equations by a substitution;
- draw the phase line of an autonomous equation and decide which equilibria attract;
- find the saddle-node, transcritical and pitchfork bifurcations of a family, and draw its bifurcation diagram;
- solve an equation by Euler's, Heun's and the Runge-Kutta method, and compare their errors.

## Prerequisites

From N1, Chapter 17 you need the direction field, separable and linear equations, the theorem of Picard and Lindelöf and Euler's and Heun's methods (@def:ode-first-order, @def:solution-ivp, @prop:ode-separable, @thm:linear-first-order, @thm:picard-lindelof, @alg:euler-method, @alg:heun-method). From N2 you need partial derivatives, Schwarz's theorem, the implicit function theorem in two variables and conservative fields with the Poincaré lemma (@thm:schwarz, @thm:implicit-function-two-variables, @def:conservative-field, @thm:poincare-lemma). From N3 you need the continuous dependence of the solution on its initial value (@thm:cmap-dependence). Chapter 3 proves the existence results of this chapter again for systems, and Chapter 4 analyses the errors of the methods of @sec:foe-numerics.
