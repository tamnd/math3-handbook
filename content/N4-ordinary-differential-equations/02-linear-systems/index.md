---
title: Linear systems with constant coefficients and the matrix exponential
---

Two equal masses hang on equal springs, and a weak spring couples them. Pull the first mass down and let it go. The first mass swings, and its swing slowly dies away while the second mass starts to swing. After some time the first mass is almost at rest and the second swings fully. Then the motion passes back. @fig:lsys-opening shows the two positions against time. The system is linear: each acceleration is a fixed combination of the positions. A change of variables turns it into two springs that do not interact, the sum and the difference of the positions, with slightly different frequencies. The slow exchange of the motion is the difference of the two frequencies.

::: figure fig:lsys-opening {fig=n4-lsys-opening width=0.9}
Two masses coupled by a weak spring, with $x_1'' = -x_1 + 0.1(x_2 - x_1)$ and $x_2'' = -x_2 - 0.1(x_2 - x_1)$. At $t = 0$ the first mass is at $1$ and the second at $0$, both at rest. (a) The position $x_1$ of the first mass. (b) The position $x_2$ of the second. The dashed curves are the envelopes $\pm\cos(\delta t)$ and $\pm\sin(\delta t)$ with $\delta = (\sqrt{1.2} - 1)/2$.
:::

This chapter solves all linear systems $\mathbf{x}' = A\mathbf{x} + \mathbf{b}(t)$ with a constant matrix $A$. A1 and A2 gave the tools: the exponential $e^{tA}$, the eigenvalues, and the Jordan form. Here they become a theory of differential equations. The exponential solves the system without a forcing term, and an integral against $e^{(t - s)A}$ adds the forcing. In the plane, the trace and the determinant of $A$ fix the picture of all solutions. An equation of order $n$ with constant coefficients is a system in disguise, so its solutions are sums of terms $t^k e^{\lambda t}$, and a periodic force near a natural frequency gives resonance. The Laplace transform turns the same problems into algebra.

The linear systems are also the first step for the nonlinear ones. Near an equilibrium a nonlinear system looks like its linear part, and Chapter 10 shows when the pictures of this chapter describe it.

## Goals

After this chapter you can:

- write an equation of order $n$ as a system of first order, and set up the systems of springs, circuits and coupled masses;
- prove that $e^{tA}\mathbf{x}_0$ is the only solution of $\mathbf{x}' = A\mathbf{x}$ with $\mathbf{x}(0) = \mathbf{x}_0$;
- compute $e^{tA}$ from eigenvectors, from the Jordan form, and by Putzer's method;
- draw the phase portrait of a planar system and read its type from the trace and the determinant;
- solve a forced system by variation of constants, and find its response to a step and to a periodic force;
- write the general solution of a linear equation of order $n$, find a particular solution by undetermined coefficients, and compute the resonance curve of a spring;
- solve an initial value problem with the Laplace transform.

## Prerequisites

From A1, Chapter 9 you need the matrix exponential and its first properties (@def:matrix-exponential, @thm:exp-diagonal, @thm:linear-ode), and the stability test by the trace and the determinant (@cor:dyn-trace-det). From A2 you need the Cayley-Hamilton theorem (@thm:minp-cayley-hamilton), the exponential of a Jordan block (@thm:jor-exp-block) and the real Jordan form (@thm:jor-real). From N1 you need the Cauchy product of absolutely convergent series (@thm:cauchy-product) and improper integrals, and from N2 Fubini's theorem (@thm:fubini-region). From N3 you need that the space of matrices with the operator norm is complete. Chapter 1 gave the solutions of linear equations of first order, which are the case $n = 1$.
