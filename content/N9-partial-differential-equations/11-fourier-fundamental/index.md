---
title: Fourier transform methods and fundamental solutions
---

To solve $u - u'' = f$ on the line, take the transform and divide by $1 + 4\pi^2\xi^2$. N8 did this, and the divisor is never $0$. For $-u'' = f$ the divisor vanishes at $\xi = 0$, and for $-u'' - u = f$ at the two points $\xi = \pm\frac{1}{2\pi}$ (@fig:pfs-opening). The method stops.

::: figure fig:pfs-opening {fig=n9-pfs-opening width=0.95}
(a) The symbols $4\pi^2\xi^2 + q$ of the operators $-\frac{d^2}{dx^2} + q$ for $q = 1$, $0$ and $-1$. (b) Their reciprocals. For $q = 1$ the reciprocal is bounded. For $q = 0$ it is not integrable near $0$, and for $q = -1$ it is not integrable near $\pm\frac{1}{2\pi} = \pm 0.159$.
:::

Yet all three equations have solutions. More is true: each linear equation $P(\partial)u = f$ with constant coefficients has one for each smooth $f$ that is $0$ outside a ball. A distribution $E$ with $P(\partial)E = \delta$ gives them all by $u = E * f$. This chapter computes $E$ for heat, waves, steady states and vibrations of one frequency, and then proves that $E$ exists for every operator.

The shape of $E$ tells what the equation does. Where $E$ is not smooth, solutions can have jumps. Where it is $0$, a source is not felt.

## Goals

After this chapter you can:

- find the fundamental solutions of the heat equation and of the wave equation in dimensions $1$, $2$ and $3$ by the transform, and prove that the wave equation has only one without a past;
- solve the Helmholtz equation in $\mathbb{R}^3$, and choose the outgoing wave by a condition at infinity;
- prove that each $P(\partial) \ne 0$ has a fundamental solution, by an explicit formula;
- decide from a fundamental solution whether all solutions are smooth;
- compute the speed of crests and packets from the relation between frequency and wave number, and solve periodic problems by the fast Fourier transform.


## Prerequisites

From N7 you need distributions with their derivatives and supports, fundamental solutions (@def:lcvx-fundamental) and the convolution $E * f$ (@prop:lcvx-solve). From N8 you need tempered distributions with their transforms (@prop:tdis-rules, @thm:tdis-isomorphism), the transform of a Gaussian (@thm:ftr-gaussian) and the factors of the wave equation (@eq:fpde-wave-factors). From Chapters 4, 5 and 6 you need the function $\Phi$ (@def:pgn-phi), the heat kernel (@prop:pht-kernel), and the formulas of Kirchhoff and Poisson (@thm:pwv-kirchhoff, @thm:pwv-poisson).

We write $\langle u, \varphi \rangle$ for the value of the distribution $u$ at the test function $\varphi \in C_c^\infty(\mathbb{R}^n)$. It is linear in both places, also for complex functions. N8 writes $u(\varphi)$. The transform is $\hat f(\xi) = \int f(x) e^{-2\pi i x \cdot \xi} \, dx$, without a factor in front. For equations with a time the points of $\mathbb{R}^n \times \mathbb{R}$ are $(x, t)$, and $\Delta$ acts in $x$ only.
