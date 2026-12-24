---
title: Summary
---

- A plane curve by arc length has $\mathbf{T}' = \kappa_s J\mathbf{T}$, where $J$ is the rotation by $\pi/2$. In any parameter $\kappa_s = \det(\boldsymbol{\gamma}', \boldsymbol{\gamma}'')/\lVert \boldsymbol{\gamma}' \rVert^3$ (@def:gpc-signed-curvature, @prop:gpc-signed-formula).
- A continuous unit vector field along a curve has a continuous angle function, unique up to a multiple of $2\pi$ (@thm:gpc-lifting). The angle of the unit tangent has the derivative $\kappa_s$, and $\kappa_s$ fixes a plane curve up to a proper rigid motion (@prop:gpc-angle-derivative, @thm:gpc-plane-fundamental).
- The rotation index of a closed curve is the change of its angle function divided by $2\pi$. It is an integer, equal to $\frac{1}{2\pi}\int_0^L \kappa_s\,ds$, and it does not change under a regular homotopy (@thm:gpc-rotation-integer, @prop:gpc-homotopy-invariant). By the Whitney-Graustein theorem it is the only invariant of regular homotopy (@thm:gpc-whitney-graustein).
- A simple closed curve has rotation index $\pm 1$ (@thm:gpc-hopf). With corners the sum of the integral of $\kappa_s$ and the exterior angles is $\pm 2\pi$ (@thm:gpc-hopf-piecewise).
- A simple closed curve is convex if and only if $\kappa_s$ does not change sign (@thm:gpc-convex). A closed space curve has total curvature at least $2\pi$, with equality for plane convex curves (@thm:gpc-fenchel), and a knotted curve has more than $4\pi$ (@thm:gpc-fary-milnor).
- A simple closed curve of length $L$ bounds an area $A \le L^2/4\pi$, with equality only for a circle (@thm:gpc-isoperimetric). The regular polygon with $n$ sides has the ratio $\pi/(n\tan(\pi/n))$, which increases to $1$ (@prop:gpc-polygons).
- An oval of class $C^3$ has at least four vertices, points where $\kappa_s' = 0$ (@thm:gpc-four-vertex). Every continuous function on the circle with at least two local maxima and two local minima is the curvature of a simple closed curve (@thm:gpc-dahlberg).
- Sampled points give turning angles, a rotation index, an area and an isoperimetric ratio. The index is wrong when the curve turns by $\pi$ or more between two samples (@alg:gpc-angle, @alg:gpc-rotation-index, @alg:gpc-isoperimetric).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\kappa_{s}(s)$ | the signed curvature of a plane curve at the parameter $s$ | @sec:gpc-signed |
| $\theta(s)$ | an angle function of the unit tangent of a plane curve | @sec:gpc-signed |
