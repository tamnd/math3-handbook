---
title: Transport equations and the method of characteristics
---

A factory lets out a puff of smoke, and a steady wind of 3 m/s carries it along a straight road. A station 900 m down the road measures the concentration of the smoke. It measures now what the factory let out 300 seconds ago. The concentration $u(x, t)$ depends on two variables, and it satisfies a partial differential equation, $u_t + 3u_x = 0$. But an observer who moves with the wind sees no change at all. @fig:pfo-opening shows both points of view.

::: figure fig:pfo-opening {fig=n9-pfo-opening width=0.95}
(a) A profile $g$ moves to the right with the speed $b = 1$ and keeps its shape; the times are $0$, $1$ and $2$. (b) The $(x, t)$ plane. The solution $u(x, t) = g(x - bt)$ is constant along each line $x = \xi + bt$, and the thick line carries the peak.
:::

This chapter solves equations of the first order in this way. Such an equation prescribes the derivative of $u$ along a family of curves, so on each curve it is an ordinary differential equation. N4 gives the existence of the curves and their smooth dependence on the starting point.

Now let the speed depend on $u$ itself: the large values move faster than the small ones. The curves are still straight lines, but they are no longer parallel, and two of them can meet. For the smooth start $u(x, 0) = \frac{1}{1 + x^2}$ and the equation $u_t + uu_x = 0$, a smooth solution exists until $t = \frac{8}{3\sqrt3} = 1.5396$ and no longer. How can one find this number, and what goes wrong there? The central theorem of the chapter answers both questions.

## Goals

After this chapter you can:

- solve $u_t + b \cdot \nabla u = f - cu$ with constant $b$ and $c$, and explain the formula by following a moving point;
- solve a transport equation with a variable velocity through the flow of the velocity field;
- set up the characteristic system of a quasilinear equation, and decide whether data on a curve or a surface determine a solution near a point;
- find the time at which the solution of $u_t + a(u)u_x = 0$ breaks, and prove that no $C^1$ solution goes further;
- solve the continuity equation with the Jacobian determinant of a flow, and find the growth rate of a population with ages;
- say in what sense $g(x - bt)$ solves the transport equation when $g$ has jumps;
- program the upwind scheme, prove its error bound, and choose its time step.

## Prerequisites

From Chapter 1 you need the words linear and quasilinear (@def:pcl-order-linear) and the derivation of the transport equation from a balance law (@sec:pcl-models).

From N4 you need flows (@def:exu-flow, @thm:exu-flow), uniqueness for initial value problems (@lem:exu-uniqueness), and the smooth dependence of solutions on the initial value (@cor:dep-ck). You also need Liouville's formula (@thm:dep-liouville). From N2 you need the chain rule and the inverse function theorem (@thm:inverse-function). @sec:pfo-continuity uses the change of variables of N6 (@thm:cvar-change-of-variables), and @sec:pfo-generalized uses [[mollifier|mollifiers]] (@prop:lsp-mollify). Fubini's theorem, dominated convergence, Grönwall's inequality and @lem:li-differentiate-under are used as well.

Points of $\mathbb{R}^n$ are in plain italic, as in all later volumes, and $\nabla u$ is the gradient in the space variables $x$ only. All functions are real.

We say that $u$ is of class $C^1$ on $\mathbb{R}^n \times [0, T)$ if all its first partial derivatives exist and are continuous there, with the derivative in $t$ from the right at $t = 0$. Such a function has a $C^1$ extension to $t < 0$, by $u(x, -t) = 2u(x, 0) - u(x, t)$ for $0 < t < T$. So the chain rule holds up to $t = 0$. On $[0, \infty) \times [0, \infty)$ the same is meant at both edges.
