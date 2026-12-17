---
title: "Stability and Lyapunov functions"
---

A pendulum with friction swings back and forth with smaller and smaller swings, and it comes to rest hanging down. We cannot solve its equation, but we can see why it comes to rest: friction takes energy away, and the only state with the least energy is the rest at the bottom. @fig:lyap-opening shows this. The orbit crosses the level curves of the energy inwards, and the energy falls to $0$. This chapter turns the argument into a method. A function that decreases along the solutions near an equilibrium proves that the equilibrium is stable, and often that it attracts the nearby solutions. We never compute a solution.

::: figure fig:lyap-opening {fig=n4-lyap-opening width=1.0}
The damped pendulum $x_1' = x_2$, $x_2' = -\sin x_1 - \frac14 x_2$ from the point $(0, 1.9)$. Left: the orbit (accent) and the level curves $E = 0.25, 0.75, 1.25, 1.75$ of the energy $E = \frac12 x_2^2 + 1 - \cos x_1$. Right: $E$ along the solution. Since $\dot E = -\frac14 x_2^2$, the energy decreases, and it is flat for a moment each time the orbit crosses the $x_1$ axis.
:::

Aleksandr Lyapunov introduced such functions in his thesis of 1892 [@lyapunov1992]. Chapter 9 decides stability from the linearization, when its eigenvalues lie off the imaginary axis. Lyapunov's method also works when they lie on it, and it gives regions in the basin of an equilibrium, not only small neighbourhoods. For linear systems a quadratic Lyapunov function exists whenever the origin is asymptotically stable, and the Lyapunov equation computes it. LaSalle's invariance principle [@lasalle1960] proves attraction when the function decreases only weakly, as for the pendulum. Gradient systems and Hamiltonian systems come with a natural Lyapunov function. Chetaev's theorem proves instability with a function that grows.

## Goals

After this chapter you can:

- define stable, asymptotically stable and unstable equilibria, and decide them for linear systems in the plane;
- compute the derivative $\dot V$ along solutions, and prove stability and asymptotic stability with a Lyapunov function;
- find a region in the basin of attraction from a sublevel set, and estimate the basin on a grid;
- solve the Lyapunov equation $A^{\mathsf T} P + PA = -Q$, and use it to prove asymptotic stability from the linearization;
- prove LaSalle's invariance principle and use it when $\dot V$ vanishes on a set larger than the equilibrium;
- use the function $V$ of a gradient system and the Hamiltonian $H$ of a Hamiltonian system to decide stability;
- prove instability with Chetaev's theorem.

## Prerequisites

From Chapter 3 you need the flow (@def:exu-flow) and its group property (@thm:exu-flow), invariant sets (@def:exu-invariant), first integrals (@def:exu-first-integral) and the fact that a bounded maximal solution exists for all time (@thm:exu-blowup). From Chapter 4 you need that the flow is continuous (@prop:dep-flow-continuous), and from Chapter 2 the matrix exponential and the classification of linear systems in the plane (@thm:lsys-classification). From A1 you need positive definite matrices and their tests (@thm:positive-definite-tests). From N2 you need the chain rule and the second derivative test (@thm:second-derivative-test-rn). Chapter 9 helps but is not needed: we quote its theorem on attracting equilibria in words.
