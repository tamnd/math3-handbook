---
title: Newton's equations and the two-body problem
---

Why do the planets move on ellipses with the sun at a focus? Start a body at the distance $1$ from a center that attracts it with the force $1/r^2$, and push it sideways with the speed $1.2$. A computer follows the motion step by step, and the steps fall on an ellipse, as in @fig:nwtn-opening. This chapter proves that they must.

::: figure fig:nwtn-opening {fig=c8-nwtn-opening width=0.8}
The running orbit of the chapter. A unit mass starts at $\mathbf{x}_0 = (1, 0)$ with the velocity $\mathbf{v}_0 = (0, 1.2)$ in the field $-\mathbf{x}/\lvert \mathbf{x} \rvert^3$. The dots are steps of the Runge-Kutta method. The curve is the ellipse $r = 1.44/(1 + 0.44 \cos\theta)$ with the focus $F$ at the center. The dots lie on it to $10^{-6}$.
:::

Newton's equations are a system of differential equations of second order, and N4 gives a unique motion for each initial state. In a central field the angular momentum keeps the motion in a plane, and the energy reduces it to one degree of freedom. Two bodies move like one body around a fixed center. For the force $1/r^2$ the Runge-Lenz vector gives the orbit with no integration. The chapter ends with Kepler's equation for the time on the orbit.

## Goals

After this chapter you can:

- describe inertial frames and the Galilean group, and say what Galilean invariance forces on the law of force;
- write Newton's equations for a system of points, and prove the conservation of linear momentum, angular momentum and total energy;
- find the period of a motion with one degree of freedom, as that of the pendulum;
- reduce a motion in a central field to the plane and to one degree of freedom with the effective potential;
- reduce the two-body problem to a central problem with the reduced mass;
- solve the Kepler problem with Binet's equation and with the Runge-Lenz vector, and prove Kepler's three laws;
- compute the elements of an orbit from a position and a velocity, and the position at a given time from Kepler's equation.

## Prerequisites

From N4 you need the Picard-Lindelöf theorem (@thm:exu-picard-lindelof), the flow of an autonomous system (@def:exu-flow) and [[first-integral|first integrals]] (@def:exu-first-integral). You also need the method @alg:foe-rk4. From N4, Chapter 11, you need conservative systems in the plane (@def:phpl-conservative), the energy integral (@thm:phpl-energy) and the period of a closed orbit (@prop:phpl-period). From N2 you need the [[centre-of-mass|center of mass]] (@def:centre-of-mass) and [[conservative-field|conservative fields]] (@def:conservative-field, @thm:conservative-iff-path-independent). From A1 you need the [[cross-product|cross product]] and its rules (@def:cross-product, @prop:cross-rules). From S24 you need the [[eccentricity|eccentricity]] and the polar equation of a conic (@thm:fdx-eccentricity, @thm:plr-conic).
