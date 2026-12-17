---
title: Beyond the plane
---

The Poincaré-Bendixson theorem says that the bounded solutions of a planar system have simple futures: they settle at equilibria, on periodic orbits, or on chains of equilibria and orbits. Its proof rests on the Jordan curve theorem, and this section shows two systems where that theorem fails and the conclusion fails with it.

## A flow on the torus

The torus $\mathbb{T}^2 = \mathbb{R}^2 / \mathbb{Z}^2$ is the square $[0, 1]^2$ with opposite sides glued. A field on $\mathbb{R}^2$ that is periodic of period $1$ in both variables defines a flow on it. Take the constant field
$$ \theta_1' = 1 , \qquad \theta_2' = a , $$
with the solutions $(\theta_1 + t, \theta_2 + a t)$ taken modulo $1$. It has no equilibria. If $a = p/q$ is rational, every orbit is periodic with the period $q$. If $a$ is irrational, no orbit is periodic, and each orbit is dense in the torus: its points at the times $t = 0, 1, 2, \dots$ lie on the circle $\theta_1 = \theta_1(0)$ at the heights $\theta_2(0) + k a$ modulo $1$, and by @exr:pbt-torus these heights are dense in $[0, 1]$. So $\omega(\boldsymbol{\xi})$ is the whole torus for every $\boldsymbol{\xi}$: a compact invariant set without equilibria that is not a periodic orbit.

The proof of @thm:pbt-monotone breaks here. The circle $\theta_1 = 0$ is a transversal that every orbit crosses once per unit of time, and a closed curve made of an arc of an orbit and a piece of this circle does not separate the torus. So the orbit can come back to the circle on either side of its earlier crossings, and the crossing points do not have to be monotone.

## Three dimensions

In $\mathbb{R}^3$ a closed curve does not separate space at all, and the bounded solutions can be far more complicated. The Lorenz system @eq:dep-lorenz with $\sigma = 10$, $\beta = 8/3$ and $\rho = 28$ has bounded solutions by @prop:dep-lorenz-bounded. All three equilibria are unstable, and the computed solutions neither settle at an equilibrium nor approach a periodic orbit. They wind around one of the two nontrivial equilibria a few times, switch to the other in an order that looks random, and stay close to a set of zero volume, the Lorenz attractor. Nearby solutions separate exponentially fast, as Chapter 4 showed. Tucker proved in 2002 with a computer-assisted proof that the attractor exists and has this sensitive dependence.

The theorem thus marks the line between the plane, where the bounded solutions of autonomous systems are tame, and higher dimensions, where chaos is possible. A forced oscillator such as $x'' + b x' + \sin x = A \cos \omega t$ is a system in the plane, but it is not autonomous. Adding the time as a third variable makes it autonomous in three dimensions, and its solutions can be chaotic.

## Where to go next

This is the last chapter of N4. The volumes that continue its themes are these.

- N10 Dynamical Systems (after N4 and G1) studies flows and maps as objects: structural stability, bifurcations, the Poincaré map in higher dimensions, the horseshoe, the Lorenz attractor and the dynamics on the circle and the torus.
- N9 Partial Differential Equations (after N4 and N8) separates the classical equations into the Sturm-Liouville problems of Chapter 8, and uses the existence theory of Chapter 3 for the characteristics of first-order equations.
- N23 Special Functions (after N4 and N8) develops the functions of Bessel, Legendre, Hermite and Airy from the series solutions of Chapter 6, with their asymptotic forms.
- C8 Classical Mechanics (after N4 and G4) writes the equations of motion as Hamiltonian systems, with the conservation laws of Chapter 11 and the stability theory of Chapter 10.
- C1 Numerical Analysis treats the methods of @sec:foe-numerics in depth, with the control of the step size, stiff equations and the computation of periodic orbits.
- N5 continues the series method of Chapter 6 in the complex domain.

::: check chk:pbt-next
1. For the flow on the torus with $a = 2/3$, what is the period of each orbit, and what is $\omega(\boldsymbol{\xi})$?
2. Which step of the proof of @thm:pbt-poincare-bendixson fails on the torus?
3. Why does the Poincaré-Bendixson theorem not rule out chaos for the forced pendulum?
:::
