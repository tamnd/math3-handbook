---
title: Variational principles
---

A bead slides without friction on a wire, from rest at the origin to a point that is lower and to the side. Which shape of the wire gives the shortest time? @fig:varp-opening shows three wires from $(0, 0)$ to $(\pi, 2)$, with $y$ measured downward. The straight wire is the shortest, but the bead needs $1.18904$ s on it. On an arc of a cycloid it needs $1.00303$ s. This chapter proves that no other graph is as fast.

::: figure fig:varp-opening {fig=c8-varp-opening width=0.75}
Three wires from the origin to $(\pi, 2)$, in meters, with $g = 9.81$ m/s$^2$: the straight line, the arc of a circle that starts vertically, and the cycloid $x = \theta - \sin\theta$, $y = 1 - \cos\theta$. The dots show the bead on each wire after $0.4$ s and $0.8$ s.
:::

A time, a length or an area that depends on a whole curve is a functional. To find its least value we do what calculus does for a function: we move the curve a little, and we ask that the first change is zero. This condition is a differential equation for the curve. For the integral of the Lagrangian it is Lagrange's equation of Chapter 2. So the motions of mechanics are the solutions of a problem of this kind, and no chart enters its statement. The same idea shows that motions without a potential are geodesics, and that motions of one energy are geodesics of another metric.

## Goals

After this chapter you can:

- compute the first variation of a functional, and say which curves are stationary for it;
- derive the Euler-Lagrange equation and use its first integral;
- solve the brachistochrone problem and the problem of the catenary between two rings;
- state and prove Hamilton's principle, and decide when a motion of the oscillator makes the action least;
- find the stationary curves of a functional under an integral constraint with a multiplier;
- describe free motion as geodesic motion, and the motions of one energy as geodesics of the Jacobi metric;
- compare Hamilton's principle with the principles of Maupertuis and Fermat;
- compute a stationary curve of a discrete action by Newton's method.

## Prerequisites

From Chapter 2 you need Lagrangians on the [[tangent-bundle|tangent bundle]], Lagrange's equations, natural systems and the energy. From Chapter 1 you need the conservation of energy (@thm:nwtn-energy) and the Kepler orbits (@thm:nwtn-kepler-orbit). From N2 you need differentiation under the integral (@lem:li-differentiate-under) and the implicit function theorem (@thm:implicit-function-two-variables). From N4 you need the Picard-Lindelöf theorem (@thm:exu-picard-lindelof). From G4 you need [[riemannian-metric|Riemannian metrics]] and the length of a curve (@def:tlie-riemannian-metric, @def:tlie-length).
