---
title: Summary
---

- A holonomic constraint is an equation $\mathbf{g}(\mathbf{x}) = \mathbf{c}$ at a regular value. The positions form a manifold $Q$, and generalized coordinates are its charts (@def:lagm-configuration-space, @def:lagm-generalized-coordinates).
- An ideal constraint does no work on virtual displacements. This holds exactly when $m\mathbf{x}'' - \mathbf{F}$ is normal to $Q$ (@thm:lagm-dalembert). Multipliers give the force (@prop:lagm-constraint-force).
- With $L = T - U$ the principle becomes Lagrange's equations @eq:lagm-lagrange, one for each coordinate (@prop:lagm-lagrange-equations).
- A Lagrangian is a function on $TQ$. The equations have the same form in every chart (@thm:lagm-coordinate-free). If $W$ is invertible, they are a vector field on $TQ$ (@prop:lagm-second-order-field).
- The energy function is constant when $L$ does not depend on $t$ (@thm:lagm-energy). It is $T + U$ for a natural system.
- A turning frame adds the Coriolis force and the centrifugal force (@prop:lagm-rotating-frame). The bead on a hoop leaves the bottom when $\Omega^2 > g/R$ (@prop:lagm-hoop).
- A term $e\,\mathbf{A} \cdot \mathbf{v}$ gives the magnetic force (@prop:lagm-lorentz). A term $df/dt$ gives no force (@prop:lagm-gauge).
- The energy and the residual test a computed motion (@alg:lagm-double-pendulum, @alg:lagm-residual). They do not remove the sensitive dependence of the double pendulum.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $Q$, $q = (q^i)$ | the configuration space and its coordinates | @sec:lagm-opening |
| $\mathbf{X}$ | the position as a function of the coordinates | @sec:lagm-opening |
| $\mathbf{F}$, $\mathbf{R}$ | the known force and the constraint force | @sec:lagm-dalembert |
| $T$, $U(q)$, $L$ | the kinetic energy, the potential energy and the Lagrangian | @sec:lagm-equations |
| $W$, $Z$ | the matrix of the second derivatives in $v$, and the field on $TQ$ | @sec:lagm-tq |
| $E$ | the energy function | @sec:lagm-energy |
| $\Omega$, $\boldsymbol{\Omega}$ | the rate of a turn, and its vector | @sec:lagm-rotating |
| $\mathbf{A}$, $\phi$, $e$ | the vector potential, the electric potential and the charge | @sec:lagm-magnetic |
