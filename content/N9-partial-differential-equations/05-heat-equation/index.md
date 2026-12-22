---
title: "The heat equation and the heat kernel"
---

A small drop of ink falls into a long thin tube of still water. The ink spreads to both sides. How far is it after a time $t$? If it needs an hour for the first centimeter, how long does it need for the second one? @fig:pht-opening shows the answer of this chapter: the width of the cloud grows like $\sqrt t$. So twice the distance takes four times the time.

::: figure fig:pht-opening {fig=n9-pht-opening width=0.8}
The heat kernel $K_t(x) = (4\pi t)^{-1/2} e^{-x^2/(4t)}$ in one space dimension at the times $t = \frac{1}{16}, \frac14, 1, 4$. The area under each curve is $1$. From one curve to the next the time grows by the factor $4$, the width doubles, and the height is halved.
:::

The density of the ink and the temperature of a body obey the same equation, the heat equation. One solution of it, the heat kernel, describes the drop, and sums of drops describe every other start. With the kernel we solve the equation on the whole space, also with sources and on a half-line. Then we ask whether there are other solutions. A maximum principle says no on a bounded set. On the whole space the answer depends on how fast the solution may grow. An example of Tychonoff shows a rod that is at temperature $0$ up to a certain time and then warms up with no cause.

## Goals

After this chapter you can:

- find the heat kernel from the scaling of the equation;
- solve the heat equation on $\mathbb{R}^n$ for bounded data and for data that grow like $e^{a|x|^2}$;
- solve it with a source, by adding the effects of many starts;
- solve problems on a half-line by reflection, and estimate times and depths in the ground;
- prove the maximum principle on a bounded set, and use it to compare solutions;
- say in which class the solution on $\mathbb{R}^n$ is unique, and give an example outside this class;
- prove that solutions are smooth, and explain why time cannot run backward;
- compute solutions with an explicit and an implicit scheme, and bound their errors.

## Prerequisites

From Chapter 1 you need the heat equation as a balance law and the meaning of a well-posed problem (@eq:pcl-heat, @def:pcl-well-posed), and from Chapter 3 the Laplacian of a radial function (@eq:plp-radial-laplacian). From N6 you need dominated convergence, integrals with a parameter, Fubini's theorem, and the Gaussian integral (@thm:mct-dominated, @thm:mct-parameter-derivative, @thm:fub-fubini, @prop:cvar-gaussian). From N5 you need Cauchy's estimates (@thm:cif-estimates), and from N8 the Fourier transform of a Gaussian (@thm:ftr-gaussian). N8 solved the heat equation on the circle by Fourier series (@thm:fwrk-heat).

$x$ is a point of $\mathbb{R}^n$ with $n \ge 1$, and $t$ is the time. $\Delta$ is the Laplacian in $x$ only. We choose the units so that the diffusivity is $1$, and the equation is $u_t = \Delta u$. For the diffusivity $k > 0$, replace $t$ by $kt$ in every formula: if $u(x, t)$ solves $u_t = \Delta u$, then $v(x, t) = u(x, kt)$ solves $v_t = k \Delta v$. Functions are real unless the text says otherwise.
