---
title: Summary
---

- For a regular curve with any parameter, $\mathbf{T} = \boldsymbol{\gamma}'/v$, $\mathbf{B}$ is the unit vector of $\boldsymbol{\gamma}' \times \boldsymbol{\gamma}''$, $\kappa = \lVert \boldsymbol{\gamma}' \times \boldsymbol{\gamma}'' \rVert/v^3$ and $\tau = \det(\boldsymbol{\gamma}', \boldsymbol{\gamma}'', \boldsymbol{\gamma}''')/\lVert \boldsymbol{\gamma}' \times \boldsymbol{\gamma}'' \rVert^2$ (@thm:scv-any-parameter, @alg:scv-frame).
- The frame spans the osculating, the normal and the rectifying plane (@def:scv-osculating-plane). Near a point, $\boldsymbol{\beta}(s) - \boldsymbol{\beta}(0)$ has the coordinates $s - \kappa^2 s^3/6$, $\kappa s^2/2 + \kappa' s^3/6$ and $\kappa\tau s^3/6$ up to $O(s^4)$ (@prop:scv-canonical-form). A curve with $\tau \ne 0$ crosses its osculating plane (@prop:scv-osculating-contact).
- A rigid motion is $\mathbf{x} \mapsto Q\mathbf{x} + \mathbf{b}$ with $Q$ orthogonal, proper when $\det Q = 1$ (@prop:scv-rigid-form, @def:scv-rigid-motion). Rigid motions keep the curvature. Proper ones keep the torsion, and improper ones change its sign (@prop:scv-invariance).
- A linear system $X' = A(s)X + \mathbf{c}(s)$ with continuous coefficients has exactly one solution on the whole interval for each initial value, and Picard's iterates converge to it (@thm:scv-linear-ode).
- A skew-symmetric system keeps a frame orthonormal (@lem:scv-skew-orthonormal). For $\kappa > 0$ of class $C^1$ and $\tau$ continuous there is a unit speed curve with this curvature and torsion, unique up to a proper rigid motion (@thm:scv-fundamental). Constant $\kappa$ and $\tau$ give a circular helix (@cor:scv-helix-unique), and periodic ones give a curve that repeats under one rigid motion (@cor:scv-periodic).
- A curve with $\tau \ne 0$ lies on a sphere exactly when $\rho\tau + (\rho'\sigma)' = 0$ (@thm:scv-spherical). It is a generalized helix exactly when $\tau/\kappa$ is constant (@thm:scv-lancret). Bertrand curves have $a\kappa + b\tau = 1$ (@def:scv-bertrand-curve). The evolute of a plane curve is the curve of its centres of curvature, and the curve is an involute of it (@prop:scv-evolute-centres).
- The Runge-Kutta method on the point and the frame rebuilds a curve from $\kappa$ and $\tau$ with an error of order $h^4$. Without a repair the frame drifts like $Lh^5$ (@alg:scv-rebuild).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\kappa(s)$ | the curvature of a curve at the parameter $s$ | @sec:scv-any-parameter |
| $\tau(s)$ | the torsion of a space curve at the parameter $s$ | @sec:scv-any-parameter |
| $\mathbf{T}(s)$ | the unit tangent vector of a regular curve | @sec:scv-any-parameter |
| $\mathbf{N}(s)$ | the principal normal vector of a curve with positive curvature | @sec:scv-any-parameter |
| $\mathbf{B}(s)$ | the binormal vector of a space curve, the cross product of $\mathbf{T}$ and $\mathbf{N}$ | @sec:scv-any-parameter |
