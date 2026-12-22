---
title: "The wave equation: the formulas of d'Alembert, Kirchhoff and Poisson"
---

Pull a guitar string aside at one point and let it go. Which shape does the string have a moment later? Many people draw a smooth arch that swings up and down. The answer is in @fig:pwv-opening: the string is made of straight pieces at each time, and a new straight piece grows between two corners that run apart.

::: figure fig:pwv-opening {fig=n9-pwv-opening width=0.9}
A string on $[0, 1]$ with fixed ends and the wave speed $c = 1$. At $t = 0$ it is pulled to the height $1$ at $x = \frac14$ and starts from rest. The heights are drawn larger than they are, and the dashed line is the shape at $t = 0$. The shapes at the four times come from @prop:pwv-reflection.
:::

This chapter solves the [[wave-equation|wave equation]] $u_{tt} = c^2 \Delta u$ with formulas. On a line the solution is the sum of two waves that run to the left and to the right. In $\mathbb{R}^3$ the means of $u$ over spheres, times the radius, obey the equation of a string, and this gives the value of $u$ at each point. The formula for $\mathbb{R}^2$ comes from the one for $\mathbb{R}^3$.

Two facts have no analogue for heat. Signals have a finite speed: the value at $(x, t)$ depends only on the data at distance at most $ct$ from $x$. And waves in three dimensions pass and leave silence behind. Clap your hands, and a person far away hears one short sound. In a world with two dimensions the sound would have no end.

## Goals

After this chapter you can:

- solve the wave equation on a line, on a half-line and on an interval;
- find the data on which the value at a point depends, and the points that a disturbance can reach;
- turn the wave equation in $\mathbb{R}^3$ into the equation of a string with spherical means;
- solve the wave equation in $\mathbb{R}^3$ and in $\mathbb{R}^2$ for smooth data, and prove that the solution is unique;
- explain why a sound in $\mathbb{R}^3$ has a sharp end and a wave in $\mathbb{R}^2$ has a tail;
- show how a wave can grow at a focus, and prove that it decays like $\frac1t$ in $\mathbb{R}^3$;
- add a source to the equation;
- compute waves with the leapfrog scheme, and say when it is stable.

## Prerequisites

From Chapters 1 and 2 you need the equation of a string (@eq:pcl-wave) and the transport equation (@prop:pfo-source). From Chapter 3 you need spherical means (@def:plp-spherical-mean, @lem:plp-mean-derivative), and from Chapter 5 Duhamel's principle (@def:pht-duhamel). The section on the leapfrog scheme uses the Courant number (@def:pfo-upwind). From N6 you need polar coordinates, dominated convergence and integrals with a parameter (@thm:cvar-polar, @thm:mct-dominated, @thm:mct-parameter-continuity, @thm:mct-parameter-derivative), and from N8 Parseval's identity (@thm:ltwo-parseval-fejer).

$x$ is a point of $\mathbb{R}^n$, $t$ is the time, and $\Delta$ and $\nabla$ act on $x$ only. In this chapter $g$ is the initial value and $h$ the initial speed, so $u(x, 0) = g(x)$ and $u_t(x, 0) = h(x)$. N8 writes $f$ and $g$ for them. The speed of the waves is $c > 0$. "Of class $C^2$ on $\mathbb{R}^n \times [0, \infty)$" means that all derivatives of $u$ up to the order $2$ exist for $t > 0$ and extend to continuous functions for $t \ge 0$. $B(x, r)$ is the open ball, $\partial B(x, r)$ its sphere, and $M_u(x, r)$ the mean of $u$ over this sphere. Functions are real.
