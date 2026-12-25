---
title: "Hamiltonian mechanics on $T^*Q$"
---

Why does the phase portrait of the pendulum use the angle $q$ and the momentum $p$, and not the angle and the velocity? For the pendulum of @fig:hmec-opening the two pictures differ only by the scale of the vertical axis. For most systems they differ more. A flow in the variables $(q, p)$ keeps the area of every region of states, and in the variables $(q, v)$ it need not. This chapter moves mechanics from the velocities to the momenta.

::: figure fig:hmec-opening {fig=c8-hmec-opening width=0.9}
The phase portrait of the pendulum $H = \frac12p^2 - \cos q$ in the plane of $q$ and $p$. The orbits run clockwise around the state of rest. The separatrix $p = \pm 2\cos(q/2)$ divides the swings (shaded) from the rotations. The states inside it form a region of area $16$.
:::

A momentum is a covector: it eats a velocity and gives a number. So the states $(q, p)$ form the cotangent bundle $T^*Q$. The derivative of $L$ in the velocity carries $TQ$ to $T^*Q$, and it turns Lagrange's equations into Hamilton's equations. They are of first order, and one function $H$ gives all of them. The bundle $T^*Q$ has a $2$-form $\omega$ that every such flow keeps. From this we get Liouville's theorem on the volume of phase space, and Poincaré's theorem that in a bounded region some states come back again and again.

## Goals

After this chapter you can:

- compute the Legendre map of a Lagrangian, and say when it is a bijection with a smooth inverse;
- find the Legendre transform of a convex function, by hand and by Newton's method;
- pass from $L$ to $H$ and back, and write Hamilton's equations of a system;
- explain why these equations have the same form in every chart of $Q$, and read them on the sphere;
- prove that a Hamiltonian flow keeps the volume of phase space, and see how friction shrinks it;
- compute the area of a region of states that a flow carries;
- prove Poincaré's recurrence theorem, and say what it does not claim;
- write the Hamiltonian function of a planet, of a charge in a magnetic field, and of a spherical pendulum.

## Prerequisites

From Chapter 2 you need Lagrange's equations on $TQ$ (@thm:lagm-coordinate-free), natural systems (@def:lagm-natural-system) and the energy function (@def:lagm-energy-function). From G4 you need the [[cotangent-bundle|cotangent bundle]] with its natural charts (@def:tgt-cotangent-bundle), the canonical form $\omega$ (@thm:dfm-symplectic-canonical) and flows (@thm:vff-fundamental-flows). From N4 you need [[hamiltonian-system|Hamiltonian systems]] (@def:lyap-hamiltonian), the variational equation (@thm:dep-differentiable) and the volume of a moving region (@prop:dep-volume). From N2 you need [[convex-function-rn|convex functions]] on $\mathbb{R}^n$ and the change of variables (@thm:change-of-variables).
