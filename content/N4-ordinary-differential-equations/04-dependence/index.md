---
title: "Dependence on initial data and Grönwall's inequality"
---

A measurement of a starting state is never exact. Before we trust a solution, we want to know what happens to it when the initial value moves a little. @fig:dep-opening shows the answer for the Lorenz equations, a system of three equations from a model of convection. Two solutions start at points $10^{-8}$ apart. Near the time $18$ their graphs part.

::: figure fig:dep-opening {fig=n4-dep-opening width=0.9}
The first coordinates $x(t)$ of two solutions of the Lorenz equations @eq:dep-lorenz, from two starts $10^{-8}$ apart, for $0 \le t \le 30$. Up to about $t = 15$ the two curves lie on top of each other. The dashed line marks the time $18.2$, where the distance of the two solutions in $\mathbb{R}^3$ first reaches $1$. After that the curves move independently.
:::

The theorems of this chapter say that the picture is not a contradiction. On each bounded interval of time the solution depends continuously on its initial value, and even smoothly when the right side is smooth. The tool is Grönwall's inequality, which N1 used for uniqueness. It bounds how fast a small difference can grow, by a factor $e^{L t}$, and not that it stays small for a long time.

The chapter proves continuous dependence, finds the derivative of a solution with respect to its initial value from a linear system, the variational equation, and proves that the flow of a smooth field is smooth. Liouville's formula gives the determinant of this derivative, and so the change of volume under the flow. The same estimates bound the error of a numerical method and lead to a solver that chooses its own steps. The last section returns to the Lorenz equations and to what a long computation can give.

## Goals

After this chapter you can:

- state and prove Grönwall's inequality with a variable coefficient, and use it to bound the difference of two solutions;
- prove that the domain of the flow is open and that the flow is continuous;
- write down the variational equation along a solution, and solve it in examples;
- prove that the flow of a field of class $C^1$ is of class $C^1$, and find the derivative with respect to a parameter;
- compute the determinant of the derivative of a flow by Liouville's formula, and decide whether a flow keeps area;
- prove that a one-step method of order $p$ has a global error of order $h^p$, and measure the order by a program;
- explain how a solver estimates its error and chooses its steps, and run such a solver;
- explain sensitive dependence on initial conditions, and what it means for a long computation.

## Prerequisites

From N1, Chapter 17 you need Grönwall's inequality and Euler's and Heun's methods (@thm:gronwall, @alg:euler-method, @alg:heun-method). From N2 you need the Jacobian matrix, the chain rule, the mean value inequality, continuous partial derivatives, the divergence and the change of variables in integrals (@def:jacobian-matrix, @thm:chain-rule-rn, @cor:chain-convex-lipschitz, @thm:c1-implies-differentiable, @def:divergence-plane, @thm:change-of-variables). From N3 you need the continuous dependence on the data in its first form (@thm:cmap-dependence) and the derivative of a map between normed spaces (@def:bder-frechet). From A1 you need the determinant and the trace. Chapter 1 gave the classical Runge-Kutta method (@alg:foe-rk4), Chapter 2 the matrix exponential, and Chapter 3 the maximal solution, the flow and the theorem that a maximal solution leaves every compact set (@def:exu-flow, @thm:exu-blowup).
