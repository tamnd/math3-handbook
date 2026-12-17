---
title: Circle homeomorphisms and the rotation number
---

Kick a pendulum, or any oscillator with its own rhythm, at regular times. If the oscillator completes the fraction $\omega$ of its cycle between two kicks, and each kick advances or delays its phase a little, how many cycles does it complete per kick in the long run? Without kicks the answer is $\omega$. With kicks, @fig:rotn-opening shows that the answer stays at the rational value $\frac12$ while $\omega$ runs over a whole interval, and at $\frac13$, $\frac25$ and every other fraction on smaller intervals. The graph of the answer against $\omega$ is a staircase with infinitely many steps.

::: figure fig:rotn-opening {fig=n10-rotn-opening panels=1 width=0.8}
The rotation number $\rho$ of the circle map $x \mapsto x + \omega + \frac{1}{2\pi} \sin 2\pi x$ against $\omega \in [0, 1]$, computed at $1201$ values of $\omega$ from orbits of $2000$ steps. The function is constant on an interval at each rational value: on $[0.4630, 0.5370]$ it equals $\frac12$, and the steps at $\frac13$ and $\frac25$ have the widths $0.0306$ and $0.0102$. The steps at $0$ and $1$ have the width $\frac{1}{2\pi} = 0.159$ inside $[0, 1]$.
:::

The phase of the oscillator lives on a circle, and the kick defines a homeomorphism of the circle. This chapter studies such maps. Poincaré attached to each of them a number, the rotation number, which measures the mean rotation along an orbit. It is the same for all orbits, it does not change under a change of coordinates, and it decides much of the dynamics. When it is rational, the map has periodic orbits, and every orbit tends to one. When it is irrational, the map behaves like a rotation by this number, up to a monotone change of coordinates. Denjoy showed that a smooth enough map is then conjugate to the rotation. For a family of maps, the rotation number as a function of the parameter is a devil's staircase, like the Cantor function of N3. A last section ties the rotation number to the continued fractions of T1.

## Goals

After this chapter you can:

- lift a circle homeomorphism to an increasing map of the line, and recognize circle homeomorphisms in the Arnold family and in the Prüfer angle of N4;
- prove that the rotation number exists, compute it with an error at most $1/n$, and use its invariance under conjugacy and its continuity;
- prove that a rational rotation number $p/q$ means periodic orbits of prime period $q$, ordered as for the rotation, which attract all other orbits;
- build Poincaré's semiconjugacy to the rotation when the rotation number is irrational, and describe Denjoy's example with a wandering interval;
- prove Denjoy's theorem, that a $C^2$ diffeomorphism with an irrational rotation number is conjugate to the rotation;
- explain mode locking and the devil's staircase of the Arnold family, and compute Arnold tongues by bisection;
- relate the closest returns of a rotation to the continued fraction of its angle.

## Prerequisites

From Chapter 1 you need the lift and the degree of a circle map (@def:orb-lift, @prop:orb-lift-exists, @def:orb-degree), the rotations and their dense orbits (@thm:orb-irrational-rotation), conjugacy (@def:orb-conjugacy) and $\omega$-limit sets (@def:orb-omega-limit). From N4 you need the Prüfer angle (@def:strm-pruefer) and the comparison of solutions (@lem:strm-angle-comparison). From N3 you need the Cantor set (@thm:cpt-cantor-set), the total variation (@def:bv-variation) and the Cantor function (@prop:bv-cantor-function). The last section uses the continued fractions of T1.
