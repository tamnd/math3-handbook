---
title: Summary
---

- The positions of a rigid body with a fixed point form $SO(3)$ (@def:rigb-rigid-body). Euler angles are coordinates away from two circles (@prop:rigb-euler-chart).
- The velocity $R'$ is one vector with two sets of components, $\boldsymbol{\Omega}$ in the body and $\boldsymbol{\Omega}_s = R\boldsymbol{\Omega}$ in space (@prop:rigb-angular-velocity).
- The inertia tensor gives $T = \frac12\mathbb{I}\boldsymbol{\Omega} \cdot \boldsymbol{\Omega}$ and $\mathbf{M} = \mathbb{I}\boldsymbol{\Omega}$. Its eigenvalues satisfy the triangle inequalities (@prop:rigb-triangle).
- For a free body $\mathbf{M}_s$ is constant in space, so $\mathbf{M}' = \mathbf{M} \times \boldsymbol{\Omega}$ in the body (@thm:rigb-euler-equations). $E$ and $\lvert\mathbf{M}\rvert^2$ are constant (@prop:rigb-integrals).
- Rotations about the axes of a smallest or a largest moment are stable in the body if the three moments differ, and those about the middle axis are not (@thm:rigb-stability). The time between two flips is an elliptic integral (@prop:rigb-quadrature).
- The inertia ellipsoid rolls without slipping on a fixed plane (@prop:rigb-poinsot).
- The Lagrange top has three integrals (@prop:rigb-top-integrals). Its axis nutates between two circles and precesses (@prop:rigb-top-reduction).
- A top can sleep exactly when $I_3^2\Omega_3^2 \ge 4I_1mgl$ (@prop:rigb-sleeping-top).
- A product of rotations stays in $SO(3)$, and a sum in general does not (@alg:rigb-lie-step).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $R$, $\mathbf{b}$, $\mathbf{x} = R\mathbf{b}$ | the position of the body, and a point in the body and in space | @sec:rigb-opening |
| $\varphi, \theta, \psi$ | the Euler angles | @sec:rigb-opening |
| $\boldsymbol{\Omega}$, $\boldsymbol{\Omega}_s$ | the angular velocity in the body and in space | @sec:rigb-angular-velocity |
| $\mathbb{I}$, $I_1, I_2, I_3$ | the inertia tensor and the principal moments | @sec:rigb-inertia |
| $\mathbf{M}$, $\mathbf{M}_s$ | the angular momentum in the body and in space | @sec:rigb-inertia |
| $\sigma$ | the rate of growth at the middle axis for $\lvert\boldsymbol{\Omega}\rvert = 1$ | @sec:rigb-euler-poinsot |
| $T_f$ | the time between two flips | @sec:rigb-quadrature |
| $\boldsymbol{\gamma}$, $l$ | the upward direction in the body, the distance of the center of mass | @sec:rigb-top |
| $M_3$, $M_z$, $E_*$ | the constants of the Lagrange top | @sec:rigb-top |
