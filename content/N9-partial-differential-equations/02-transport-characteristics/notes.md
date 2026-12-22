---
title: Notes
---

## History

Euler wrote the balance of mass of a moving fluid as a partial differential equation in a memoir that was printed in 1757. It is the continuity equation of @sec:pfo-continuity, in three space variables [@euler1757]. General methods for equations of the first order came later. Lagrange gave the reduction of an equation of the first order, linear in the derivatives, to a system of ordinary equations in a memoir for the year 1779, printed in 1781 [@lagrange1779]. His method is @exr:pfo-lagrange1779. Monge gave the geometric form: a solution is a surface made of curves, and he called these curves characteristics. Demidov follows this history through the eighteenth and nineteenth centuries [@demidov1982].

The integral equation behind @eq:pfo-lotka is in a paper of Sharpe and Lotka of 1911 on the age distribution of a population [@sharpe1911]. McKendrick wrote the partial differential equation @eq:pfo-age in 1926, in a paper on medical problems [@mckendrick1926].

Courant, Friedrichs and Lewy published their paper on difference equations in 1928, before there were electronic computers [@courant1928]. Their aim was to prove that solutions exist, as limits of solutions on grids. They found that for the wave equation the ratio of the two steps cannot be free. Their condition became a basic rule of numerical computation.

## Where it goes

Chapter 6 solves the wave equation, and @exr:pfo-two-transports shows its first step: in one space dimension the wave operator is a product of two transport operators. Chapter 9 treats the fully nonlinear equations $F(x, u, \nabla u) = 0$. There the slope $\nabla u$ must be carried along the characteristics too, and the system has $2n + 1$ equations. Chapter 10 starts where @thm:pfo-breaking ends, and follows the solution after the time $T$, when it has jumps.

The upwind scheme is the simplest of the methods in which a grid follows the flow of information. Its errors look like diffusion: a step becomes smooth over a width of order $\sqrt{h}$ (@exr:pfo-spread). Schemes with better accuracy at jumps are the subject of books on finite volumes [@leveque2002].

## Other books

[@evans2010, Section 2.1] solves the transport equation with constant velocity and a source, and [@evans2010, Section 3.2] treats the characteristics of fully nonlinear equations, with the local existence theorem. [@john1982, Chapter 1] is a short account of quasilinear equations in two variables, with the geometry of the solution surface. [@strauss2008, Chapter 14] starts from nonlinear equations of the first order and goes on to shock waves. For the numerical side see [@leveque2002].

Mathlib has no theory of partial differential equations of the first order [@mathlib2026]. The parts of this chapter that it contains are from ordinary differential equations and calculus. A function with the derivative $0$ is constant (`is_const_of_deriv_eq_zero`), which is @prop:pfo-constant along one line. The local existence of solutions of $x' = b(x)$ rests on the structure `IsPicardLindelof`. The change of variables is `MeasureTheory.integral_image_eq_integral_abs_det_fderiv_smul`.
