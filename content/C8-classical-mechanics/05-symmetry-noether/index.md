---
title: Symmetry and Noether's theorem
---

A point moves in a field of force that does not change when you shift the whole field along the $z$ axis. Then $mz'$, the $z$ part of the momentum, keeps its value on every motion. If the field does not change under rotations about the $z$ axis, the angular momentum about this axis is constant. @fig:symn-opening shows both.

::: figure fig:symn-opening {fig=c8-symn-opening width=1.0}
(a) A field whose potential energy depends only on $x$, drawn by its level lines. It does not change under shifts along $z$, and $mz'$ is the same at each point of the motion. (b) A field that does not change under rotations about the origin. Here the angular momentum $M$ is constant. The dots are the starts.
:::

Chapter 1 proved such laws one at a time, each with its own calculation. This chapter has one theorem for all of them. Emmy Noether published it in 1918: if a one-parameter group of maps of the configuration space keeps the Lagrangian, then a certain function on $TQ$ is constant along every motion, and the theorem gives a formula for it. For a larger group, the constants fit together into one map, the momentum map.

A constant of motion is more than a check of a computation. It removes a degree of freedom. The spherical pendulum has two coordinates, and after we use its symmetry it is a problem on a line. The chapter also shows the limits of the method. Some symmetries of the equations give scaling laws in place of constants. And no symmetry of the space gives the Runge-Lenz vector.

## Goals

After this chapter you can:

- find the cyclic coordinates of a Lagrangian, and choose coordinates that make one cyclic;
- lift a map of $Q$ to $TQ$, and decide whether it is a symmetry of a Lagrangian system;
- state and prove Noether's theorem, and compute the integral of a given symmetry;
- compute the momentum map of a group action, and explain why it is the angular momentum for the group of rotations;
- list the ten integrals of $N$ points, and say which hypothesis gives each of them;
- see the energy as the integral of the shifts of time;
- reduce a system by a cyclic coordinate with Routh's function;
- find how periods scale with the size of an orbit, and use the virial theorem.

## Prerequisites

From G4 you need the [[tangent-bundle|tangent bundle]] (@def:tgt-tangent-bundle), the chain rule (@thm:tgt-chain-rule), flows (@thm:vff-integral-curves), and Chapter 12: [[smooth-group-action|smooth actions]] (@def:lgp-smooth-action), one-parameter subgroups (@def:lgp-one-parameter-subgroup), the exponential map (@thm:lgp-exponential) and the algebra of $SO(3)$ (@prop:lgp-so3-cross). From N4 you need [[first-integral|first integrals]] (@def:exu-first-integral) and the Runge-Kutta method (@alg:foe-rk4). From this volume you need momentum, angular momentum and the Kepler problem of Chapter 1, and Chapter 2: Lagrangian systems (@def:lagm-lagrangian-system), the energy function (@def:lagm-energy-function) and turning frames (@prop:lagm-rotating-frame). You can read this chapter before or after Chapter 3.
