---
title: Summary
---

- A parametrized curve is a continuous map $\boldsymbol{\gamma}$ from an interval to $\mathbb{R}^n$. Its velocity $\boldsymbol{\gamma}'$ is the derivative coordinate by coordinate, and its speed is $\lVert \boldsymbol{\gamma}' \rVert$ (@def:parametrized-curve, @def:cur-velocity). A curve of class $C^1$ is regular if its velocity is never $\mathbf{0}$ (@def:regular-curve).
- The arc length $L(\boldsymbol{\gamma})$ is the supremum of the lengths of the inscribed polygons (@def:arc-length). Refinement makes a polygon longer, and lengths add over adjacent intervals (@prop:cur-length-additive).
- A curve of class $C^1$ has the length $\int_a^b \lVert \boldsymbol{\gamma}'(t) \rVert \, dt$ (@thm:arc-length-integral). The proof uses $\lVert \int \mathbf{f} \rVert \le \int \lVert \mathbf{f} \rVert$ (@lem:cur-integral-norm) and the uniform continuity of $\boldsymbol{\gamma}'$. A continuous curve such as $(t, t\sin(1/t))$ can have infinite length (@ex:cur-non-rectifiable).
- Inscribed polygons with $m$ equal steps have an error of order $h^2$, and Simpson's rule on the speed has an error of order $h^4$ (@alg:arc-length).
- A reparametrization does not change the length (@prop:cur-length-invariant). Each regular curve has a reparametrization by arc length, with unit speed (@thm:arc-length-parametrization).
- The curvature of a unit speed curve is $\kappa = \lVert \mathbf{T}' \rVert$ (@def:curvature). For any parameter, $\kappa = \lVert \boldsymbol{\gamma}' \times \boldsymbol{\gamma}'' \rVert / \lVert \boldsymbol{\gamma}' \rVert^3$, and in the plane $\kappa = |x'y'' - y'x''| / (x'^2 + y'^2)^{3/2}$ (@prop:curvature-plane-formula). A circle of radius $r$ has curvature $1/r$.
- The osculating circle has the radius $1/\kappa$ and its centre on the normal, on the side to which the curve bends (@def:osculating-circle).
- A space curve with $\kappa > 0$ has the Frenet frame $\mathbf{T}, \mathbf{N}, \mathbf{B}$ (@def:frenet-frame) and the torsion $\tau$ with $\mathbf{B}' = -\tau\mathbf{N}$ (@def:torsion). The Frenet equations are $\mathbf{T}' = \kappa\mathbf{N}$, $\mathbf{N}' = -\kappa\mathbf{T} + \tau\mathbf{B}$ and $\mathbf{B}' = -\tau\mathbf{N}$ (@thm:frenet-equations). A helix has constant curvature and torsion, and a curve with $\tau = 0$ lies in a plane (@prop:cur-torsion-zero-planar).
- The point $(\cos t, \sin t)$ moves with unit speed, so the arc from $(1, 0)$ to $(\cos\theta, \sin\theta)$ has length $\theta$, and the unit circle has circumference $2\pi$ (@prop:circle-arc-length).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\ell(\boldsymbol{\gamma}, P)$ | the length of the polygon inscribed in a curve with corners at the points of a partition $P$ | @sec:cur-arc-length |
| $L(\boldsymbol{\gamma})$ | the arc length of a curve, the supremum of the lengths of its inscribed polygons | @sec:cur-arc-length |
| $\kappa(s)$ | the curvature of a curve at the parameter $s$ | @sec:cur-curvature |
| $\mathbf{T}(s)$ | the unit tangent vector of a regular curve | @sec:cur-frenet |
| $\mathbf{N}(s)$ | the principal normal vector of a curve with positive curvature | @sec:cur-frenet |
| $\mathbf{B}(s)$ | the binormal vector of a space curve, the cross product of $\mathbf{T}$ and $\mathbf{N}$ | @sec:cur-frenet |
| $\tau(s)$ | the torsion of a space curve at the parameter $s$ | @sec:cur-frenet |
