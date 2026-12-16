---
title: "Existence and uniqueness: the Picard-Lindelöf theorem"
---

The equation $y' = y^2$ looks harmless. Its right side is a polynomial, defined and smooth on the whole plane. Yet its solution with $y(0) = 1$ is $1/(1 - t)$, and it goes to infinity at $t = 1$. The solution with $y(0) = 2$ goes to infinity at $t = \tfrac12$, and the one with $y(0) = 4$ at $t = \tfrac14$. @fig:exu-opening shows the three. A smooth equation can have solutions that live only for a finite time, and the time depends on the initial value.

::: figure fig:exu-opening {fig=n4-exu-opening width=0.75}
The solutions $y = c/(1 - ct)$ of $y' = y^2$ with $y(0) = c$ for $c = 1, 2, 4$, and their vertical asymptotes $t = 1$, $\tfrac12$ and $\tfrac14$ (dashed). Each solution exists on $(-\infty, 1/c)$ and goes to infinity as $t \to 1/c$. To the left all three tend to $0$.
:::

N1 and N3 proved that an initial value problem has exactly one solution on a short interval when the right side satisfies a Lipschitz condition. This chapter asks how long the solution lives. It glues the local solutions into one maximal solution, and it proves that a maximal solution ends only by leaving every compact set: it goes to infinity or to the edge of the domain. It shows what happens without the Lipschitz condition, where a solution still exists but may not be unique, and it proves Osgood's sharper condition for uniqueness.

For a system that does not depend on time, the maximal solutions define a flow: a family of maps that move each point along its solution. The flow, its orbits and its invariant sets are the language of Parts III and IV of this volume, on stability and on the plane. The chapter ends with two tools for orbits: a change of the speed, which keeps the orbits, and a first integral, a function that is constant on them.

## Goals

After this chapter you can:

- write a system $\mathbf{x}' = \mathbf{f}(t, \mathbf{x})$ on an open set as an integral equation, and check that its right side is locally Lipschitz;
- state and prove the theorem of Picard and Lindelöf for systems, and prove that two solutions that agree at one time agree wherever both exist;
- prove that each initial value problem has exactly one maximal solution, on an open interval;
- prove that a maximal solution leaves every compact set, and use this to show blow-up or global existence;
- find the many solutions of an equation that is not Lipschitz, and prove uniqueness under Osgood's condition;
- define the flow of an autonomous system, prove $\varphi_t \circ \varphi_s = \varphi_{t + s}$, and compute the time-$t$ map by a program;
- change the time of a system without changing its orbits, and find orbits as level sets of a first integral.

## Prerequisites

From N1, Chapter 17 you need the integral form of an initial value problem, the Lipschitz condition, the theorem of Picard and Lindelöf and Grönwall's inequality (@lem:ode-integral-equation, @def:lipschitz, @thm:picard-lindelof, @thm:gronwall). From N2 you need the chain rule, the mean value inequality on a convex set and flow lines (@thm:chain-rule-rn, @cor:chain-convex-lipschitz, @def:flow-line). From N3 you need compact sets and continuous maps on them (@thm:cpt-heine-borel, @thm:mcont-extreme-value, @cor:mcont-nearest-point), the theorem of Picard and Lindelöf by contractions (@thm:cmap-picard-lindelof, @thm:cmap-picard-local) and Peano's theorem (@thm:asc-peano). Chapter 1 gave the autonomous equations, the fences and the running example $y' = y^2 - t$. Chapter 2 gave the flow $e^{tA}$ of a linear system.
