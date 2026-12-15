---
title: A first look at differential equations
---

A cup of tea cools faster when it is hot than when it is warm. A population of bacteria grows faster when it is large. In each case a law of nature does not give the quantity itself. It gives the rate of change of the quantity, in terms of the quantity. An equation of this kind, between an unknown function and its derivative, is a differential equation. @fig:ode-direction-field shows how such an equation looks as a picture: at each point it fixes a slope, and a solution is a curve that follows these slopes.

::: figure fig:ode-direction-field {fig=n1-direction-field width=0.8}
The direction field of $y' = y - x$: at each point $(x, y)$ of the grid, a short segment with the slope $y - x$. The curves are the solutions $y = x + 1 + Ce^x$ for $C = -1, -\tfrac12, -0.1, 0, 0.1, \tfrac12$. The line $y = x + 1$ (the solution with $C = 0$) divides the solutions that rise without bound from those that fall without bound.
:::

The chapter uses the tools of the volume on a new kind of problem. The equation $y' = ky$ has exactly the solutions $Ce^{kx}$, and this one fact covers growth, decay and interest. Two classes of first order equations have solution formulas: the separable equations, with the logistic equation for a population, and the linear equations, with an integrating factor. The equation $y'' + y = 0$ of a spring has exactly the solutions $a \cos x + b \sin x$. This gives a new description of the sine and the cosine. Then comes the main theorem. If the right side satisfies a Lipschitz condition, the initial value problem has exactly one solution on a short interval. The proof builds the solution as the limit of Picard's iterates, with the uniform convergence of Chapter 14. The chapter ends with Euler's method, which follows the slopes in small steps. We prove that its error is at most a constant times the step, and we run a Go program for it and for Heun's method.

## Goals

After this chapter you can:

- draw the direction field of an equation $y' = f(x, y)$, and read the shape of its solutions from it;
- solve $y' = ky$, separable equations and linear equations of first order, and use them for growth, decay, cooling and the logistic model;
- prove that $a \cos x + b \sin x$ are all the solutions of $y'' + y = 0$;
- state and prove the theorem of Picard and Lindelöf, and Grönwall's inequality, and give an equation with more than one solution;
- compute solutions with Euler's and Heun's methods, and bound the error of Euler's method.

## Prerequisites

You need the derivative and its rules from Chapter 7, with the chain rule (@thm:chain-rule) and the derivative of an inverse (@thm:inverse-derivative). From Chapter 8 you need that a function with zero derivative on an interval is constant (@prop:zero-derivative-constant), the sign of the derivative (@prop:derivative-sign-monotone) and the Lipschitz bound (@prop:mvt-lipschitz). You need the integral of a continuous function (@thm:continuous-integrable, @thm:integral-properties) and the fundamental theorem of calculus (@thm:ftc-first, @thm:ftc-second). For the main theorem you need uniform convergence from Chapter 14 (@thm:uniform-limit-continuous, @thm:uniform-limit-integral, @thm:weierstrass-m-test). Taylor's theorem (@thm:taylor-lagrange) gives the error of Euler's method. From Chapter 16 you need $\exp$, $\ln$, $\sin$ and $\cos$ with their derivatives (@thm:exp-derivative, @def:log, @thm:sin-cos-derivatives).
