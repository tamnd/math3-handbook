---
title: Hamilton-Jacobi theory
---

For the oscillator, Chapter 8 found canonical coordinates $(\varphi, I)$ in which $H = I$ (@ex:cano-polar). Then $I$ is constant, $\varphi$ grows at a constant rate, and nothing is left to solve. How can we find canonical coordinates in which $H$ depends only on the new momenta?

@fig:hjac-opening shows the idea for a point in a uniform field. Its rising motions with one energy and one horizontal momentum are the rays of a single function $S$. They cross the level curves of $S$ at right angles, as light rays cross wave fronts.

::: figure fig:hjac-opening {fig=c8-hjac-opening width=0.8}
A unit mass in the potential energy $U = y$, with $E = 1$ and the horizontal momentum $0.8$. The rising motions (accent) are the rays of $S = 0.8x - \frac13(1.36 - 2y)^{3/2}$. The black curves are the levels $S = -1.2, -0.8, \dots, 2.4$. The motions turn back at the dashed line $y = 0.68$, where this $S$ ends.
:::

One function of $n$ variables and $n$ constants contains all the motions near a point. It solves a partial differential equation of the first order, the Hamilton-Jacobi equation. For several famous problems this equation splits into equations with one variable each, and integrals solve them. So we solve the Kepler problem a second time, and then the problem of a point attracted by two fixed centers.

## Goals

After this chapter you can:

- make a canonical map from one function;
- write the Hamilton-Jacobi equation of a system, and check if a solution is a complete integral;
- get the motions from a complete integral by Jacobi's theorem;
- compute the action as a function of the end point;
- separate the variables for central fields, for the Kepler problem and for two fixed centers;
- compute the Delaunay variables of an orbit;
- explain wave fronts and rays.

## Prerequisites

From Chapter 8 you need canonical maps (@def:cano-canonical-transformation, @prop:cano-fields), and from Chapter 7 the [[hamiltonian-function|Hamiltonian function]] and Hamilton's equations (@def:hmec-hamiltonian-function, @thm:hmec-hamilton-equations). From Chapter 1 you need the Kepler problem (@thm:nwtn-kepler-orbit, @prop:nwtn-kepler-equation). Section 9.3 uses the first variation of the action (@thm:varp-first-variation), and Section 9.7 the Jacobi metric (@def:varp-jacobi-metric). From G4 we use the canonical form $\omega$ (@thm:dfm-symplectic-canonical) and the lemma of Poincaré (@thm:drc-poincare-lemma). From N2 we use the inverse function theorem (@thm:inverse-function) and the implicit function theorem (@thm:implicit-function).
