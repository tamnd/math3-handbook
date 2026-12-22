---
title: Lagrangian mechanics on TQ
---

Which coordinates describe a pendulum? The bob has two coordinates in its plane, but the rod ties them together, and one angle is enough. A double pendulum needs two angles. An angle has no beginning and no end, so the two angles are a point of a torus, and a motion is a curve on it, as in @fig:lagm-opening. This chapter writes mechanics on such spaces.

::: figure fig:lagm-opening {fig=c8-lagm-opening width=0.8}
The space of the positions of a double pendulum is a torus. The angle $\theta_1$ of the upper rod runs around the axis, and the angle $\theta_2$ of the lower rod runs around the tube. The curve is the motion that starts at rest at $\theta_1 = 2.5$, $\theta_2 = 2$ (dot), for $0 \le t \le 12$. Its hidden parts are dashed.
:::

Newton's equations contain the unknown force of the rod. D'Alembert's principle removes it: the rod does no work on the displacements that it allows. What remains is one equation for each coordinate, and all of them come from one function $L = T - U$ on the tangent bundle. The form of these equations is the same in every chart. So $L$ gives the energy, the forces in a turning frame, and the force of a magnetic field. At the end we compute the double pendulum, and we meet a motion that no computer can follow for long.

## Goals

After this chapter you can:

- find the configuration space of a system with constraints, and choose coordinates on it;
- say when a constraint is ideal, and compute its force with multipliers;
- write Lagrange's equations of a system from its kinetic and potential energy;
- explain why the equations do not depend on the chart, and when they are a vector field on $TQ$;
- use the energy function, and say when it is $T + U$;
- find the forces in a turning frame, and the equilibria of a bead on a turning hoop;
- write the Lagrangian of a charge in an electromagnetic field;
- compute a motion, and test it with the energy and with the residual of the equations.

## Prerequisites

From G4 you need [[regular-level-set|regular level sets]] (@thm:sie-regular-level-set), the [[tangent-bundle|tangent bundle]] with its natural charts (@def:tgt-tangent-bundle, @eq:tgt-natural-chart), the chain rule (@thm:tgt-chain-rule), integral curves (@thm:vff-integral-curves) and the [[riemannian-metric|Riemannian metric]] (@def:tlie-riemannian-metric). One exercise uses the Frobenius theorem (@thm:frb-frobenius). From N2 you need [[lagrange-multiplier|Lagrange multipliers]] (@thm:lagrange-several-constraints) and the [[curl|curl]] (@def:curl). From N4 you need [[first-integral|first integrals]] (@def:exu-first-integral), conservative systems (@thm:phpl-energy), Lyapunov's theorem (@thm:lyap-stability) and the Runge-Kutta method (@alg:foe-rk4). From Chapter 1 of this volume you need Newton's equations, kinetic and potential energy, and the pendulum.
