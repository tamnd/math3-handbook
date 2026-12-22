---
title: "Examples and classification"
---

A thin metal rod lies along the interval $[0, \pi]$, and its two ends are held at temperature $0$. What must you know now to know the temperature at a later time? @fig:pcl-opening shows three rods with different temperatures at the start. The equation of heat is the same for all three, and it does not fix the temperature until the start is given.

::: figure fig:pcl-opening {fig=n9-pcl-opening width=0.95}
Three temperatures of a rod with its ends held at $0$. (a) At the time $t = 0$: $\sin x$, $\sin x + \frac12 \sin 3x$ and $\sin x - \frac12 \sin 2x$. (b) The same rods at $t = 0.4$, when the equation is $u_t = u_{xx}$. The part $\sin 3x$ has almost gone, and the part $\sin 2x$ is small.
:::

A partial differential equation is an equation between a function of several variables and its partial derivatives. For an ordinary equation of order $m$, the value and $m - 1$ derivatives at one point select one solution. For a partial equation the right data depend on the equation: they can be given on the whole boundary, or at one time, or on both. With the wrong data a small error can grow without bound.

This chapter sorts the equations of the volume by the algebra of their highest derivatives. For each type it asks which data give exactly one solution that changes little when the data change little.

## Goals

After this chapter you can:

- find the order of an equation, and its class;
- derive the transport, heat, wave and Laplace equations from a balance law;
- find the type of a second-order equation, and bring it to canonical form in two variables;
- compute a principal symbol and its characteristic surfaces;
- show that the Cauchy problem for the Laplace equation is not well posed;
- prove the Cauchy-Kovalevskaya theorem for linear systems, with the interval of time that the proof gives;
- explain why the heat equation with analytic data can have a divergent power series.

## Prerequisites

From N2 you need Schwarz's theorem (@thm:schwarz), the chain rule (@thm:chain-rule-rn), the inverse function theorem (@thm:inverse-function) and the divergence theorem (@thm:gauss-general). From N4 you need the existence theorem for ordinary equations and the smooth dependence on the initial value (@thm:exu-picard-lindelof, @cor:dep-ck). From N5 you need Cauchy's estimates and series of holomorphic functions (@thm:cif-estimates, @cor:cif-series). Section 1.4 uses the spectral theorem and Sylvester's law of inertia (@thm:spectral-real, @thm:form-sylvester). Section 1.5 uses the heat equation on the circle from N8 (@thm:fwrk-heat), and one exercise uses the reflection principle of N5 (@thm:harm-schwarz-reflection).

Subscripts are partial derivatives: $u_t = \partial u/\partial t$ and $u_{xy} = \partial^2 u / \partial y \, \partial x$. For $x \in \mathbb{R}^n$ the gradient $\nabla u$ and the [[laplacian]] $\Delta u = \sum_j u_{x_j x_j}$ use the space variables only. $U$ is an open set in $\mathbb{R}^n$.
