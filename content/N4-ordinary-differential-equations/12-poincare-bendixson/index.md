---
title: "Periodic orbits and the Poincaré-Bendixson theorem"
---

In 1926 the engineer Balthasar van der Pol studied an electric circuit with a triode that keeps oscillating on its own. Its current obeys $x'' - \mu (1 - x^2) x' + x = 0$ with a constant $\mu > 0$. The term $-\mu (1 - x^2) x'$ is a friction that pushes when $|x| < 1$ and brakes when $|x| > 1$. @fig:pbt-opening shows what follows: small oscillations grow, large ones shrink, and all of them settle on one closed orbit, whatever the initial state. Such an isolated closed orbit is a limit cycle. The equation has no formula for its solutions, so how can we prove that the closed orbit exists?

::: figure fig:pbt-opening {fig=n4-pbt-opening width=0.75}
Orbits of the van der Pol system $x' = y$, $y' = -x + (1 - x^2) y$, the case $\mu = 1$. An orbit that starts near the unstable equilibrium $(0, 0)$ spirals out, and an orbit that starts far away spirals in. Both tend to the limit cycle (accent), which reaches $|x| = 2.009$ and has the period $6.663$.
:::

The answer of this chapter is a theorem that holds only in the plane. A solution that stays in a bounded region and does not tend to equilibria must tend to a periodic orbit. This is the theorem of Poincaré and Bendixson. Its proof rests on the Jordan curve theorem: a closed curve cuts the plane into two pieces, and an orbit that has crossed a segment cannot cross it back. To use the theorem we build a trapping region, a bounded set that orbits enter and never leave, and we show that it holds no equilibrium, or only one that repels. The derivative of the return map to a segment then decides whether the periodic orbit attracts, and it turns out to be the exponential of the integral of the divergence over one period.

## Goals

After this chapter you can:

- tell periodic orbits from limit cycles, and find the limit cycles of a system in polar form;
- define the $\omega$-limit set of a solution and prove that for a bounded solution it is nonempty, compact, connected and invariant;
- prove that an orbit meets a transversal segment in a monotone sequence, and that an $\omega$-limit set meets it at most once;
- state and prove the Poincaré-Bendixson theorem, and describe the limit sets that contain equilibria;
- build trapping regions and use them to prove that the van der Pol equation and Sel'kov's model of glycolysis have periodic orbits;
- compute the Poincaré map of a periodic orbit, relate its derivative to the Floquet multipliers and to the divergence, and decide the stability of a limit cycle;
- explain why nothing like the theorem holds in dimension three.

## Prerequisites

From Chapter 3 you need flows, orbits and invariant sets (@def:exu-flow, @def:exu-orbit, @def:exu-invariant), and from Chapter 4 the continuity and differentiability of the flow (@prop:dep-flow-continuous, @thm:dep-differentiable) with Liouville's formula (@thm:dep-liouville). Chapter 5 gives the Floquet multipliers (@def:lvar-floquet-multiplier), Chapter 9 the repelling equilibria (@prop:lzn-repelling), and Chapter 10 the first properties of limit points (@lem:lyap-limit-set). From Chapter 11 we use the closed orbits around equilibria (@thm:phpl-orbit-encloses) and the criterion of Dulac (@thm:phpl-dulac). From N2 you need the Jordan curve theorem (@thm:jordan-curve) and the implicit function theorem (@thm:implicit-function).
