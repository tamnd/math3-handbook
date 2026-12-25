---
title: Rigid bodies
---

Hold a book shut with a rubber band and throw it so that it turns about one of its three axes. About the longest axis it turns quietly, and about the axis through the covers it does so too. About the third axis it does not: the book flips over in the air, as in @fig:rigb-opening. You cannot stop this by a more careful throw. Why?

::: figure fig:rigb-opening {fig=c8-rigb-opening width=1.0}
A box thrown about its middle axis (arrow), at four times. The arrow is fixed in the box and starts near the vertical direction of the angular momentum. After the time $T_f$ between two flips it points down, although no force turns the box over.
:::

The positions of a body that turns about a fixed point form the group $SO(3)$. A motion is a curve in this group, and its velocity is a vector, the angular velocity. The body can measure this vector, and so can an observer in space, and they find two different answers. In the frame of the body, the free motion follows three equations found by Euler. They have two constants, and the two constants answer the question about the book. With gravity the body becomes a top. Then the symmetries of Chapter 5 give enough constants for the symmetric top, and they say how fast it must spin to stand upright.

## Goals

After this chapter you can:

- describe the position of a rigid body by a rotation, and by Euler angles where they work;
- pass between the angular velocity in the body and in space;
- compute an inertia tensor, and move it to another fixed point;
- derive Euler's equations and use their two integrals;
- decide which rotations of a free body are stable, and compute the time between two flips;
- reduce the symmetric top to one degree of freedom, and find the speed at which it stands upright;
- compute a rotation so that the result stays a rotation.

## Prerequisites

From G4 you need [[lie-group|Lie groups]]: the manifold $SO(3)$ (@thm:smf-so3), its Lie algebra as the cross product (@prop:lgp-so3-cross), Rodrigues' formula (@prop:lgp-rodrigues) and unit quaternions (@thm:lgp-su2-so3). From A1 you need [[principal-axes|principal axes]] (@cor:principal-axes). From N2 you need the [[moment-of-inertia|moment of inertia]] (@def:moment-of-inertia) and the [[centre-of-mass|center of mass]] (@def:centre-of-mass). From N4 you need stability (@def:lyap-stable), the theorems of Lyapunov and Chetaev (@thm:lyap-stability, @thm:lyap-chetaev) and the motion in a well (@prop:phpl-period). From this volume you need [[angular-momentum|angular momentum]] (@def:nwtn-angular-momentum), [[natural-mechanical-system|natural systems]] (@def:lagm-natural-system) and [[dalembert-principle|d'Alembert's principle]] (@thm:lagm-dalembert). From this volume you also need Noether's theorem (@thm:symn-noether).
