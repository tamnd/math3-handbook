---
title: Fourier transform methods and fundamental solutions
---

To solve $u - u'' = f$ on the line, take the transform and divide by $1 + 4\pi^2\xi^2$. N8 did this, and the division was safe, because the divisor is never $0$. Change one sign, and the same method stops. For $-u'' = f$ the divisor vanishes at $\xi = 0$. For $-u'' - u = f$ it vanishes at the two points $\xi = \pm\frac{1}{2\pi}$ (@fig:pfs-opening).

::: figure fig:pfs-opening {fig=n9-pfs-opening width=0.95}
(a) The symbols $4\pi^2\xi^2 + q$ of the operators $-\frac{d^2}{dx^2} + q$ for $q = 1$, $0$ and $-1$. (b) Their reciprocals. For $q = 1$ the reciprocal is bounded. For $q = 0$ it is not integrable near $0$, and for $q = -1$ it is not integrable near $\pm\frac{1}{2\pi} = \pm 0.159$.
:::

Yet all three equations have solutions. More is true. Each linear equation with constant coefficients, in any number of variables and of any order, has a solution for each smooth right side that is $0$ outside a ball. One distribution $E$ with $P(\partial)E = \delta$ gives them all, since $u = E * f$ solves $P(\partial)u = f$. This chapter computes $E$ for heat, waves, steady states and vibrations of one frequency, and then proves that $E$ exists for every operator.

The shape of $E$ tells what the equation does. Where $E$ is not smooth, solutions can have jumps. Where $E$ is $0$, a source is not felt.

## Goals

After this chapter you can:

- turn an equation with constant coefficients into a division, and say where the division fails;
- find the fundamental solutions of the heat equation and of the wave equation in dimensions $1$, $2$ and $3$ by the transform;
- prove that the wave equation has exactly one fundamental solution without a past;
- solve the Helmholtz equation in $\mathbb{R}^3$, and choose the outgoing wave by a condition at infinity;
- prove that each $P(\partial) \ne 0$ has a fundamental solution, by an explicit formula;
- decide from a fundamental solution whether all solutions are smooth;
- compute the speed of the crests and the speed of a packet from the relation between frequency and wave number;
- solve heat, wave and Klein-Gordon equations with periodic data by the fast Fourier transform.

## Prerequisites

From N7 you need distributions on open sets with their derivatives and supports, fundamental solutions (@def:lcvx-fundamental) and the convolution $E * f$ (@prop:lcvx-solve). From N8 you need tempered distributions with their transforms (@prop:tdis-rules, @thm:tdis-isomorphism), the transform of a Gaussian (@thm:ftr-gaussian), and the solution of the wave equation by the factors @eq:fpde-wave-factors. From Chapters 4, 5 and 6 you need the function $\Phi$ (@def:pgn-phi), the heat kernel and Duhamel's formula (@prop:pht-kernel, @thm:pht-duhamel), and the formulas of Kirchhoff and Poisson (@thm:pwv-kirchhoff, @thm:pwv-poisson).

We write $\langle u, \varphi \rangle$ for the value of the distribution $u$ at the test function $\varphi \in C_c^\infty(\mathbb{R}^n)$. It is linear in both places, also for complex functions. N8 writes $u(\varphi)$. The transform is $\hat f(\xi) = \int f(x) e^{-2\pi i x \cdot \xi} \, dx$, without a factor in front. For equations with a time the points of $\mathbb{R}^n \times \mathbb{R}$ are $(x, t)$, and $\Delta$ acts in $x$ only.
