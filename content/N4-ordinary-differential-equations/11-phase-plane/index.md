---
title: "The phase plane"
---

A pendulum without friction obeys $x'' = -\sin x$, and no formula in elementary functions gives its solutions. Still, @fig:phpl-opening shows all of them at once. Each curve is an orbit in the plane of the angle $x$ and the velocity $y = x'$. The closed curves are swings back and forth, the wavy curves above and below are rotations over the top, and the accent curves through the saddles at $(\pm\pi, 0)$ separate the two kinds of motion. This chapter teaches how to draw such a picture for a system $x' = f(x, y)$, $y' = g(x, y)$ from the equations, and how to prove what the picture shows.

::: figure fig:phpl-opening {fig=n4-phpl-opening width=1.0}
Orbits of the pendulum $x' = y$, $y' = -\sin x$ on $[-3\pi, 3\pi] \times [-3, 3]$. The closed orbits surround the rest points $(2k\pi, 0)$ (dots). The separatrices (accent) join the saddles $((2k + 1)\pi, 0)$ (open circles) on the level $\tfrac12 y^2 - \cos x = 1$. Outside them the pendulum goes over the top: to the right above the axis, to the left below it.
:::

Chapter 2 drew the portraits of linear systems, and Chapter 3 proved that orbits do not cross. Chapters 9 and 10 study one equilibrium at a time, by its linearization and by Lyapunov functions. Here we look at the whole plane. The nullclines cut the plane into regions where the field points into a fixed quadrant. For a particle in a potential well and for the predators and prey of Lotka and Volterra, a first integral shows that the orbits are closed curves, and an integral gives their periods. The index of a curve counts the turns of the field along it. It is an integer that does not change under deformation, so it gives global facts from local ones: every periodic orbit surrounds equilibria whose indices add up to $1$. Last, the criterion of Bendixson and Dulac rules out periodic orbits with Green's theorem. Chapter 12 then proves the theorem of Poincaré and Bendixson, which finds periodic orbits.

## Goals

After this chapter you can:

- draw the phase portrait of a planar system by hand, from its equilibria, their types, its nullclines and the direction of the field in each region, and check it with a program;
- use the energy of $x'' = -V'(x)$ to read the portrait from the graph of $V$, and compute the period of a closed orbit as an integral;
- prove that all orbits of the Lotka-Volterra system in the open quadrant are closed, and compute the averages of the populations over a period;
- compute the index of a closed curve, prove that it does not change under a homotopy that avoids equilibria, and compute it as a sum of turning angles;
- find the index of each type of equilibrium, and use the sum theorem to show that a periodic orbit must surround equilibria of total index $1$;
- rule out periodic orbits for gradient systems and with a Dulac function.

## Prerequisites

From Chapter 2 you need the types of planar linear systems (@thm:lsys-classification), from Chapter 3 orbits (@def:exu-orbit, @prop:exu-orbits-disjoint) and first integrals (@def:exu-first-integral, @ex:exu-pendulum-energy), and from Chapter 1 the Runge-Kutta method (@alg:foe-rk4). The linearization of Chapter 9 decides the type of an equilibrium, and we use it in that form. From N2 you need the winding number (@def:winding-number, @thm:winding-integer), the Jordan curve theorem (@thm:jordan-curve) and Green's theorem in its flux form (@prop:green-flux-form).
