---
title: Summary
---

- The positively oriented boundary $\partial D$ of a region runs with $D$ on its left: the outer curve counterclockwise and the curves around the holes clockwise (@def:positively-oriented-boundary). The scalar curl of $\mathbf{F} = (P, Q)$ is $\operatorname{curl} \mathbf{F} = Q_x - P_y$ (@def:scalar-curl).
- Green's theorem says $\int_{\partial D} P \, dx + Q \, dy = \iint_D (Q_x - P_y) \, dA$ for a field of class $C^1$ on an open set that contains $D$. For a rectangle it follows from the fundamental theorem of calculus on each line and Fubini's theorem (@thm:green-rectangle).
- The same proof works for an elementary region, which lies between two graphs over the $x$-axis and between two graphs over the $y$-axis (@def:elementary-region, @thm:green-elementary).
- For a region cut into elementary pieces, the line integrals over the inner edges cancel, because the two pieces run along each edge in opposite directions (@prop:green-pieces). For an annulus this gives $\int_{C_2} - \int_{C_1} = \iint_A \operatorname{curl} \mathbf{F} \, dA$.
- A simple closed curve cuts the plane into an inside and an outside (@thm:jordan-curve), and Green's theorem holds for the inside of a piecewise $C^1$ simple closed curve, with holes allowed (@thm:green-general).
- The angle field has scalar curl 0 but the integral $2\pi$ around each simple closed curve around the origin; it is not defined at the origin, so Green's theorem does not apply there (@prop:green-angle-field).
- The area of a region is $\int_{\partial D} x \, dy = -\int_{\partial D} y \, dx = \tfrac{1}{2} \int_{\partial D} x \, dy - y \, dx$ (@prop:area-line-integral). For a polygon this gives the shoelace formula $\tfrac{1}{2} \sum (x_i y_{i+1} - x_{i+1} y_i)$ (@prop:shoelace, @alg:shoelace), and a planimeter computes the same kind of line integral mechanically.
- The circulation $\int_{\partial D} \mathbf{F} \cdot \mathbf{T} \, ds$ is the integral of the scalar curl, and the flux $\int_{\partial D} \mathbf{F} \cdot \mathbf{n} \, ds$ is the integral of the divergence $\operatorname{div} \mathbf{F} = P_x + Q_y$ (@def:flux-plane, @def:divergence-plane, @prop:green-flux-form). The scalar curl is the circulation per unit area, and the divergence is the flux per unit area.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{curl} \mathbf{F}$ | the curl of a vector field $\mathbf{F}$; in the plane the function $Q_x - P_y$ for $\mathbf{F} = (P, Q)$ | @sec:green-rectangle |
| $\operatorname{div} \mathbf{F}$ | the divergence of a vector field $\mathbf{F}$, the sum of the partial derivatives of its coordinates | @sec:green-flux |
