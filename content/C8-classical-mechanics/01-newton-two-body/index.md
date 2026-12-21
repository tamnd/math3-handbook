---
title: Newton's equations and the two-body problem
---

Why do the planets move on ellipses with the sun at a focus? Kepler found the ellipses in the observations of Mars, and Newton explained them by one law of motion and one law of force. Start a body at the distance $1$ from a center that attracts it with the force $1/r^2$, and push it sideways with the speed $1.2$. A computer follows the motion step by step, and the steps fall on an ellipse, as in @fig:nwtn-opening. This chapter proves that they must.

::: figure fig:nwtn-opening {fig=c8-nwtn-opening width=0.8}
The running orbit of the chapter. A unit mass starts at $\mathbf{x}_0 = (1, 0)$ with the velocity $\mathbf{v}_0 = (0, 1.2)$ in the field $-\mathbf{x}/\lvert \mathbf{x} \rvert^3$. The dots are steps of the Runge-Kutta method. The curve is the ellipse $r = 1.44/(1 + 0.44 \cos\theta)$ with the focus $F$ at the center. The dots lie on it to $10^{-6}$.
:::

The chapter starts from Newton's equations, a system of differential equations of second order. The theorems of N4 give a unique motion for each initial position and velocity. Three quantities stay constant along every motion of a closed system: the linear momentum, the angular momentum and the total energy. In a central field the angular momentum keeps the motion in a plane and gives Kepler's law of areas. The energy then reduces the motion to one degree of freedom, a problem that N4 solved in the phase plane.

Two bodies that attract each other move like one body around a fixed center. For the force $1/r^2$ a third constant appears, the Runge-Lenz vector. It points to the nearest point of the orbit, and it gives the orbit with no integration at all. Bertrand's theorem says that only two central forces close all their bounded orbits. The chapter ends with time on the orbit, through Kepler's equation and Newton's method.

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
