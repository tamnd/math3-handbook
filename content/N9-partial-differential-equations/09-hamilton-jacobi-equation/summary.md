---
title: Summary
---

- The distance to a closed set solves the eikonal equation $|\nabla u| = 1$ where it is differentiable (@prop:phj-distance). In a disc no $C^1$ solution with $u = 0$ on the boundary exists.
- The characteristic system of $F(\nabla u, u, x) = 0$ is $x' = D_pF$, $z' = p \cdot D_pF$, $p' = -D_xF - pF_z$ (@prop:phj-characteristics). If the data are not characteristic for the chosen slope, there is exactly one $C^2$ solution near the point (@thm:phj-local).
- An envelope of a family of solutions is a solution (@prop:phj-envelope).
- The distance to a smooth curve is the length along the normals, at most up to the focal point at the distance $\frac1\kappa$ (@prop:phj-eikonal). For $x_2 = x_1^2$ the first focal point is $(0, \frac12)$.
- For $u_t + H(\nabla u) = 0$ the characteristics are straight lines with constant slope $\nabla u$. The smooth solution can end in a finite time (@prop:phj-smooth).
- For convex superlinear $H$ the function $L(q) = \max_p (p \cdot q - H(p))$ is convex and superlinear, and $H(p) = \max_q (p \cdot q - L(q))$ (@prop:phj-duality).
- The Hopf-Lax formula $u(x, t) = \min_y \{ tL(\frac{x - y}{t}) + g(y) \}$ gives a Lipschitz function that solves the equation wherever it is differentiable, and so almost everywhere (@thm:phj-hopf-lax, @prop:phj-rademacher).
- The equation almost everywhere does not determine $u$. If $H$ is of class $C^2$ and uniformly convex, the Hopf-Lax solution is semiconcave with the constant $\frac{1}{\theta t}$ (@prop:phj-semiconcave), and it is the only solution of this kind (@thm:phj-unique).
- On a grid of the line the minimum takes linear time by a lower envelope of parabolas. Sweeps in four orders compute a distance in the plane.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $d_K$ | the distance from a point to the closed set $K$ | @sec:phj-opening |
| $H$ | the Hamiltonian, a function of the slope $p$ | @sec:phj-hamilton |
| $L$ | the Lagrangian of a Hamiltonian $H$, its convex conjugate | @sec:phj-duality |
| $\theta$ | the constant of uniform convexity of the Hamiltonian $H$ | @sec:phj-uniqueness |
