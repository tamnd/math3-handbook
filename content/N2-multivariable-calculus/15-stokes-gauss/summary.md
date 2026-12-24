---
title: Summary
---

- The curl of $\mathbf{F} = (P, Q, R)$ is $(R_y - Q_z, \ P_z - R_x, \ Q_x - P_y)$ and the divergence is $P_x + Q_y + R_z$ (@def:curl, @def:divergence). With $\nabla = (\partial_x, \partial_y, \partial_z)$ they are $\nabla \times \mathbf{F}$ and $\nabla \cdot \mathbf{F}$. A rotation with the angular velocity $\boldsymbol{\omega}$ has the curl $2\boldsymbol{\omega}$, and the field $\mathbf{x}$ has the divergence 3.
- The component of the curl along $\mathbf{n}$ is the circulation per unit area around small discs orthogonal to $\mathbf{n}$, and the divergence is the flux per unit volume out of small cubes (@eq:sg-curl-limit, @eq:sg-div-limit).
- Stokes's theorem for a patch: $\oint_{\partial S} \mathbf{F} \cdot d\mathbf{r} = \iint_S \operatorname{curl} \mathbf{F} \cdot d\mathbf{S}$, where the edge is the image of the boundary of the rectangle (@thm:stokes-patch). The proof pulls the line integral back to the rectangle and applies Green's theorem.
- The edge of an oriented surface gets the induced orientation: with the head along $\mathbf{n}$, you walk along the edge with the surface on your left (@def:sg-induced-orientation). Stokes's theorem holds for surfaces made of patches, because the inner edges cancel (@thm:stokes-surface). Surfaces with the same edge have the same flux of a curl, and the flux of a curl out of a closed surface is 0.
- Gauss's theorem for a box follows from the fundamental theorem of calculus and Fubini's theorem (@thm:gauss-box). The same proof works for elementary solids, which are regions between two graphs in each of the three directions (@thm:gauss-elementary).
- The divergence theorem $\iint_{\partial E} \mathbf{F} \cdot \mathbf{n} \, dS = \iiint_E \operatorname{div} \mathbf{F} \, dV$ holds for solids whose boundary is made of patches with the outward normal, for fields of class $C^1$ on the whole solid (@thm:gauss-general). A field with a singular point inside, as the inverse square field, can have a flux that the divergence does not see.
- Gauss's law: the flux of the electric field out of a closed surface is $4\pi$ times the charge inside (@prop:sg-gauss-law). In local form it reads $\operatorname{div} \mathbf{E} = 4\pi\rho$. The conservation of mass gives the continuity equation $\rho_t + \operatorname{div}(\rho \mathbf{u}) = 0$, and the flow of heat gives the heat equation $\kappa T_t = k \Delta T$ (@eq:sg-continuity, @eq:sg-heat).
- The curl of a gradient is $\mathbf{0}$, and the divergence of a curl is 0 (@prop:curl-grad-zero, @prop:div-curl-zero). On a box each field with the curl $\mathbf{0}$ is a gradient, and each field with the divergence 0 is a curl (@thm:poincare-lemma, @prop:sg-vector-potential). On sets with holes this fails, as the angle field and the inverse square field show.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{curl} \mathbf{F}$ | the curl of a vector field in space, $(R_y - Q_z, P_z - R_x, Q_x - P_y)$ | @sec:sg-curl-div |
| $\nabla \times \mathbf{F}$ | the curl of a vector field $\mathbf{F}$ in space, written with the operator nabla | @sec:sg-curl-div |
| $\nabla \cdot \mathbf{F}$ | the divergence of a vector field $\mathbf{F}$, written with the operator nabla | @sec:sg-curl-div |
