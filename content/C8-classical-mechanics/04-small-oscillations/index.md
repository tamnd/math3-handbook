---
title: Small oscillations
---

Pull the two bobs of a double pendulum a little to one side and let go. The motion usually looks irregular, but two starts are special. If the lower rod leans $\sqrt2$ times as far as the upper one, to the same side, both rods swing together in one slow rhythm. If it leans $\sqrt2$ times as far to the other side, they swing against each other in one faster rhythm. @fig:sosc-opening shows both patterns. Every small motion is close to a sum of these two.

::: figure fig:sosc-opening {fig=c8-sosc-opening width=0.95}
The two patterns of a double pendulum with equal masses and equal rods near rest, in the unit of time with $g/\ell = 1$. Each picture shows seven positions of the rods, spaced equally in time over half a period, with the angles enlarged. (a) In the slow pattern both rods lean to the same side. (b) In the fast pattern they lean to opposite sides.
:::

This chapter explains such patterns for every system near an equilibrium. First we find out when a system stays near its equilibrium. Then we replace the energy by its quadratic part, and linear algebra splits that part into independent oscillators, one for each degree of freedom. We compute them for pendulums, a chain of masses and a molecule, and ask how a stiffer spring or a constraint changes them. In the last two sections a force, or a change of the system itself, acts in a fixed rhythm. The second kind can drive a swing, or hold a pendulum upside down.

## Goals

After this chapter you can:

- find the equilibria of a natural system, and prove stability at a strict minimum;
- write the linear equations near an equilibrium from two symmetric matrices;
- compute the normal modes and frequencies, and recognize a zero mode;
- explain beats, and find their period;
- bound the lowest frequency, and say how a stiffer spring or a constraint moves the frequencies;
- find the response to a periodic force, at resonance and away from it;
- decide the stability of an equation $q'' = -c(t)q$ with a periodic coefficient from one trace.

## Prerequisites

From Chapter 2 you need [[natural-mechanical-system|natural mechanical systems]] (@def:lagm-natural-system), their equations of motion (@eq:lagm-natural-equations) and their energy (@thm:lagm-energy). From A1 you need the [[quadratic-form|quadratic form]] of a symmetric matrix, [[positive-definite|positive definite]] matrices, the [[cholesky-factorization|Cholesky factorization]], the spectral theorem (@thm:spectral-real) and the [[rayleigh-quotient|Rayleigh quotient]] (@def:rayleigh-quotient). From N4 you need [[resonance|resonance]] (@prop:lsys-resonance), the [[linearization|linearization]] at an equilibrium (@def:lzn-linearization), the theorems of Lyapunov and Chetaev (@thm:lyap-stability, @thm:lyap-chetaev), and the [[monodromy-matrix|monodromy matrix]] (@def:lvar-monodromy) with [[hill-equation|Hill's equation]] (@thm:lvar-hill).
